#!/usr/bin/env python3
"""Find candidate design and copy tells in source files, with file:line.

Needs Python 3.8+ and nothing else. On Windows, run it with `py` instead of `python3`.

  python3 tells-scan.py src/                       scan a folder (skips node_modules, .git, build output)
  python3 tells-scan.py app/page.tsx app/globals.css
  python3 tells-scan.py src/ --only copy            copy tells only (or --only visual)
  python3 tells-scan.py src/ --json                 machine-readable
  python3 tells-scan.py src/ --max 20               show up to 20 hits per rule per file (default 5)

Every hit is a CANDIDATE: confirm it by looking at the rendered page before calling it a finding.
Rule IDs match references/craft-floor-and-tells.md (FL-, VT-) and references/copy.md (CT-).
Exit code: 0 nothing found, 1 candidates found, 2 a usage error.
"""
import argparse
import datetime
import json
import os
import re
import sys

SKIP_DIRS = {"node_modules", ".git", "dist", "build", ".next", "out", "coverage", ".turbo", ".vercel",
             "vendor", ".svelte-kit", ".astro", ".cache", ".parcel-cache", "storybook-static", ".studio"}
MARKUP = {".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte", ".astro"}
STYLE = {".css", ".scss", ".sass", ".less"}
SCRIPT = {".js", ".ts", ".mjs", ".cjs"}
TEXT = {".md", ".mdx"}
TOKEN_FILE = re.compile(r"(tailwind\.config|(^|[./_-])tokens?[./_-]|theme\.(js|ts|mjs|cjs|json)$|design-tokens)", re.I)
COPY_JSON = re.compile(r"(locale|i18n|messages|lang|content|copy)", re.I)

