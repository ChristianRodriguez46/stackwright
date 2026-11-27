#!/usr/bin/env python3
"""component-check.py - mechanical self-check for UI component files.

Flags candidates (text matches, not proof) with file:line in the shared finding format:
  CC1 raw color literal outside token definitions
  CC2 raw Tailwind palette class (bg-blue-500, text-white, ...)
  CC3 hard-coded pixel value (arbitrary [13px] class, or px in non-token CSS)
  CC4 focus outline removed with no focus-visible replacement
  CC5 icon-only button without an accessible name
  CC6 input / textarea / select without a label
  CC7 div/span with onClick and no role (not keyboard reachable)
  CC8 transition: all / transition-all
  CC9 shadcn slips: space-x/y, dark: color overrides, DialogContent without a title,
      AvatarImage without a fallback, img without alt
  CC10 emoji characters in markup

Usage:  python3 -I component-check.py PATH [PATH ...] [--json] [--no-fail]
Needs Python 3.8+ and nothing else (use `py` on Windows).
Exit code: 0 clean or only Minor/Nit, 1 any Major or Critical, 2 usage error.
"""
import json
import os
import re
import sys

SKIP_DIRS = {"node_modules", ".git", "dist", "build", ".next", ".nuxt", "coverage", ".turbo", "out", "__pycache__"}
TOKEN_DIRS = {"tokens", "themes"}
MARKUP_EXT = {".tsx", ".jsx", ".vue", ".svelte", ".html", ".astro"}
CSS_EXT = {".css", ".scss", ".pcss"}
CODE_EXT = MARKUP_EXT | CSS_EXT | {".ts", ".js", ".mjs"}
MAX_BYTES = 600_000

HEX = re.compile(r"(?<![\w&/#-])#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{4}|[0-9a-fA-F]{3})\b")
FUNC_COLOR = re.compile(r"\b(?:rgba?|hsla?|oklch|oklab|lab|lch|hwb)\(\s*[\d.\-%]")
PALETTE = re.compile(
    r"\b(?:bg|text|border|ring|fill|stroke|from|to|via|divide|outline|shadow|accent|decoration|caret)-"
    r"(?:(?:red|orange|amber|yellow|lime|green|emerald|teal|cyan|sky|blue|indigo|violet|purple|fuchsia|pink|rose|"
    r"slate|gray|zinc|neutral|stone)-\d{2,3}|white|black)\b")
ARB_PX = re.compile(r"\b[a-z\-:]+-\[-?\d+(?:\.\d+)?px\]")
CSS_PX = re.compile(r"(?<![\w.#-])(-?\d+(?:\.\d+)?)px\b")
EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-⛿⭐✅❌✨]")
TAG_ATTRS = r"((?:=>|[^<>])*?)"


class Finding:
    def __init__(self, rule, sev, conf, typ, path, line, msg, fix):
        self.d = dict(rule=rule, severity=sev, confidence=conf, type=typ, file=path, line=line, message=msg, fix=fix)

    def text(self):
        d = self.d
        return "[%s · %s · %s] %s:%d — %s (%s) → %s" % (
            d["severity"], d["confidence"], d["type"], d["file"], d["line"], d["message"], d["rule"], d["fix"])


def line_of(text, pos):
    return text.count("\n", 0, pos) + 1


def is_comment(line):
    s = line.strip()
    return s.startswith(("//", "/*", "*", "<!--", "{/*"))


def css_token_lines(lines):
    """Return a set of line numbers (1-based) that are token definitions."""
    token = set()
    depth = 0
    in_block = False
    start_re = re.compile(r"^\s*(?::root|html|\.dark|html\.dark|\[data-theme[^\]]*\]|\[data-[\w-]+[^\]]*\]|@theme[^{]*)\b.*\{")
    for i, ln in enumerate(lines, 1):
        if not in_block and start_re.match(ln):
            in_block = True
            depth = 0
        if in_block:
            token.add(i)
            depth += ln.count("{") - ln.count("}")
            if depth <= 0:
                in_block = False
        if re.match(r"^\s*--[\w-]+\s*:", ln):
            token.add(i)
    return token


