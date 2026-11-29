#!/usr/bin/env python3
"""Contrast ratios (WCAG 2.2), OKLCH conversion and the color-direction comparison page.

Needs Python 3.8+ and nothing else. On Windows, run it with `py` instead of `python3`.

  python3 contrast-check.py "#f4f1fb:#0b0816" "#b4aacb:#211a3a"        fg:bg pairs (text, 4.5:1)
  python3 contrast-check.py "oklch(0.7 0.12 160):#0c1816|#12231f" --kind large
                                                                        worst of several backgrounds
  python3 contrast-check.py "#e5231b:#0a0a0b:large"                     per-pair kind: text|large|ui
  python3 contrast-check.py --oklch "#8f6bff" "#f59e4b"                 convert to OKLCH
  python3 contrast-check.py --best-text "#87ca35" "#ffffff" "#0f253b"   best text color on a fill
  python3 contrast-check.py --palettes directions.json [--html board.html] [--json]
  python3 contrast-check.py --css globals.css --pair "foreground:background" [--scope .dark]
  python3 contrast-check.py --css globals.css --list                    show the color tokens found

Colors: #rgb #rgba #rrggbb #rrggbbaa, rgb()/rgba(), hsl()/hsla(), oklch(), oklab(),
color-mix(in oklch|srgb, a p%, b), white, black, and shadcn-style bare HSL channels ("222 47% 11%").
Ratios are truncated, never rounded up (4.499 shows as 4.49 and fails).
Exit code: 0 all pass, 1 a pair fails, 2 a usage or parse error.
"""
import argparse
import html
import json
import math
import re
import sys

NEEDS = {"text": 4.5, "large": 3.0, "ui": 3.0}
AAA = {"text": 7.0, "large": 4.5, "ui": 3.0}


class ColorError(ValueError):
    pass


# ---------------------------------------------------------------- color maths