# id -> (tier, area, message, instead)
RULES = {
    "FL-2a": ("Floor", "visual", "100vw width causes horizontal scroll when a scrollbar shows", "width: 100%"),
    "FL-2b": ("Floor", "visual", "100vh height breaks under mobile browser bars", "dvh or svh units (h-dvh, min-h-svh)"),
    "FL-3": ("Floor", "visual", "outline removed and no :focus-visible style anywhere in this file", "a visible focus-visible ring, 3:1, instant"),
    "FL-5": ("Floor", "visual", "raw color value outside the token block", "a role token (CSS variable or theme color)"),
    "FL-7": ("Floor", "visual", "animation or transitions found but no reduced-motion handling anywhere scanned", "prefers-reduced-motion / motion-safe / useReducedMotion"),
    "FL-10": ("Floor", "visual", "text smaller than 12px", "12px minimum; body 16px (14px dense UI)"),
    "VT-1": ("Floor", "visual", "purple / indigo / violet gradient (the generated-product look)", "one anchor hue mixed for this product; solid fills"),
    "VT-3": ("Reflex", "visual", "gradient-filled text", "emphasis by size, weight or a second line"),
    "VT-4": ("Reflex", "visual", "framework stock swatch used as a color", "a brand color mixed for this product, as a token"),
    "VT-5": ("Reflex", "visual", "pure black or pure white", "neutrals tinted toward the anchor hue"),
    "VT-11": ("Reflex", "visual", "glow or blurred orb (zero-offset colored shadow, big blur)", "solid surfaces; shadows with offset and blur; glow only as real light"),
    "VT-12": ("Reflex", "visual", "backdrop blur (glass): is there something real behind it?", "glass only over real content, contrast checked on the worst backdrop"),
    "VT-16": ("Reflex", "visual", "only default faces in use", "a display face chosen for the direction"),
    "VT-17": ("Reflex", "visual", "more than three font families", "display + body + one outlier at most"),
    "VT-19": ("Reflex", "visual", "tracked small capitals on a label", "body face one step smaller, sentence case, no tracking"),
    "VT-20": ("Floor", "visual", "eyebrow / kicker label right before a heading", "delete it, or make its fact the heading"),
    "VT-21": ("Reflex", "visual", "monospace on small labels", "mono only for code and real readouts"),
    "VT-29": ("Reflex", "visual", "thick colored side stripe", "a hairline, a tinted surface, or nothing"),
    "VT-30": ("Reflex", "visual", "hard offset shadow with no blur", "offset + blur, or an edge, as the system decides"),
    "VT-31": ("Reflex", "visual", "border and a wide soft shadow on one element", "one edge language per surface"),
    "VT-32": ("Reflex", "visual", "one radius on almost everything", "radius by role; nested radii concentric"),
    "VT-50": ("Reflex", "visual", "template punctuation (middle-dot strings, glued arrows, WORD - fragment)", "line breaks, columns, a verb as the label"),
    "VT-51": ("Floor", "visual", "emoji or pictograph in the UI", "an icon from the project's one library"),
    "VT-52": ("Reflex", "visual", "more than one icon library", "one library per project"),
    "VT-55": ("Floor", "visual", "content hidden at rest until a script reveals it", "visible by default; hide only under a class the script adds"),
    "VT-56": ("Floor", "visual", "transition: all, or animating layout properties", "list properties; animate transform and opacity"),
    "CT-1": ("Reflex", "copy", "vague call to action", "verb + outcome (\"Download report\")"),
    "CT-5": ("Reflex", "copy", "hype word standing in for a fact", "the fact it replaced"),
    "CT-6": ("Reflex", "copy", "stock marketing line", "say what it does in the product's own nouns"),
    "CT-7": ("Floor", "copy", "placeholder residue", "real content or a marked slot"),
    "CT-9": ("Floor", "copy", "round proof figure: is it real and sourced?", "only figures the owner gives, with unit and source"),
    "CT-14": ("Reflex", "copy", "virtue word about ourselves", "show it with a fact or an admission"),
    "CT-16": ("Reflex", "copy", "filler construction (-ing rider, 'serves as', 'plays a key role')", "plain 'is' / 'has'; the fact first"),
    "CT-18": ("Reflex", "copy", "em dashes used as the default joint", "full stops, colons, brackets"),
    "CT-19": ("Reflex", "copy", "the page talking about itself", "cut it; say the thing"),
    "CT-26": ("Reflex", "copy", "stale copyright year", "the current year"),
}

COLOR_LIT = r"(#[0-9a-fA-F]{3,8}\b|\b(?:rgba?|hsla?|oklch|oklab|lab|lch)\([^)]*\))"
STOCK_HEX = {"#6366f1", "#4f46e5", "#8b5cf6", "#7c3aed", "#a855f7", "#9333ea", "#3b82f6", "#2563eb",
             "#10b981", "#0ea5e9", "#ec4899", "#d946ef"}
DEFAULT_FACES = {"inter", "roboto", "open sans", "poppins", "lato", "arial", "helvetica", "helvetica neue",
                 "segoe ui", "system-ui", "-apple-system", "blinkmacsystemfont", "ui-sans-serif", "geist"}
GENERIC_FACES = {"sans-serif", "serif", "monospace", "cursive", "fantasy", "system-ui", "ui-sans-serif",
                 "ui-serif", "ui-monospace", "-apple-system", "blinkmacsystemfont", "inherit", "initial",
                 "emoji", "math", "apple color emoji", "segoe ui emoji", "noto color emoji", "segoe ui symbol"}