def check_colors_and_units(path, rel, text, ext, out):
    lines = text.split("\n")
    token_lines = css_token_lines(lines) if ext in CSS_EXT else set()
    for i, ln in enumerate(lines, 1):
        if i in token_lines or is_comment(ln):
            continue
        hex_hits = []
        if not re.search(r"href=[\"']#", ln) and (ext not in CSS_EXT or ":" in ln):
            hex_hits = HEX.findall(ln)
        fn_hits = FUNC_COLOR.findall(ln)
        if hex_hits or fn_hits:
            what = (hex_hits + fn_hits)[0]
            out.append(Finding("CC1", "Minor", "high" if hex_hits else "medium", "likely", rel, i,
                               "raw color %s in a component file: a theme change will miss it" % what.strip("("),
                               "use a semantic token (bg-primary, text-muted-foreground, var(--color-...)) or add a token"))
        if ext in MARKUP_EXT:
            m = PALETTE.search(ln)
            if m:
                out.append(Finding("CC2", "Minor", "high", "confirmed", rel, i,
                                   "raw palette class %s bypasses the theme and breaks dark mode" % m.group(0),
                                   "use a semantic token class or add a token (success, warning, info)"))
            m = ARB_PX.search(ln)
            if m:
                out.append(Finding("CC3", "Nit", "medium", "likely", rel, i,
                                   "arbitrary pixel value %s is off the spacing/type scale" % m.group(0),
                                   "use a scale step or a theme token"))
        if ext in CSS_EXT and not re.match(r"\s*@(media|container|supports|import)", ln):
            for m in CSS_PX.finditer(ln):
                if abs(float(m.group(1))) > 2:
                    out.append(Finding("CC3", "Nit", "medium", "likely", rel, i,
                                       "hard-coded %spx outside token definitions" % m.group(1),
                                       "use a spacing/radius/size token (var(--space-4), rem on the scale)"))
                    break
        if re.search(r"transition\s*:\s*all\b|\btransition-all\b", ln):
            out.append(Finding("CC8", "Minor", "high", "confirmed", rel, i,
                               "transition on all properties animates layout and causes jank",
                               "transition only the properties that change (color, opacity, transform) with motion tokens"))
        if ext in CSS_EXT:
            if re.search(r"outline\s*:\s*(none|0)\b", ln) and "focus-visible" not in text:
                out.append(Finding("CC4", "Major", "medium", "likely", rel, i,
                                   "outline removed and no :focus-visible rule in this file: keyboard users lose the focus indicator",
                                   "add a :focus-visible ring from the focus token"))
        elif ext in MARKUP_EXT:
            if re.search(r"\b(?:focus:)?outline-none\b|\boutline-0\b", ln):
                window = "\n".join(lines[max(0, i - 4): i + 3])
                if "focus-visible:" not in window and "ring" not in window and "outline" not in window.replace("outline-none", ""):
                    out.append(Finding("CC4", "Major", "medium", "likely", rel, i,
                                       "outline removed with no focus-visible replacement nearby: keyboard focus is invisible",
                                       "add focus-visible:ring-2 focus-visible:ring-ring (or the project's focus token)"))
        if ext in MARKUP_EXT:
            for m in EMOJI.finditer(ln):
                out.append(Finding("CC10", "Minor", "medium", "likely", rel, i,
                                   "emoji character %r in markup: house rule is no emojis as icons or decoration" % m.group(0),
                                   "use an icon from the project's icon library"))
                break
            if re.search(r"\bspace-[xy]-\d", ln):
                out.append(Finding("CC9", "Nit", "high", "confirmed", rel, i,
                                   "space-x/space-y utility (breaks with conditional children and RTL)",
                                   "use flex with gap-*"))
            if re.search(r"\bdark:(?:bg|text|border)-", ln):
                out.append(Finding("CC9", "Minor", "high", "confirmed", rel, i,
                                   "manual dark: color override instead of a token that carries both modes",
                                   "use semantic tokens defined for :root and .dark"))


