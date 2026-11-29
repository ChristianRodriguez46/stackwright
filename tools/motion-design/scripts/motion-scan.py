#!/usr/bin/env python3
"""motion-scan: static scan for motion problems in CSS, HTML and JS/TS files.

Reports candidates with file:line. It finds patterns, not taste: confirm each
by reading the code. Needs Python 3.8+ and nothing else.

Usage:
  python3 -I motion-scan.py PATH [PATH ...] [--max-ms 600] [--json] [--fail-on major]
  (Windows: py -3 -I motion-scan.py ...)

Rules:
  MS-01 Major  `transition: all` (or Tailwind transition-all)
  MS-02 Major  animating width/height/top/left/right/bottom/margin/padding
  MS-03 Major  motion in a file with no prefers-reduced-motion handling
  MS-04 Minor  duration above --max-ms on a non-looping transition/animation
  MS-05 Minor  scale(0) start (use 0.9 to 0.97 with opacity 0)
  MS-06 Minor  hover transform with no (hover: hover) gate in the same file
Exit code: 0 no findings at or above --fail-on (default: never fails, prints only),
1 findings at or above it, 2 usage error.
"""
import argparse, json, os, re, sys

EXT = {'.css', '.scss', '.sass', '.less', '.html', '.htm', '.js', '.jsx', '.ts',
       '.tsx', '.vue', '.svelte', '.mjs', '.astro'}
SKIP_DIRS = {'node_modules', '.git', 'dist', 'build', '.next', '.nuxt', 'coverage', '.studio'}
LAYOUT = r'(?:width|height|top|left|right|bottom|margin(?:-[a-z]+)?|padding(?:-[a-z]+)?|max-height|min-height)'
SEV = {'Critical': 3, 'Major': 2, 'Minor': 1, 'Nit': 0}

RE_TRANS_ALL = re.compile(r'(?<![\w-])transition(?:-property)?\s*:\s*[^;{}]*\ball\b|(?<![\w-])transition-all\b')
RE_TRANS_DECL = re.compile(r'(?<![\w-])transition(?:-property)?\s*:\s*([^;{}]+)')
RE_KEYFRAMES = re.compile(r'@keyframes\s+[\w-]+\s*\{')
RE_LAYOUT_WORD = re.compile(r'(?<![\w-])' + LAYOUT + r'(?![\w-])')
RE_TIME = re.compile(r'(?<![\w.-])(\d*\.?\d+)(ms|s)\b')
RE_ANIM_DECL = re.compile(r'(?<![\w-])(?:animation|transition)\s*:\s*([^;{}]+)')
RE_SCALE0 = re.compile(r'scale\(\s*0\s*\)|scale-0\b')
RE_REDUCED = re.compile(r'prefers-reduced-motion|useReducedMotion|reducedMotion|motion-reduce|motion-safe|matchMedia')
RE_MOTION_USE = re.compile(r'@keyframes|(?<![\w-])animation\s*:|(?<![\w-])transition\s*:|animation-name|gsap\.|ScrollTrigger|'
                           r'whileInView|AnimatePresence|\.animate\(|motion\.\w+|startViewTransition|animation-timeline')
RE_HOVER_TRANSFORM = re.compile(r':hover[^{]*\{[^}]*transform\s*:|hover:(?:-?translate|scale|rotate)')
RE_HOVER_GATE = re.compile(r'hover:\s*hover|any-hover|pointer:\s*fine')


def lineno(text, pos):
    return text.count('\n', 0, pos) + 1


def keyframe_blocks(text):
    """Yield (start_pos, body) for each @keyframes block (brace matched)."""
    for m in RE_KEYFRAMES.finditer(text):
        depth, i = 1, m.end()
        while i < len(text) and depth:
            depth += {'{': 1, '}': -1}.get(text[i], 0)
            i += 1
        yield m.end(), text[m.end():i - 1]