ICON_LIBS = {
    "lucide": r"""['"](lucide-react|lucide|lucide-vue-next|lucide-svelte|@lucide/[\w-]+)['"]""",
    "heroicons": r"""['"]@heroicons/""",
    "react-icons": r"""['"]react-icons/""",
    "tabler": r"""['"]@tabler/icons""",
    "fontawesome": r"""(['"]@fortawesome/|class=["'][^"']*\bfa[srlbd]?\s+fa-)""",
    "phosphor": r"""['"](phosphor-react|@phosphor-icons/)""",
    "radix-icons": r"""['"]@radix-ui/react-icons['"]""",
    "material": r"""(['"]@mui/icons-material|material-icons|material-symbols)""",
    "bootstrap-icons": r"""(['"]bootstrap-icons|class=["'][^"']*\bbi\s+bi-)""",
    "feather": r"""['"](feather-icons|react-feather)['"]""",
}
HYPE = (r"seamless(ly)?|effortless(ly)?|robust|powerful|cutting[- ]edge|next[- ]gen(eration)?|world[- ]class|"
        r"best[- ]in[- ]class|revolutionar(y|ize|ise)|game[- ]chang(er|ing)|supercharge|unlock(s|ing)?|"
        r"unleash|elevate(s|d)?|empower(s|ing)?|leverage|synergy|reimagine(d)?|delve|tapestry|"
        r"testament to|realm|beacon|myriad|plethora|meticulous(ly)?|holistic|transformative|state[- ]of[- ]the[- ]art|"
        r"unparalleled|turbocharge|harness(es)?")
STOCK_LINES = [
    r"in today'?s (fast[- ]paced|digital|modern) (world|landscape|age)", r"unlock the (power|potential) of",
    r"the future of [\w ]+ is here", r"say goodbye to", r"whether you'?re an? [\w ]+ or", r"join (thousands|millions) of",
    r"trusted by (teams|companies|developers|thousands)", r"ready to (transform|take|level up|supercharge)",
    r"look no further", r"\bmade (simple|easy)\b", r"at your fingertips", r"in just a few clicks",
    r"it'?s not just an? [\w ]+,? it'?s", r"take [\w ]{1,20} to the next level", r"build(ing)? faster",
    r"all[- ]in[- ]one (platform|solution|tool)", r"streamline your", r"imagine a world where",
]
_EMOJI_RANGES = [(0x1F000, 0x1FAFF), (0x2600, 0x27BF), (0x2B50, 0x2B50), (0x2B55, 0x2B55), (0x23E9, 0x23FA)]
EMOJI = re.compile("[" + "".join(f"{chr(a)}-{chr(b)}" for a, b in _EMOJI_RANGES) + "]")
EMOJI_ESCAPE = re.compile(r"&#x(1F[0-9A-Fa-f]{3}|2[67][0-9A-Fa-f]{2});|&#(12[6-9]\d{3}|9[89]\d\d|10[01]\d\d);|\\u\{1F[0-9A-Fa-f]{3}\}|\\uD83[C-E]", re.I)