def srgb_to_linear(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def linear_to_srgb(c):
    return 12.92 * c if c <= 0.0031308 else 1.055 * (c ** (1 / 2.4)) - 0.055


def oklab_to_linear(L, a, b):
    l_ = L + 0.3963377774 * a + 0.2158037573 * b
    m_ = L - 0.1055613458 * a - 0.0638541728 * b
    s_ = L - 0.0894841775 * a - 1.2914855480 * b
    l, m, s = l_ ** 3, m_ ** 3, s_ ** 3
    return (4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
            -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
            -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s)


def linear_to_oklab(r, g, b):
    l = 0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b
    m = 0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b
    s = 0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b
    l, m, s = (math.copysign(abs(x) ** (1 / 3), x) for x in (l, m, s))
    return (0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s,
            1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s,
            0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s)


def in_gamut(rgb, eps=1e-4):
    return all(-eps <= c <= 1 + eps for c in rgb)


def oklch_to_srgb(L, C, H):
    """Return (srgb tuple 0-1, was_out_of_gamut). Out-of-gamut colors lose chroma until they fit."""
    h = math.radians(H)
    lin = oklab_to_linear(L, C * math.cos(h), C * math.sin(h))
    if in_gamut(lin):
        return tuple(linear_to_srgb(min(max(c, 0.0), 1.0)) for c in lin), False
    lo, hi = 0.0, C
    for _ in range(30):
        mid = (lo + hi) / 2
        test = oklab_to_linear(L, mid * math.cos(h), mid * math.sin(h))
        lo, hi = (mid, hi) if in_gamut(test) else (lo, mid)
    lin = oklab_to_linear(L, lo * math.cos(h), lo * math.sin(h))
    return tuple(linear_to_srgb(min(max(c, 0.0), 1.0)) for c in lin), True


def srgb_to_oklch(rgb):
    L, a, b = linear_to_oklab(*(srgb_to_linear(c) for c in rgb))
    C = math.hypot(a, b)
    H = math.degrees(math.atan2(b, a)) % 360 if C > 1e-4 else 0.0
    return L, C, H


class Color:
    def __init__(self, rgb, alpha=1.0, source="", out_of_gamut=False):
        self.rgb = tuple(min(max(c, 0.0), 1.0) for c in rgb)
        self.alpha = min(max(alpha, 0.0), 1.0)
        self.source = source
        self.out_of_gamut = out_of_gamut

    def over(self, backdrop):
        """Composite this color over an opaque backdrop (in encoded sRGB, as browsers do)."""
        a = self.alpha
        rgb = tuple(c * a + d * (1 - a) for c, d in zip(self.rgb, backdrop.rgb))
        return Color(rgb, 1.0, self.source, self.out_of_gamut)

    @property
    def luminance(self):
        r, g, b = (srgb_to_linear(c) for c in self.rgb)
        return 0.2126 * r + 0.7152 * g + 0.0722 * b

    @property
    def hex(self):
        return "#" + "".join(f"{round(c * 255):02x}" for c in self.rgb)

    @property
    def oklch(self):
        L, C, H = srgb_to_oklch(self.rgb)
        return f"oklch({L:.3f} {C:.3f} {H:.0f})"


# ---------------------------------------------------------------- parsing

NAMED = {"white": "#ffffff", "black": "#000000", "transparent": "#00000000"}


def _num(token, percent_scale=1.0):
    token = token.strip()
    if token == "none":
        return 0.0
    if token.endswith("%"):
        return float(token[:-1]) / 100 * percent_scale
    return float(token)


def _hue(token):
    token = token.strip()
    if token == "none":
        return 0.0
    for unit, factor in (("deg", 1.0), ("grad", 0.9), ("rad", 180 / math.pi), ("turn", 360.0)):
        if token.endswith(unit):
            return float(token[: -len(unit)]) * factor
    return float(token)


def _split_args(inner):
    """'a b c / d' or 'a, b, c, d' -> ([a, b, c], d or None)."""
    alpha = None
    if "/" in inner:
        inner, alpha = inner.split("/", 1)
        alpha = alpha.strip()
    parts = [p for p in re.split(r"[\s,]+", inner.strip()) if p]
    if alpha is None and len(parts) == 4:
        alpha = parts.pop()
    return parts, alpha


def _split_top(text, sep):
    """Split on sep only outside parentheses."""
    out, depth, cur = [], 0, ""
    for ch in text:
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
        if ch == sep and depth == 0:
            out.append(cur)
            cur = ""
        else:
            cur += ch
    out.append(cur)
    return out


def parse_color(text):
    raw = text
    s = text.strip().lower().replace("!important", "").strip()
    if not s:
        raise ColorError("empty color")
    if s in NAMED:
        s = NAMED[s]
    if s.startswith("#"):
        h = s[1:]
        if len(h) in (3, 4):
            h = "".join(ch * 2 for ch in h)
        if len(h) not in (6, 8) or not re.fullmatch(r"[0-9a-f]+", h):
            raise ColorError(f"bad hex color: {raw}")
        rgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
        alpha = int(h[6:8], 16) / 255 if len(h) == 8 else 1.0
        return Color(rgb, alpha, raw)
    m = re.fullmatch(r"([a-z-]+)\((.*)\)", s)
    if not m:
        bare = re.fullmatch(r"(-?[\d.]+)(?:deg)?\s+([\d.]+)%\s+([\d.]+)%(?:\s*/\s*([\d.]+%?))?", s)
        if bare:  # shadcn-style channels without hsl()
            return parse_color(f"hsl({bare.group(1)} {bare.group(2)}% {bare.group(3)}%"
                               + (f" / {bare.group(4)}" if bare.group(4) else "") + ")")
        if re.fullmatch(r"-*[a-z][\w-]*", s):
            raise ColorError(f"'{raw}' is not a color or a known token/role name")
        raise ColorError(f"unknown color format: {raw}")
    fn, inner = m.group(1), m.group(2)
    if fn == "color-mix":
        return _color_mix(inner, raw)
    parts, alpha_tok = _split_args(inner)
    alpha = _num(alpha_tok) if alpha_tok else 1.0
    try:
        if fn in ("rgb", "rgba"):
            rgb = [_num(p, 255) / 255 for p in parts[:3]]
            return Color(rgb, alpha, raw)
        if fn in ("hsl", "hsla"):
            hdeg, sat, lig = _hue(parts[0]) % 360, _num(parts[1]), _num(parts[2])
            if not parts[1].endswith("%") and sat > 1:
                sat /= 100
            if not parts[2].endswith("%") and lig > 1:
                lig /= 100
            return Color(_hsl_to_rgb(hdeg, sat, lig), alpha, raw)
        if fn == "oklch":
            L = _num(parts[0])
            if not parts[0].endswith("%") and L > 1.5:  # someone wrote 62 for 62%
                L /= 100
            C, H = _num(parts[1], 0.4), _hue(parts[2])
            rgb, oog = oklch_to_srgb(L, C, H)
            return Color(rgb, alpha, raw, oog)
        if fn == "oklab":
            L, a, b = _num(parts[0]), _num(parts[1], 0.4), _num(parts[2], 0.4)
            C, H = math.hypot(a, b), math.degrees(math.atan2(b, a))
            rgb, oog = oklch_to_srgb(L, C, H)
            return Color(rgb, alpha, raw, oog)
    except (IndexError, ValueError) as exc:
        raise ColorError(f"could not read {raw}: {exc}") from None
    raise ColorError(f"unsupported color function {fn}(): {raw}")


def _hsl_to_rgb(h, s, l):
    c = (1 - abs(2 * l - 1)) * s
    x = c * (1 - abs((h / 60) % 2 - 1))
    m = l - c / 2
    r, g, b = [(c, x, 0), (x, c, 0), (0, c, x), (0, x, c), (x, 0, c), (c, 0, x)][int(h // 60) % 6]
    return [r + m, g + m, b + m]


def _color_mix(inner, raw):
    pieces = [p.strip() for p in _split_top(inner, ",")]
    if len(pieces) != 3 or not pieces[0].startswith("in "):
        raise ColorError(f"color-mix needs 'in <space>, a [p%], b [p%]': {raw}")
    space = pieces[0][3:].split()[0]

    def side(p):
        mm = re.fullmatch(r"(.*?)\s+([\d.]+%)", p)
        return (parse_color(mm.group(1)), float(mm.group(2)[:-1]) / 100) if mm else (parse_color(p), None)

    (c1, p1), (c2, p2) = side(pieces[1]), side(pieces[2])
    if p1 is None and p2 is None:
        p1 = 0.5
    elif p1 is None:
        p1 = 1 - p2
    w = p1 if p2 is None else p1 / (p1 + p2)
    if space == "srgb":
        rgb = [a * w + b * (1 - w) for a, b in zip(c1.rgb, c2.rgb)]
        return Color(rgb, 1.0, raw)
    if space in ("oklch", "oklab"):
        L1, C1, H1 = srgb_to_oklch(c1.rgb)
        L2, C2, H2 = srgb_to_oklch(c2.rgb)
        if space == "oklab" or C1 < 1e-4 or C2 < 1e-4:  # an achromatic side keeps the other hue
            H1 = H2 if C1 < 1e-4 else H1
            H2 = H1 if C2 < 1e-4 else H2
        dh = ((H2 - H1 + 180) % 360) - 180
        rgb, oog = oklch_to_srgb(L1 * w + L2 * (1 - w), C1 * w + C2 * (1 - w), H1 + dh * (1 - w))
        return Color(rgb, 1.0, raw, oog)
    raise ColorError(f"color-mix space '{space}' not supported (use oklch, oklab or srgb): {raw}")


# ---------------------------------------------------------------- contrast

def contrast(fg, bg):
    hi, lo = sorted((fg.luminance, bg.luminance), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def truncate(x, places=2):
    f = 10 ** places
    return math.floor(x * f) / f


def check_pair(fg_text, bg_text, kind="text", backdrop="#ffffff", resolver=parse_color):
    """bg_text may hold several backgrounds joined by '|'; the worst one decides."""
    notes = []
    back = parse_color(backdrop)
    results = []
    for one_bg in [b for b in bg_text.split("|") if b.strip()]:
        bg = resolver(one_bg)
        if bg.alpha < 1:
            notes.append(f"background {one_bg.strip()} is translucent; composited over {backdrop}")
            bg = bg.over(back)
        fg = resolver(fg_text)
        if fg.alpha < 1:
            fg = fg.over(bg)
        for c, label in ((fg, fg_text), (bg, one_bg)):
            if c.out_of_gamut:
                notes.append(f"{label.strip()} is outside sRGB; checked after reducing chroma")
        results.append((contrast(fg, bg), one_bg.strip(), fg, bg))
    ratio, worst_bg, fg, bg = min(results, key=lambda r: r[0])
    need = NEEDS[kind]
    return {
        "fg": fg_text.strip(), "bg": worst_bg, "kind": kind, "ratio": truncate(ratio), "needs": need,
        "pass": ratio >= need, "aaa": ratio >= AAA[kind], "fg_hex": fg.hex, "bg_hex": bg.hex,
        "backgrounds": len(results), "notes": sorted(set(notes)),
    }


def verdict_words(ratio):
    return "text" if ratio >= 4.5 else "large text / UI only" if ratio >= 3 else "fails"


def print_result(r, label=None):
    status = "PASS" if r["pass"] else "FAIL"
    name = label or f"{r['fg']} on {r['bg']}"
    worst = " (worst of %d backgrounds)" % r["backgrounds"] if r["backgrounds"] > 1 else ""
    print(f"{status}  {r['ratio']:6.2f}:1  {r['kind']:<5} needs {r['needs']}  {name}{worst}"
          f"  [{verdict_words(r['ratio'])}]")
    for n in r["notes"]:
        print(f"      note: {n}")


# ---------------------------------------------------------------- CSS tokens

def read_css_tokens(path, scope=None):
    text = re.sub(r"/\*.*?\*/", "", open(path, encoding="utf-8").read(), flags=re.S)
    base, scoped = {}, {}
    for selector, body in re.findall(r"([^{}]+)\{([^{}]*)\}", text):
        sel = selector.strip()
        decls = dict((k.strip(), v.strip()) for k, v in re.findall(r"(--[\w-]+)\s*:\s*([^;]+);?", body))
        if not decls:
            continue
        if scope and scope in sel:
            scoped.update(decls)
        elif ":root" in sel or sel.startswith("@theme") or sel in ("html", "html, body"):
            base.update(decls)
    base.update(scoped)
    return base


def make_resolver(tokens):
    def resolve_text(value, depth=0):
        if depth > 20:
            raise ColorError(f"var() chain too deep at {value}")
        value = value.strip()
        if value.startswith("--"):
            value = f"var({value})"

        def sub(m):
            name, fallback = m.group(1), m.group(2)
            if name in tokens:
                return resolve_text(tokens[name], depth + 1)
            if fallback is not None:
                return resolve_text(fallback, depth + 1)
            raise ColorError(f"token {name} not found")

        prev = None
        while prev != value and "var(" in value:
            prev = value
            value = re.sub(r"var\(\s*(--[\w-]+)\s*(?:,\s*([^()]*(?:\([^()]*\))?[^()]*))?\)", sub, value)
        return value

    def resolver(value):
        return parse_color(resolve_text(value))

    return resolver


# ---------------------------------------------------------------- directions page

DEFAULT_PAIRS = [
    ("text", "base", "text"), ("muted", "base", "text"),
    ("text", "surface", "text"), ("muted", "surface", "text"),
    ("text", "surface-2", "text"), ("muted", "surface-2", "text"),
    ("accent-contrast", "accent", "text"),
    ("accent", "base", "ui"), ("border", "surface", "ui"), ("focus", "base", "ui"),
]


def check_direction(d):
    colors = d.get("colors", {})

    def value_of(name, depth=0):
        """A role's value may name another role ("accent-contrast": "base")."""
        v = colors.get(name.strip(), name.strip())
        return value_of(v, depth + 1) if v in colors and depth < 10 else v

    resolved = {role: parse_color(value_of(role)) for role in colors}
    pairs = [tuple(p) for p in d.get("pairs", [])]
    pairs += [p for p in DEFAULT_PAIRS if p[0] in resolved and p[1] in resolved and p not in pairs]
    results = []
    for fg, bg, kind in pairs:
        if kind not in NEEDS:
            raise ColorError(f"unknown kind '{kind}' in pair {fg}/{bg} (use text, large or ui)")
        fgv = value_of(fg)
        bgv = "|".join(value_of(b) for b in bg.split("|"))
        r = check_pair(fgv, bgv, kind)
        r["label"] = f"{fg} on {bg}"
        results.append(r)
    return resolved, results


def render_board(data, checked):
    title = html.escape(data.get("title", "Color directions"))
    cols = []
    for d, (resolved, results) in checked:
        c = {k: v.hex for k, v in resolved.items()}
        g = lambda k, alt: c.get(k, c.get(alt, "#808080"))
        base, surface, surface2 = g("base", "surface"), g("surface", "base"), g("surface-2", "base")
        text, muted, accent = g("text", "text"), g("muted", "text"), g("accent", "text")
        on_accent, spark, glow = g("accent-contrast", "base"), g("spark", "accent"), g("glow", "accent")
        border, focus = g("border", "muted"), g("focus", "accent")
        roles = "".join(
            f"<tr><td>{html.escape(k)}</td><td><span class='chip' style='background:{v.hex}'></span>"
            f"<code>{v.hex}</code></td><td><code>{v.oklch}</code></td>"
            f"<td>{html.escape(str(d.get('share', {}).get(k, '')))}</td></tr>"
            for k, v in resolved.items())
        checks = "".join(
            f"<tr class='{'ok' if r['pass'] else 'bad'}'><td>{html.escape(r['label'])}</td>"
            f"<td>{r['ratio']:.2f}:1</td><td>{r['kind']} {r['needs']}</td>"
            f"<td>{'Pass' if r['pass'] else 'Fail'}</td></tr>" for r in results)
        fails = sum(not r["pass"] for r in results)
        meta = "<br>".join(f"{k.capitalize()}: {html.escape(str(d[k]))}" for k in ("structure", "posture") if d.get(k))
        cols.append(f"""
<section class="dir" aria-labelledby="h-{len(cols)}">
  <p class="kind">{html.escape(str(d.get('kind', '')).capitalize())}</p>
  <h2 id="h-{len(cols)}">{html.escape(str(d.get('name', 'Direction')))}</h2>
  <p class="mood">{html.escape(str(d.get('mood', '')))}</p>
  <p class="meta">{meta}</p>
  <div class="sample" style="background:{base};color:{text}">
    <div class="glow" style="background:radial-gradient(closest-side,{glow}66,transparent)"></div>
    <p class="hero" style="color:{text}">A headline in this palette</p>
    <p style="color:{muted}">Muted supporting text sits here, at body size.</p>
    <p><span class="btn" style="background:{accent};color:{on_accent}">Primary action</span>
       <span class="spark" style="background:{spark}"></span></p>
    <div class="card" style="background:{surface};border:1px solid {border}">
      <p style="color:{text};margin:0 0 4px">Card title</p>
      <p style="color:{muted};margin:0">A line of card copy.</p>
      <div class="skel" style="background:{surface2}"></div><div class="skel short" style="background:{surface2}"></div>
    </div>
    <p class="focus" style="outline:2px solid {focus};color:{text}">Focus ring</p>
  </div>
  <p class="use"><strong>Spark:</strong> {html.escape(str(d.get('spark_use', 'not stated')))}<br>
     <strong>Glow:</strong> {html.escape(str(d.get('glow_use', 'not stated')))}</p>
  <h3>Roles</h3><table><thead><tr><th>Role</th><th>Hex</th><th>OKLCH</th><th>Share</th></tr></thead><tbody>{roles}</tbody></table>
  <h3>Contrast ({'all pass' if not fails else f'{fails} fail'})</h3>
  <table><thead><tr><th>Pair</th><th>Ratio</th><th>Needs</th><th>Result</th></tr></thead><tbody>{checks}</tbody></table>
</section>""")
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>
:root{{--page:#f5f5f3;--ink:#1d1d1f;--muted:#55555b;--line:#d8d8d4}}
*{{box-sizing:border-box}} body{{margin:0;font:16px/1.5 system-ui,sans-serif;background:var(--page);color:var(--ink)}}
header{{padding:24px 16px 8px;max-width:1440px;margin:0 auto}} header p{{color:var(--muted);margin:4px 0 0}}
main{{display:grid;gap:24px;grid-template-columns:repeat(auto-fit,minmax(min(100%,380px),1fr));padding:16px;max-width:1440px;margin:0 auto}}
.dir{{background:#fff;border:1px solid var(--line);border-radius:12px;padding:16px;min-width:0}}
.kind{{margin:0;font-size:14px;color:var(--muted)}} h2{{margin:0;font-size:24px}} .mood{{margin:4px 0}} .meta{{margin:0 0 12px;color:var(--muted);font-size:14px}}
.sample{{position:relative;overflow:hidden;border-radius:10px;padding:20px}}
.glow{{position:absolute;width:260px;height:160px;left:-40px;top:-40px;pointer-events:none}}
.hero{{position:relative;font-size:28px;line-height:1.15;font-weight:700;margin:0 0 8px}}
.btn{{display:inline-block;padding:10px 16px;border-radius:8px;font-weight:600}}
.spark{{display:inline-block;width:10px;height:10px;border-radius:50%;margin-left:12px;vertical-align:middle}}
.card{{border-radius:8px;padding:12px;margin-top:12px}} .skel{{height:10px;border-radius:5px;margin-top:8px}} .skel.short{{width:60%}}
.focus{{display:inline-block;margin:14px 0 0;padding:4px 8px;border-radius:6px;outline-offset:2px}}
.use{{font-size:14px;margin:12px 0}} h3{{font-size:16px;margin:16px 0 6px}}
table{{width:100%;border-collapse:collapse;font-size:14px}} th,td{{text-align:left;padding:4px 6px;border-bottom:1px solid var(--line);vertical-align:middle}}
code{{font-size:13px}} .chip{{display:inline-block;width:14px;height:14px;border-radius:3px;border:1px solid var(--line);margin-right:6px;vertical-align:-2px}}
tr.bad td{{background:#fde8e8}} tr.bad td:last-child{{font-weight:700;color:#8a1111}}
</style></head><body>
<header><h1 style="margin:0;font-size:28px">{title}</h1>
<p>Comparison page. Sample type is the system font; the typeface is chosen in the mockup. Ratios are WCAG 2.2, truncated.</p></header>
<main>{''.join(cols)}</main></body></html>"""


# ---------------------------------------------------------------- CLI

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pairs", nargs="*", help='"fg:bg" or "fg:bg1|bg2" or "fg:bg:kind"')
    ap.add_argument("--kind", choices=NEEDS, default="text", help="threshold for positional pairs")
    ap.add_argument("--oklch", action="store_true", help="convert the positional colors to OKLCH")
    ap.add_argument("--best-text", action="store_true", help="first color is a fill; rank the others as text on it")
    ap.add_argument("--palettes", help="JSON file of color directions")
    ap.add_argument("--html", help="write the comparison page here (with --palettes)")
    ap.add_argument("--css", help="CSS file with custom properties")
    ap.add_argument("--pair", action="append", default=[],
                    help='with --css: "fg:bg[:kind]" token names, with or without the leading --')
    ap.add_argument("--scope", help="with --css: selector that overrides :root, e.g. .dark")
    ap.add_argument("--list", action="store_true", help="with --css: list color tokens")
    ap.add_argument("--backdrop", default="#ffffff", help="what translucent backgrounds sit on")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    a = ap.parse_args(argv)

    try:
        if a.oklch:
            for c in a.pairs:
                col = parse_color(c)
                print(c, col.oklch, col.hex, "(outside sRGB, chroma reduced)" if col.out_of_gamut else "")
            return 0

        if a.best_text:
            if len(a.pairs) < 2:
                ap.error("--best-text needs a fill and at least one text color")
            fill = a.pairs[0]
            ranked = sorted(((check_pair(t, fill, a.kind), t) for t in a.pairs[1:]),
                            key=lambda x: -x[0]["ratio"])
            for r, t in ranked:
                print_result(r)
            print(f"best text on {fill}: {ranked[0][1]}")
            return 0 if ranked[0][0]["pass"] else 1

        results = []
        if a.palettes:
            data = json.load(open(a.palettes, encoding="utf-8"))
            directions = data.get("directions") or data.get("palettes") or [data]
            checked = [(d, check_direction(d)) for d in directions]
            for d, (_, rs) in checked:
                if not a.json:
                    print(f"\n{d.get('kind', '').upper()} {d.get('name', '')}".strip())
                for r in rs:
                    r["direction"] = d.get("name")
                    results.append(r)
                    if not a.json:
                        print_result(r, r["label"])
            if a.html:
                with open(a.html, "w", encoding="utf-8") as fh:
                    fh.write(render_board(data, checked))
                if not a.json:
                    print(f"\nwrote {a.html}")
        elif a.css:
            tokens = read_css_tokens(a.css, a.scope)
            resolver = make_resolver(tokens)
            if a.list:
                for name, value in tokens.items():
                    try:
                        col = resolver(value)
                        print(f"{name:<32} {col.hex}  {col.oklch}   <- {value}")
                    except ColorError:
                        pass
                return 0
            if not a.pair:
                ap.error('--css needs --pair "--fg:--bg" (or --list)')
            for p in a.pair:
                parts = [x.strip() for x in _split_top(p, ":")]
                parts[:2] = [f"--{x}" if not x.startswith("--") and f"--{x}" in tokens else x
                             for x in parts[:2]]
                kind = parts[2] if len(parts) > 2 else a.kind
                if kind not in NEEDS:
                    raise ColorError(f"unknown kind '{kind}' in {p} (use text, large or ui)")
                r = check_pair(parts[0], parts[1], kind, a.backdrop, resolver)
                r["label"] = f"{parts[0]} on {parts[1]}"
                results.append(r)
                if not a.json:
                    print_result(r, f"{r['label']}  ({r['fg_hex']} on {r['bg_hex']})")
        else:
            if not a.pairs:
                ap.print_help()
                return 2
            for p in a.pairs:
                parts = _split_top(p, ":")
                if len(parts) < 2:
                    raise ColorError(f'pair needs "fg:bg": {p}')
                kind = parts[2].strip() if len(parts) > 2 else a.kind
                if kind not in NEEDS:
                    raise ColorError(f"unknown kind '{kind}' in {p} (use text, large or ui)")
                r = check_pair(parts[0], parts[1], kind, a.backdrop)
                results.append(r)
                if not a.json:
                    print_result(r)
        if a.json:
            print(json.dumps(results, indent=2))
        return 0 if all(r["pass"] for r in results) else 1
    except (ColorError, OSError, json.JSONDecodeError) as exc:
        sys.stdout.flush()
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