def check_markup(path, rel, text, out):
    # CC5 icon-only buttons
    for m in re.finditer(r"<(button|Button|IconButton)\b" + TAG_ATTRS + r">(.*?)</\1>", text, re.S):
        attrs, inner = m.group(2), m.group(3)
        if re.search(r"aria-label|aria-labelledby|\btitle=", attrs):
            continue
        has_icon = re.search(r"<(?:svg|[A-Z]\w*)\b", inner) is not None or re.search(r"size=[\"']icon", attrs)
        stripped = re.sub(r"<[^>]*>", "", inner)
        stripped = re.sub(r"\{[^}]*\}", "", stripped).strip()
        if has_icon and not stripped and "sr-only" not in inner and "aria-label" not in inner:
            out.append(Finding("CC5", "Major", "high", "confirmed", rel, line_of(text, m.start()),
                               "icon-only button has no accessible name: a screen reader announces just 'button'",
                               "add aria-label (or visually hidden text) describing the action"))
    # CC6 unlabeled inputs
    label_ids = set(re.findall(r"(?:htmlFor|for)=[\"']([^\"']+)[\"']", text))
    has_expr_for = re.search(r"htmlFor=\{", text) is not None
    spans = [(m.start(), m.end()) for m in re.finditer(r"<(?:label|Label|FieldLabel)\b.*?</(?:label|Label|FieldLabel)>", text, re.S)]
    for m in re.finditer(r"<(input|textarea|select|Input|Textarea|Select)\b" + TAG_ATTRS + r"/?>", text):
        attrs = m.group(2)
        if "{..." in attrs:
            continue
        if re.search(r"type=[\"'](?:hidden|submit|button|reset|image)[\"']", attrs):
            continue
        if re.search(r"aria-label|aria-labelledby", attrs):
            continue
        idm = re.search(r"\bid=[\"']([^\"']+)[\"']", attrs)
        if idm and idm.group(1) in label_ids:
            continue
        if re.search(r"\bid=\{", attrs) and has_expr_for:
            continue
        if any(a <= m.start() < b for a, b in spans):
            continue
        out.append(Finding("CC6", "Major", "medium", "likely", rel, line_of(text, m.start()),
                           "field has no label (placeholder is not a label): a screen reader user hears an unnamed edit box",
                           "add a visible <label htmlFor>, or aria-label for a search-style field"))
    # CC7 clickable div/span
    for m in re.finditer(r"<(div|span)\b" + TAG_ATTRS + r">", text):
        attrs = m.group(2)
        if re.search(r"\bonClick=", attrs) and not re.search(r"\brole=", attrs):
            out.append(Finding("CC7", "Major", "high", "confirmed", rel, line_of(text, m.start()),
                               "%s with onClick and no role: not focusable, not operable by keyboard" % m.group(1),
                               "use <button> (or <a href>) instead"))
    # CC9 shadcn composition slips
    if re.search(r"<DialogContent\b|<SheetContent\b|<DrawerContent\b", text) and not re.search(r"<(?:Dialog|Sheet|Drawer)Title\b", text):
        pos = re.search(r"<(?:Dialog|Sheet|Drawer)Content\b", text).start()
        out.append(Finding("CC9", "Major", "high", "confirmed", rel, line_of(text, pos),
                           "dialog-like content with no Title: the dialog has no accessible name",
                           "add DialogTitle/SheetTitle/DrawerTitle (className sr-only if hidden by design)"))
    if "<AvatarImage" in text and "<AvatarFallback" not in text:
        out.append(Finding("CC9", "Minor", "high", "confirmed", rel, line_of(text, text.index("<AvatarImage")),
                           "AvatarImage with no AvatarFallback: a failed image leaves an empty circle",
                           "add AvatarFallback with initials"))
    for m in re.finditer(r"<img\b" + TAG_ATTRS + r"/?>", text):
        if not re.search(r"\balt=", m.group(1)) and "{..." not in m.group(1):
            out.append(Finding("CC9", "Major", "high", "confirmed", rel, line_of(text, m.start()),
                               "img without alt: screen readers read the file name",
                               'add meaningful alt text, or alt="" if decorative'))


def collect(paths):
    files = []
    for p in paths:
        if os.path.isfile(p):
            files.append(p)
            continue
        for root, dirs, names in os.walk(p):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
            for n in sorted(names):
                files.append(os.path.join(root, n))
    return files


def scan_file(path, root_hint):
    ext = os.path.splitext(path)[1].lower()
    if ext not in CODE_EXT:
        return []
    parts = set(os.path.normpath(path).split(os.sep))
    base = os.path.basename(path).lower()
    if parts & TOKEN_DIRS or base.startswith(("tailwind.config", "tokens", "theme")) and ext in {".js", ".ts", ".mjs"}:
        return []
    try:
        if os.path.getsize(path) > MAX_BYTES:
            return []
        with open(path, encoding="utf-8", errors="replace") as f:
            text = f.read()
    except OSError:
        return []
    out = []
    rel = os.path.relpath(path, root_hint) if root_hint else path
    if ext in {".ts", ".js", ".mjs"}:
        return out  # no markup: skip color checks to avoid noise in config/logic files
    check_colors_and_units(path, rel, text, ext, out)
    if ext in MARKUP_EXT:
        check_markup(path, rel, text, out)
    return out


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    as_json = "--json" in argv
    no_fail = "--no-fail" in argv
    if "--help" in argv or "-h" in argv:
        sys.stdout.write(__doc__)
        return 0
    if not args:
        sys.stderr.write(__doc__)
        return 2
    for a in args:
        if not os.path.exists(a):
            sys.stderr.write("path not found: %s\n" % a)
            return 2
    files = collect(args)
    findings = []
    for f in files:
        findings.extend(scan_file(f, None))
    order = {"Critical": 0, "Major": 1, "Minor": 2, "Nit": 3}
    findings.sort(key=lambda x: (order[x.d["severity"]], x.d["file"], x.d["line"]))
    counts = {k: sum(1 for x in findings if x.d["severity"] == k) for k in order}
    if as_json:
        print(json.dumps({"counts": counts, "findings": [x.d for x in findings]}, indent=2))
    else:
        print("component-check: %d files scanned, %d Critical / %d Major / %d Minor / %d Nit (candidates; confirm by reading)" % (
            len(files), counts["Critical"], counts["Major"], counts["Minor"], counts["Nit"]))
        for x in findings:
            print(x.text())
    bad = counts["Critical"] + counts["Major"]
    return 0 if (no_fail or not bad) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