class Scanner:
    def __init__(self, only=None, max_per=5):
        self.only, self.max_per = only, max_per
        self.hits = []          # dicts
        self.counts = {}        # (file, rule) -> n
        self.global_fonts = {}  # face -> first (file, line)
        self.radii = {}         # value -> count
        self.icon_libs = {}     # lib -> first (file, line)
        self.motion_at = None
        self.reduced_motion = False
        self.dashes = {}        # file -> lines with em dashes

    def add(self, rule, path, line, text):
        tier, area, msg, instead = RULES[rule]
        if self.only and area != self.only:
            return
        key = (path, rule)
        self.counts[key] = self.counts.get(key, 0) + 1
        if self.counts[key] <= self.max_per:
            self.hits.append({"file": path, "line": line, "rule": rule, "tier": tier, "area": area,
                              "message": msg, "instead": instead, "text": text.strip()[:120]})

    # -------------------------------------------------------------- helpers
    @staticmethod
    def blank_comments(text, ext):
        """Replace comments with spaces, keeping newlines so line numbers hold."""
        keep = lambda m: re.sub(r"[^\n]", " ", m.group(0))
        text = re.sub(r"/\*.*?\*/", keep, text, flags=re.S)
        if ext in MARKUP or ext in TEXT:
            text = re.sub(r"<!--.*?-->", keep, text, flags=re.S)
        if ext in MARKUP | SCRIPT:
            text = re.sub(r"(?m)^\s*//.*$", keep, text)
            text = re.sub(r"\{/\*.*?\*/\}", keep, text, flags=re.S)
        return text

    @staticmethod
    def line_of(text, offset):
        return text.count("\n", 0, offset) + 1

    def css_regions(self, text, ext):
        """(start_offset, css_text) for every stylesheet region in the file."""
        if ext in STYLE:
            return [(0, text)]
        return [(m.start(1), m.group(1)) for m in re.finditer(r"<style[^>]*>(.*?)</style>", text, re.S | re.I)]

    # -------------------------------------------------------------- per-file
    def scan_file(self, path):
        ext = os.path.splitext(path)[1].lower()
        try:
            if os.path.getsize(path) > 1_500_000 or path.endswith((".min.css", ".min.js")):
                return
            raw = open(path, encoding="utf-8", errors="replace").read()
        except OSError:
            return
        if ext == ".json" and not COPY_JSON.search(path):
            return
        text = self.blank_comments(raw, ext)
        lines = text.split("\n")
        is_token_file = bool(TOKEN_FILE.search(os.path.basename(path)))
        has_focus_visible = bool(re.search(r"focus-visible", text))
        is_markup = ext in MARKUP

        if re.search(r"prefers-reduced-motion|motion-reduce:|motion-safe:|useReducedMotion|reducedMotion", text):
            self.reduced_motion = True
        for lib, pat in ICON_LIBS.items():
            m = re.search(pat, text)
            if m and lib not in self.icon_libs:
                self.icon_libs[lib] = (path, self.line_of(text, m.start()))
        for m in re.finditer(r"import\s*\{([^}]*)\}\s*from\s*['\"]next/font/google['\"]", text):
            for face in m.group(1).split(","):
                face = face.strip().split(" as ")[0].replace("_", " ").strip()
                if face:
                    self.global_fonts.setdefault(face.lower(), (path, self.line_of(text, m.start())))
        for m in re.finditer(r"fonts\.googleapis\.com/css2?\?([^\"'\s>]+)", text):
            for fam in re.findall(r"family=([^:&]+)", m.group(1)):
                self.global_fonts.setdefault(fam.replace("+", " ").lower(), (path, self.line_of(text, m.start())))

        for i, line in enumerate(lines, 1):
            low = line.lower()
            if self.motion_at is None and re.search(r"@keyframes|\banimation\s*:|\btransition\s*:\s*(?!none)|\banimate-[a-z]|from ['\"](framer-motion|motion/react|gsap)['\"]", line):
                self.motion_at = (path, i)
            # ---- visual, line level
            if re.search(r"transition(-property)?\s*:\s*all\b|\btransition-all\b|transition\s*:[^;{}]*\b(width|height|top|left|margin|padding)\b", line):
                self.add("VT-56", path, i, line)
            if re.search(r"\bwidth\s*:\s*100vw|\bw-screen\b", line):
                self.add("FL-2a", path, i, line)
            if re.search(r"\b(min-)?height\s*:\s*100vh|\b(min-)?h-screen\b", line):
                self.add("FL-2b", path, i, line)
            if not has_focus_visible and re.search(r"outline\s*:\s*(none|0)\b|\boutline-none\b", line):
                self.add("FL-3", path, i, line)
            if re.search(r"background-clip\s*:\s*text|\bbg-clip-text\b", line):
                self.add("VT-3", path, i, line)
            if re.search(r"backdrop-filter\s*:\s*blur|\bbackdrop-blur", line):
                self.add("VT-12", path, i, line)
            if re.search(r"\b(bg-gradient-to|bg-linear-to|bg-radial|bg-conic)-?\w*\b[^\"'`]*\b(from|via|to)-(indigo|violet|purple|fuchsia)-\d", line) \
                    or re.search(r"\b(from|via)-(indigo|violet|purple|fuchsia)-\d+[^\"'`]*\bto-(blue|sky|cyan|pink|indigo|violet|purple|fuchsia)-\d", line):
                self.add("VT-1", path, i, line)
            if re.search(r"(?:-gradient\()[^;]*", line) and self.gradient_is_violet(line):
                self.add("VT-1", path, i, line)
            if re.search(r"\b(bg|text|border|ring|from|via|to|fill|stroke|outline|decoration|shadow|divide|accent|caret)-(indigo|violet|purple|blue|sky|emerald|slate)-(500|600)\b", line) \
                    or any(h in low for h in STOCK_HEX):
                self.add("VT-4", path, i, line)
            if not is_token_file and re.search(r"(?<![\w-])#(000|000000|fff|ffffff)\b|rgb\(\s*0\s*,\s*0\s*,\s*0\s*\)|rgb\(\s*255\s*,\s*255\s*,\s*255\s*\)|\b(bg|text)-(black|white)\b", low):
                self.add("VT-5", path, i, line)
            if re.search(r"box-shadow\s*:\s*0(px)?\s+0(px)?\s+(\d{2,})px[^;]*(#[0-9a-f]{3,8}|rgba?\(|hsla?\(|oklch\()", low) \
                    and not re.search(r"rgba?\(\s*0\s*,\s*0\s*,\s*0", low) \
                    or re.search(r"\bshadow-\[0_0_\d{2,}px|\bdrop-shadow-\[0_0_|\bblur-(2xl|3xl)\b|filter\s*:\s*blur\(\s*([4-9]\d|\d{3,})px", low):
                self.add("VT-11", path, i, line)
            if re.search(r"border-(left|inline-start)(-width)?\s*:\s*([2-9]|\d{2,})px|\bborder-l-([2-9]|\[[2-9]px\])\b|\bborder-s-([2-9])\b", low):
                self.add("VT-29", path, i, line)
            if re.search(r"box-shadow\s*:\s*-?[1-9]\d*px\s+-?[1-9]\d*px\s+0(px)?\s", low) or re.search(r"\bshadow-\[-?[1-9]\d*px_-?[1-9]\d*px_0(px)?_", low):
                self.add("VT-30", path, i, line)
            for cls in re.findall(r"(?:class|className)\s*=\s*[\"'{`]+([^\"'`}]*)", line):
                c = " " + cls + " "
                if re.search(r"\suppercase\s", c) and re.search(r"\stracking-(wide|wider|widest|\[[0-9.]+(em|px|rem)\])\s", c):
                    rule = "VT-20" if self.heading_follows(lines, i) else "VT-19"
                    self.add(rule, path, i, line)
                elif re.search(r"\s(eyebrow|kicker|overline|pretitle|supertitle)[\s_-]", c) and self.heading_follows(lines, i):
                    self.add("VT-20", path, i, line)
                if re.search(r"\sfont-mono\s", c) and re.search(r"\s(text-xs|text-\[1[01]px\]|uppercase)\s", c):
                    self.add("VT-21", path, i, line)
                if re.search(r"\sborder(-\[1px\])?\s", c) and re.search(r"\sshadow-(lg|xl|2xl)\s", c):
                    self.add("VT-31", path, i, line)
                for r in re.findall(r"\srounded(-[a-z0-9]+|-\[[^\]]+\])?(?=\s)", c):
                    self.radii[r or "-default"] = self.radii.get(r or "-default", 0) + 1
            m = re.search(r"text-\[(\d+(?:\.\d+)?)px\]|font-size\s*:\s*(\d+(?:\.\d+)?)(px|rem)", low)
            if m:
                size = float(m.group(1) or m.group(2))
                if (m.group(3) == "rem" and size < 0.75) or (m.group(3) != "rem" and size < 12):
                    self.add("FL-10", path, i, line)
            if is_markup or ext in TEXT or ext == ".json":
                self.scan_text_line(path, i, line, ext)
            # raw colors in markup and scripts (inline styles, arbitrary values)
            if not is_token_file and ext in MARKUP | SCRIPT:
                if re.search(r"\b[a-z-]+-\[(#[0-9a-fA-F]{3,8}|(rgb|hsl|oklch)a?\()", line) \
                        or re.search(r"style\s*=\s*[\"{][^>]*?(color|background|border|fill|stroke)[^>]*?" + COLOR_LIT, line, re.I):
                    self.add("FL-5", path, i, line)

        # ---- visual, rule level (stylesheets and <style> blocks)
        for start, css in self.css_regions(text, ext):
            for m in re.finditer(r"([^{}]+)\{([^{}]*)\}", css):
                sel, body = m.group(1).strip(), m.group(2)
                line = self.line_of(text, start + m.start(2))
                bl = body.lower()
                for fam in re.findall(r"font-family\s*:\s*([^;]+)", bl):
                    first = fam.split(",")[0].strip().strip("'\"")
                    if first.startswith("var("):
                        continue
                    for face in [f.strip().strip("'\"") for f in fam.split(",")]:
                        if face and face not in GENERIC_FACES and not face.startswith("var("):
                            self.global_fonts.setdefault(face, (path, line))
                for name, val in re.findall(r"(--font[\w-]*)\s*:\s*([^;]+)", bl):
                    for face in [f.strip().strip("'\"") for f in val.split(",")]:
                        if face and face not in GENERIC_FACES and not face.startswith("var("):
                            self.global_fonts.setdefault(face, (path, line))
                if "text-transform" in bl and re.search(r"text-transform\s*:\s*uppercase", bl):
                    ls = re.search(r"letter-spacing\s*:\s*(-?[\d.]+)(em|px|rem)", bl)
                    if ls and ((ls.group(2) in ("em", "rem") and float(ls.group(1)) > 0.03) or (ls.group(2) == "px" and float(ls.group(1)) >= 0.5)):
                        rule = "VT-20" if re.search(r"eyebrow|kicker|overline|pretitle", sel) else "VT-19"
                        self.add(rule, path, line, f"{sel} {{ uppercase; letter-spacing {ls.group(1)}{ls.group(2)} }}")
                if re.search(r"(^|[\s,])border(-[a-z]+)?\s*:\s*1px", bl):
                    sh = re.search(r"box-shadow\s*:\s*[^;]*?\s(\d{2,})px", bl)
                    if sh and int(sh.group(1)) >= 24:
                        self.add("VT-31", path, line, sel)
                if re.search(r"(^|;|\s)opacity\s*:\s*0\s*(;|$)", bl) and re.search(r"reveal|fade|aos|animate|appear|scroll|inview|in-view", sel) \
                        and not re.search(r"\.js\b|\.is-|\.no-js|:not\(", sel) and "@starting-style" not in sel:
                    self.add("VT-55", path, line, sel)
                for r in re.findall(r"border-radius\s*:\s*([\d.]+(?:px|rem|em|%))", bl):
                    self.radii[r] = self.radii.get(r, 0) + 1
                if not is_token_file:
                    for decl in re.findall(r"(?:^|;)\s*([a-z-]+)\s*:\s*([^;]+)", body, re.I):
                        prop, val = decl[0].lower(), decl[1]
                        if prop.startswith("--") or prop in ("content",):
                            continue
                        if re.search(COLOR_LIT, val) and not re.search(r"\bvar\(", val):
                            self.add("FL-5", path, line, f"{sel} {{ {prop}: {val.strip()} }}")
                            break
                        if prop == "font-family" and not re.search(r"\bvar\(", val) and "@font-face" not in sel:
                            self.add("FL-5", path, line, f"{sel} {{ font-family: {val.strip()} }}")
                            break

    @staticmethod
    def heading_follows(lines, i):
        """True when a heading opens later on line i (1-based) or within the next three lines."""
        current = lines[i - 1]
        rest = current[current.find("</") + 2:] if "</" in current else ""
        window = rest + "\n" + "\n".join(lines[i:i + 3])
        return bool(re.search(r"<(h[1-3]|Heading|Title|CardTitle)\b", window))

    @staticmethod
    def gradient_is_violet(line):
        for g in re.findall(r"-gradient\(([^;]*)", line):
            hues = []
            for c in re.findall(r"#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b", g):
                h = c[1:]
                if len(h) == 3:
                    h = "".join(x * 2 for x in h)
                r, gg, b = (int(h[k:k + 2], 16) / 255 for k in (0, 2, 4))
                mx, mn = max(r, gg, b), min(r, gg, b)
                if mx - mn < 0.25:
                    continue
                if mx == r:
                    hue = (60 * ((gg - b) / (mx - mn))) % 360
                elif mx == gg:
                    hue = 60 * ((b - r) / (mx - mn)) + 120
                else:
                    hue = 60 * ((r - gg) / (mx - mn)) + 240
                hues.append(hue)
            for m in re.findall(r"oklch\(\s*[\d.%]+\s+([\d.]+)\s+([\d.]+)", g):
                if float(m[0]) > 0.08:
                    hues.append(float(m[1]) - 30)  # rough OKLCH -> HSL hue shift for the violet band
            if any(250 <= h <= 300 for h in hues) and len(hues) >= 2:
                return True
        return False

    def scan_text_line(self, path, i, line, ext):
        stripped = line.strip()
        if not stripped or re.match(r"(import|export)\s", stripped):
            return
        # drop class attributes so utility names do not trigger copy rules
        txt = re.sub(r"(class|className|style|href|src|d)\s*=\s*(\"[^\"]*\"|'[^']*'|\{`[^`]*`\})", " ", line)
        low = txt.lower()
        if EMOJI.search(txt) or EMOJI_ESCAPE.search(txt):
            self.add("VT-51", path, i, line)
        if re.search(r"\S\s+(·|&middot;|&#183;)\s+\S[^<]*\s(·|&middot;|&#183;)\s", txt) or re.search(r"(→|&rarr;|-&gt;)\s*</(a|button|Link)>", txt) \
                or re.search(r">\s*[A-Z]{3,}\s+[—–]\s+\w", txt):
            self.add("VT-50", path, i, line)
        if re.search(r">\s*(submit|ok|click here|learn more|read more|get started)\s*<|value=[\"'](submit|ok)[\"']", low):
            self.add("CT-1", path, i, line)
        if re.search(r"\b(" + HYPE + r")\b", low):
            self.add("CT-5", path, i, line)
        if any(re.search(p, low) for p in STOCK_LINES):
            self.add("CT-6", path, i, line)
        if re.search(r"lorem ipsum|\[(company|product|your) name\]|\bjane doe\b|\bjohn (doe|smith)\b|\bacme\b|certainly!|i hope this helps", low) \
                or (ext in (".html", ".htm", ".md") and re.search(r"\{\{\s*\w+\s*\}\}", txt)):
            self.add("CT-7", path, i, line)
        if re.search(r"\b\d+(\.\d+)?x (faster|better|more|cheaper)\b|\b\d{1,3}(,\d{3})+\+?\s+(teams|users|customers|companies|developers|businesses)\b|\b\d{2,3}%\s+(of\s+)?(customers|users|clients)?\s*(satisf|happy|recommend)", low):
            self.add("CT-9", path, i, line)
        if re.search(r"\b(honest(ly)?|genuine(ly)?|truly|thoughtful(ly)?|intentional(ly)?|carefully crafted|lovingly)\b", low):
            self.add("CT-14", path, i, line)
        if re.search(r",\s+(ensuring|allowing you to|enabling|empowering)\b|\b(serves|stands) as\b|plays an? (key|vital|crucial|pivotal) role", low):
            self.add("CT-16", path, i, line)
        if re.search(r"\bthis section (shows|covers|explains)|below,? you'?ll find|here are \d+ (reasons|ways)|we'?ve added\b", low):
            self.add("CT-19", path, i, line)
        year = datetime.date.today().year
        for y, rng in re.findall(r"(?:©|&copy;|copyright)\s*(\d{4})(\s*[-–]\s*\d{4})?", low):
            if not rng and int(y) < year:
                self.add("CT-26", path, i, line)
        self.dashes.setdefault(path, []).extend([i] * txt.count("—"))

    # -------------------------------------------------------------- global
    def finish(self):
        for path, where in self.dashes.items():
            if len(where) > 3:
                self.add("CT-18", path, where[0], f"{len(where)} em dashes in this file")
        faces = {f for f in self.global_fonts if f not in GENERIC_FACES}
        if faces and all(f in DEFAULT_FACES for f in faces):
            path, line = next(iter(self.global_fonts.values()))
            self.add("VT-16", path, line, ", ".join(sorted(faces)))
        if len(faces) > 3:
            path, line = next(iter(self.global_fonts.values()))
            self.add("VT-17", path, line, ", ".join(sorted(faces)))
        if len(self.icon_libs) > 1:
            libs = sorted(self.icon_libs)
            path, line = self.icon_libs[libs[1]]
            self.add("VT-52", path, line, ", ".join(libs))
        if self.motion_at and not self.reduced_motion:
            self.add("FL-7", self.motion_at[0], self.motion_at[1], "first animation found here")
        total = sum(self.radii.values())
        if total >= 8:
            top, n = max(self.radii.items(), key=lambda kv: kv[1])
            if n / total >= 0.8 and top not in ("-none", "0", "0px", "-full", "50%", "9999px"):
                self.add("VT-32", "(all files)", 0, f"rounded{top if top.startswith('-') else ': ' + top} on {n} of {total} rounded elements")


