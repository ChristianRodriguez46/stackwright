#!/usr/bin/env python3
"""Tests for component-check.py. Run: python3 -I scripts/test/run_tests.py"""
import json
import os
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(os.path.dirname(HERE), "component-check.py")
FIX = os.path.join(HERE, "fixtures", "src")


def run(*args):
    p = subprocess.run([sys.executable, "-I", SCRIPT, *args], capture_output=True, text=True)
    return p.returncode, p.stdout, p.stderr


def findings(path):
    code, out, _ = run(path, "--json")
    return code, json.loads(out)["findings"]


class T(unittest.TestCase):
    def rules(self, rel):
        _, fs = findings(os.path.join(FIX, rel))
        return [f["rule"] for f in fs], fs

    def test_bad_tsx_hits_every_markup_rule(self):
        rules, _ = self.rules("components/Bad.tsx")
        for r in ("CC1", "CC2", "CC3", "CC4", "CC5", "CC6", "CC7", "CC8", "CC9", "CC10"):
            self.assertIn(r, rules, r)

    def test_bad_tsx_details(self):
        _, fs = self.rules("components/Bad.tsx")
        msgs = " ".join(f["message"] for f in fs)
        self.assertIn("icon-only button", msgs)
        self.assertIn("no Title", msgs)
        self.assertIn("img without alt", msgs)
        self.assertIn("space-x", msgs)
        # href="#top" must not count as a color
        cc1 = [f for f in fs if f["rule"] == "CC1"]
        self.assertEqual(len(cc1), 1)

    def test_good_tsx_is_clean(self):
        rules, fs = self.rules("components/Good.tsx")
        self.assertEqual(rules, [], fs)

    def test_bad_css(self):
        rules, fs = self.rules("styles/bad.css")
        self.assertEqual(rules.count("CC1"), 2)
        for r in ("CC3", "CC4", "CC8"):
            self.assertIn(r, rules)
        # 1px border, 0 margin in @media, and var() lines are not flagged as pixels
        self.assertEqual(rules.count("CC3"), 1)

    def test_token_definitions_not_flagged(self):
        rules, fs = self.rules("styles/tokens.css")
        self.assertEqual(rules, [], fs)

    def test_good_css_with_focus_visible(self):
        rules, fs = self.rules("styles/good.css")
        self.assertEqual(rules, [], fs)

    def test_exit_codes(self):
        self.assertEqual(run(os.path.join(FIX, "components", "Bad.tsx"))[0], 1)
        self.assertEqual(run(os.path.join(FIX, "components", "Bad.tsx"), "--no-fail")[0], 0)
        self.assertEqual(run(os.path.join(FIX, "components", "Good.tsx"))[0], 0)
        self.assertEqual(run("/nonexistent/path")[0], 2)
        self.assertEqual(run()[0], 2)

    def test_directory_scan_and_text_format(self):
        code, out, _ = run(FIX)
        self.assertEqual(code, 1)
        self.assertIn("component-check:", out.splitlines()[0])
        self.assertRegex(out, r"\[Major · high · confirmed\] .*Bad\.tsx:\d+ — ")

    def test_skips_node_modules(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            nm = os.path.join(d, "node_modules", "x")
            os.makedirs(nm)
            with open(os.path.join(nm, "a.tsx"), "w") as f:
                f.write('<div className="bg-red-500">x</div>')
            code, out, _ = run(d)
            self.assertEqual(code, 0)
            self.assertIn("0 Critical / 0 Major", out)


if __name__ == "__main__":
    unittest.main(verbosity=2)
