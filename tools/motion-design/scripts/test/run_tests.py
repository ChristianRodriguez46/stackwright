#!/usr/bin/env python3
"""Self-test for motion-scan.py. Run: python3 -I scripts/test/run_tests.py"""
import importlib.util, json, os, subprocess, sys, io, contextlib

HERE = os.path.dirname(os.path.abspath(__file__))
SCAN = os.path.join(os.path.dirname(HERE), 'motion-scan.py')
FIX = os.path.join(HERE, 'fixtures')
spec = importlib.util.spec_from_file_location('motion_scan', SCAN)
ms = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ms)

fails = []


def check(name, cond):
    print(('PASS ' if cond else 'FAIL ') + name)
    if not cond:
        fails.append(name)


def scan(fname, **kw):
    p = os.path.join(FIX, fname)
    with open(p) as f:
        return ms.scan_text(p, f.read(), kw.get('max_ms', 600))


bad = scan('bad.css')
rules = {(r['rule'], r['line']) for r in bad}
check('MS-01 transition all on line 1', ('MS-01', 1) in rules)
check('MS-02 height transition on line 2', ('MS-02', 2) in rules)
check('MS-04 long duration on line 3', ('MS-04', 3) in rules)
check('MS-05 scale(0) on line 3', ('MS-05', 3) in rules)
check('MS-06 ungated hover on line 4', ('MS-06', 4) in rules)
check('MS-02 keyframes left on line 6', ('MS-02', 6) in rules)
check('MS-03 no reduced motion in bad.css', any(r['rule'] == 'MS-03' for r in bad))
good = scan('good.css')
check('good.css has zero findings', good == [])
check('ambient infinite 24s not flagged', not any(r['rule'] == 'MS-04' for r in good))
tsx = scan('bad.tsx')
check('tailwind transition-all flagged', any(r['rule'] == 'MS-01' for r in tsx))
check('tsx motion without reduced handling flagged', any(r['rule'] == 'MS-03' for r in tsx))
check('max-ms raises the bar', not any(r['rule'] == 'MS-04' for r in scan('bad.css', max_ms=2000)))

def run(args):
    r = subprocess.run([sys.executable, '-I', SCAN] + args, capture_output=True, text=True)
    return r.returncode, r.stdout
code, out = run([FIX, '--fail-on', 'major'])
check('exit 1 when major findings and --fail-on major', code == 1)
code, out = run([os.path.join(FIX, 'good.css'), '--fail-on', 'minor'])
check('exit 0 on clean file', code == 0)
code, out = run([os.path.join(FIX, 'bad.css'), '--json'])
check('json output parses', code == 0 and isinstance(json.loads(out), list))
code, out = run([os.path.join(FIX, 'nope')])
check('exit 2 on missing path', code == 2)
print('\n%d failed' % len(fails) if fails else '\nall passed')
sys.exit(1 if fails else 0)