def scan_text(path, text, max_ms):
    out = []

    def add(rule, sev, pos, msg, fix):
        out.append({'rule': rule, 'severity': sev, 'file': path, 'line': lineno(text, pos), 'message': msg, 'fix': fix})

    for m in RE_TRANS_ALL.finditer(text):
        add('MS-01', 'Major', m.start(), 'transition on all properties',
            'list only the properties that change (opacity, transform)')
    for m in RE_TRANS_DECL.finditer(text):
        if RE_LAYOUT_WORD.search(m.group(1)):
            add('MS-02', 'Major', m.start(), 'transition lists a layout property (' + RE_LAYOUT_WORD.search(m.group(1)).group(0) + ')',
                'animate transform/opacity instead (width to scale, top/left to translate); accordion height is the measured exception')
    for start, body in keyframe_blocks(text):
        # only property declarations inside frames
        for d in re.finditer(r'(?<![\w-])(' + LAYOUT + r')\s*:', body):
            add('MS-02', 'Major', start + d.start(), 'keyframes animate a layout property (' + d.group(1) + ')',
                'animate transform/opacity instead')
    for m in RE_ANIM_DECL.finditer(text):
        val = m.group(1)
        if 'infinite' in val:
            continue
        for t in RE_TIME.finditer(val):
            ms = float(t.group(1)) * (1000 if t.group(2) == 's' else 1)
            if ms > max_ms:
                add('MS-04', 'Minor', m.start(), 'duration %dms is above %dms' % (ms, max_ms),
                    'use a motion token; hero and ambient motion are the only long ones')
                break
    for m in RE_SCALE0.finditer(text):
        add('MS-05', 'Minor', m.start(), 'scale(0) start', 'start from 0.9 to 0.97 with opacity 0')
    if RE_HOVER_TRANSFORM.search(text) and not RE_HOVER_GATE.search(text):
        m = RE_HOVER_TRANSFORM.search(text)
        add('MS-06', 'Minor', m.start(), 'hover transform with no (hover: hover) and (pointer: fine) gate',
            'wrap pointer effects in @media (hover: hover) and (pointer: fine)')
    mu = RE_MOTION_USE.search(text)
    if mu and not RE_REDUCED.search(text):
        add('MS-03', 'Major', mu.start(), 'motion in a file with no prefers-reduced-motion handling',
            'add a designed reduced form (@media (prefers-reduced-motion: reduce), matchMedia or MotionConfig); '
            'if a global stylesheet covers it, confirm there and waive on the record')
    seen, uniq = set(), []
    for r in out:
        k = (r['rule'], r['line'], r['message'])
        if k not in seen:
            seen.add(k)
            uniq.append(r)
    return uniq


def iter_files(paths):
    for p in paths:
        if os.path.isfile(p):
            yield p
        else:
            for root, dirs, files in os.walk(p):
                dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
                for f in sorted(files):
                    if os.path.splitext(f)[1].lower() in EXT:
                        yield os.path.join(root, f)


def main(argv=None):
    ap = argparse.ArgumentParser(description='Static motion scan (candidates only).')
    ap.add_argument('paths', nargs='+')
    ap.add_argument('--max-ms', type=int, default=600)
    ap.add_argument('--json', action='store_true')
    ap.add_argument('--fail-on', choices=['critical', 'major', 'minor'], default=None)
    a = ap.parse_args(argv)
    for p in a.paths:
        if not os.path.exists(p):
            print('not found: ' + p, file=sys.stderr)
            return 2
    found = []
    for f in iter_files(a.paths):
        try:
            with open(f, encoding='utf-8', errors='replace') as fh:
                found += scan_text(f, fh.read(), a.max_ms)
        except OSError as e:
            print('skip %s: %s' % (f, e), file=sys.stderr)
    found.sort(key=lambda r: (-SEV[r['severity']], r['file'], r['line']))
    if a.json:
        print(json.dumps(found, indent=2))
    else:
        for r in found:
            print('[%s · medium · likely] %s:%d — %s (%s) -> %s' % (
                r['severity'], r['file'], r['line'], r['message'], r['rule'], r['fix']))
        print('%d candidate(s). Confirm each by reading; this scan cannot judge feel.' % len(found))
    if a.fail_on:
        floor = {'critical': 3, 'major': 2, 'minor': 1}[a.fail_on]
        if any(SEV[r['severity']] >= floor for r in found):
            return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
