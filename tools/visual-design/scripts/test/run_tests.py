#!/usr/bin/env python3
"""Self-test for the visual-design scripts. Run: python3 scripts/test/run_tests.py
Needs Python 3.8+ only. Prints one line per check and exits 1 if any check fails."""
import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.path.dirname(HERE)
FIX = os.path.join(HERE, "fixtures")
failures = 0


def run(script, *args):
    p = subprocess.run([sys.executable, "-I", os.path.join(SCRIPTS, script), *args],
                       capture_output=True, text=True, cwd=FIX)
    return p.returncode, p.stdout, p.stderr


def check(name, ok, detail=""):
    global failures
    failures += not ok
    print(f"{'ok  ' if ok else 'FAIL'} {name}" + (f"  ({detail})" if detail and not ok else ""))


def ratio(fg_bg, kind="text"):
    code, out, _ = run("contrast-check.py", fg_bg, "--kind", kind, "--json")
    return json.loads(out)[0]


# ---- contrast-check: the owner's six worked themes (COLOR_SYSTEMS.md), truncated ratios
expected = {"#f4f1fb:#0b0816": 17.74, "#b4aacb:#211a3a": 7.50, "#0b0816:#8f6bff": 5.38,
            "#a3a3aa:#202023": 6.48, "#ffffff:#e5231b": 4.57, "#0f253b:#f9f7ee": 14.51,
            "#4b5a6a:#efe9db": 5.84, "#0e0f11:#59f015": 12.69, "#9cb5ad:#12231f": 7.48,
            "#fafafa:#050506": 19.51, "#ffffff:#5e27a5": 9.09, "#f08a24:#f9f7ee": 2.33}
for pair, want in expected.items():
    r = ratio(pair)
    check(f"contrast {pair} = {want}", abs(r["ratio"] - want) < 0.006, r["ratio"])
r = ratio("#e5231b:#0a0a0b")
check("graphite red fails as text (4.32)", not r["pass"] and r["ratio"] == 4.32, r)
check("graphite red passes as large text", ratio("#e5231b:#0a0a0b", "large")["pass"])
r = ratio("#5b6f6b:#06100e|#0c1816|#12231f")
check("worst of three backgrounds is surface-2", r["bg"] == "#12231f" and r["backgrounds"] == 3, r)
r = ratio("#647d67:#ffffff")  # 4.4957:1, which rounding would show as 4.50
check("4.4957 is shown as 4.49 and fails", not r["pass"] and r["ratio"] == 4.49, r["ratio"])
code, out, _ = run("contrast-check.py", "--oklch", "#8f6bff")
check("hex to OKLCH", "oklch(0.638 0.210 290)" in out, out)
code, out, _ = run("contrast-check.py", "--oklch", "oklch(0.7 0.35 150)")
check("out-of-gamut OKLCH is flagged", "outside sRGB" in out, out)
code, out, _ = run("contrast-check.py", "--best-text", "#87ca35", "#ffffff", "#0f253b")
check("best text on lime is navy", "best text on #87ca35: #0f253b" in out, out)
r = ratio("rgba(255,255,255,0.6):#0b0816")
check("alpha is composited", 7.0 < r["ratio"] < 7.5, r["ratio"])
r = ratio("color-mix(in oklch, #8f6bff 85%, black):#f4f1fb")
check("color-mix in oklch resolves", r["ratio"] > 4.5, r["ratio"])
code, _, err = run("contrast-check.py", "#zzz:#fff")
check("bad color exits 2", code == 2 and "bad hex" in err, err)
code, out, _ = run("contrast-check.py", "--css", "tokens-shadcn.css", "--pair", "foreground:background",
                   "--pair", "faint:background", "--pair", "color-on-brand:color-brand-hover", "--json")