def walk(paths):
    exts = MARKUP | STYLE | SCRIPT | TEXT | {".json"}
    for p in paths:
        if os.path.isfile(p):
            yield p
            continue
        for root, dirs, files in os.walk(p):
            dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS and not d.startswith("."))
            for f in sorted(files):
                if os.path.splitext(f)[1].lower() in exts:
                    yield os.path.join(root, f)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="+", help="files or folders")
    ap.add_argument("--only", choices=["visual", "copy"])
    ap.add_argument("--max", type=int, default=5, help="hits shown per rule per file")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    missing = [p for p in a.paths if not os.path.exists(p)]
    if missing:
        print(f"error: not found: {', '.join(missing)}", file=sys.stderr)
        return 2
    s = Scanner(a.only, a.max)
    n_files = 0
    for f in walk(a.paths):
        n_files += 1
        s.scan_file(f)
    s.finish()
    hits = sorted(s.hits, key=lambda h: (h["file"], h["line"], h["rule"]))
    hidden = {k: v - a.max for k, v in s.counts.items() if v > a.max}
    if a.json:
        print(json.dumps({"files": n_files, "hits": hits, "more": {f"{k[0]}::{k[1]}": v for k, v in hidden.items()}}, indent=2))
    else:
        current = None
        for h in hits:
            if h["file"] != current:
                current = h["file"]
                print(f"\n{current}")
            loc = f":{h['line']}" if h["line"] else ""
            print(f"  {loc or '-':>6}  [{h['rule']} {h['tier']}] {h['message']} -> {h['instead']}")
            print(f"          {h['text']}")
        for (f, rule), extra in sorted(hidden.items()):
            print(f"  ({f}: {extra} more {rule} hits; use --max)")
        by_tier = {}
        for (f, rule), n in s.counts.items():
            by_tier[RULES[rule][0]] = by_tier.get(RULES[rule][0], 0) + n
        summary = ", ".join(f"{n} {t}" for t, n in sorted(by_tier.items())) or "no candidates"
        print(f"\n{n_files} files scanned: {summary}. Candidates only: confirm each by looking at the page.")
    return 1 if s.counts else 0


if __name__ == "__main__":
    sys.exit(main())