res = json.loads(out)
check("css: shadcn bare HSL foreground passes", res[0]["pass"] and res[0]["fg_hex"] == "#020817", res[0])
check("css: faint grey fails", not res[1]["pass"], res[1])
check("css: var() fallback and color-mix chain resolve", res[2]["pass"] and res[2]["fg_hex"] == "#fffaf3", res[2])
code, out, _ = run("contrast-check.py", "--css", "tokens-shadcn.css", "--scope", ".dark",
                   "--pair", "foreground:background", "--json")
check("css: .dark scope overrides :root", json.loads(out)[0]["bg_hex"] == "#020817", out[:200])
with tempfile.TemporaryDirectory() as tmp:
    board = os.path.join(tmp, "board.html")
    code, out, _ = run("contrast-check.py", "--palettes", "directions.json", "--html", board, "--json")
    res = json.loads(out)
    fails = [r for r in res if not r["pass"]]
    check("palettes: Ember's muted text fails 3 times", code == 1 and len(fails) == 3
          and all(r["direction"] == "Ember" and r["label"].startswith("muted") for r in fails), fails)
    page = open(board, encoding="utf-8").read() if os.path.exists(board) else ""
    check("palettes: board written with all three directions",
          all(n in page for n in ("Harbour", "Ember", "Tidepool")) and "<!DOCTYPE html>" in page)
    check("palettes: role aliases resolve (accent-contrast: base)",
          any(r["label"] == "accent-contrast on accent" and r["direction"] == "Ember" for r in res))

# ---- tells-scan
code, out, _ = run("tells-scan.py", "site-generic", "--json", "--max", "50")
rules = {h["rule"] for h in json.loads(out)["hits"]}
want = {"FL-2a", "FL-2b", "FL-3", "FL-5", "FL-7", "FL-10", "VT-1", "VT-3", "VT-4", "VT-5", "VT-11", "VT-12",
        "VT-16", "VT-19", "VT-20", "VT-21", "VT-29", "VT-30", "VT-31", "VT-32", "VT-50", "VT-51", "VT-52",
        "VT-55", "VT-56", "CT-1", "CT-5", "CT-6", "CT-7", "CT-9", "CT-14", "CT-16", "CT-18", "CT-19", "CT-26"}
check("tells: generic site triggers every seeded rule", code == 1 and want <= rules, sorted(want - rules))
code, out, _ = run("tells-scan.py", "site-clean", "--json")
check("tells: clean site has no candidates", code == 0 and not json.loads(out)["hits"], out[:300])
code, out, _ = run("tells-scan.py", "site-vue", "--json")
hits = json.loads(out)["hits"]
check("tells: comments and Vue {{ }} ignored; locale JSON copy scanned",
      {h["rule"] for h in hits} == {"CT-5", "CT-6"} and all(h["file"].endswith("en.json") for h in hits), hits)
code, out, _ = run("tells-scan.py", "site-generic", "--only", "copy", "--json")
check("tells: --only copy filters", all(h["area"] == "copy" for h in json.loads(out)["hits"]))

# ---- wiring-inventory
with tempfile.TemporaryDirectory() as tmp:
    before = os.path.join(tmp, "before.json")
    code, _, _ = run("wiring-inventory.py", "redesign/before", "--out", before)
    check("wiring: inventory written", code == 0 and os.path.exists(before))
    code, out, _ = run("wiring-inventory.py", "redesign/after-good", "--compare", before)
    check("wiring: restyle that moved the form into a new file passes", code == 0 and "PASS" in out, out)
    code, out, _ = run("wiring-inventory.py", "redesign/after-bad", "--compare", before, "--json")
    res = json.loads(out)
    missing = " ".join(res["fail"])
    check("wiring: dropped link, renamed field, lost handler, testid and id all FAIL",
          code == 1 and all(s in missing for s in ("https://example.com/terms", "email (email)",
                                                     "setOpen(true)", "cta-signup", "faq-panel")), res["fail"])
    check("wiring: changed headings are WARN only", any("heading" in w for w in res["warn"])
          and not any("heading" in f for f in res["fail"]))

print(f"\n{'all checks passed' if not failures else f'{failures} check(s) failed'}")
sys.exit(1 if failures else 0)
