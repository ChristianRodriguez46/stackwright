#!/usr/bin/env python3
"""Self-test for studio.py. Builds throwaway projects in a temp folder and checks the
three commands against them. Run: python3 scripts/test/run_tests.py"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
STUDIO = os.path.join(os.path.dirname(HERE), "studio.py")
HAS_GIT = shutil.which("git") is not None
passed = 0
failed = 0


def ok(condition, label):
    global passed, failed
    if condition:
        passed += 1
        print("ok    %s" % label)
    else:
        failed += 1
        print("FAIL  %s" % label)


def run(*args):
    done = subprocess.run([sys.executable, "-I", STUDIO] + list(args), capture_output=True, text=True)
    return done.returncode, done.stdout + done.stderr


def write(root, rel, text):
    path = os.path.join(root, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


def git(root, *args):
    subprocess.run(
        ["git", "-C", root, "-c", "user.name=Test Owner", "-c", "user.email=owner@example.com",
         "-c", "commit.gpgsign=false"] + list(args),
        check=True, capture_output=True, text=True,
    )


def make_clean(root):
    write(root, "README.md", "# Clock\n\nShows the time.\n\n## Requirements\nNode 24\n\n## Architecture\nOne page.\n\n"
                             "## Possible improvements\n- Time zones\n\n## License\nMIT\n")
    write(root, "CHANGELOG.md", "# Changelog\n\n## 2026-11-11\n- Added the clock page.\n")
    write(root, "ITERATION_LOG.md", "# Iteration log\n")
    write(root, "SETUP.md", "# Setup\n\n## Prerequisites\nNode 24\n")
    write(root, "docs/decisions.md", "# Decisions\n\n## Stack\nPlain JavaScript.\n")
    write(root, "src/clock.js", "const port = process.env.PORT;\nexport function formatTime(date) { return date.toISOString(); }\n")
    write(root, ".env.example", "PORT=3000\n")
    write(root, ".gitignore", "node_modules/\n.env\n.studio/\n")
    write(root, "package.json", '{"name":"clock"}\n')


def make_bad(root):
    make_clean(root)
    write(root, "docs/00-primer.md", "# Primer\n\n## 1. Start here\nChecked on 2026-11-01.\n\nGreat work \U0001F680\n")
    write(root, "docs/adr-001-stack.md", "# Stack\n")
    write(root, "src/api_v2.js", "// Generated with Claude Code\nconst key = 'AKIA" + "ABCDEFGHIJKLMNOP';\n")
    write(root, "src/notes.md", "Written with help from ChatGPT.\n")
    write(root, ".env", "SECRET=real\n")
    write(root, ".gitignore", "dist/\n")
    write(root, ".studio/PLAN.md", "plan\n")
    write(root, "node_modules/pkg/index.js", "module.exports = 1;\n")
    write(root, "dist/bundle.js", "built\n")
    write(root, "server.log", "log line\n")


def main():
    work = tempfile.mkdtemp(prefix="studio-test-")
    try:
        clean = os.path.join(work, "clock")
        bad = os.path.join(work, "messy")
        os.makedirs(clean)
        os.makedirs(bad)
        make_clean(clean)
        make_bad(bad)

        code, out = run("check", clean, "--kind", "new")
        ok(code == 0 and "GATE: PASS" in out, "clean project passes the gate")
        ok("[FAIL]" not in out and "DOCS-MISSING" not in out and "README-SECTION" not in out, "clean project has no fails or missing docs")

        code, out = run("check", bad, "--kind", "new")
        ok("EMOJI" not in out and "AI-TRAILER" not in out and "MD-NUMBERED" not in out, "house-style checks are off by default")
        code, out = run("check", bad, "--kind", "new", "--house-style", "--no-ai-mentions")
        ok(code == 1 and "GATE: FIX" in out, "messy project fails the gate with exit code 1")
        ok("MD-NUMBERED-NAME  docs/00-primer.md" in out, "numbered Markdown name flagged")
        ok("MD-NUMBERED-NAME  docs/adr-001-stack.md" in out, "ADR-n Markdown name flagged")
        ok("MD-NUMBERED-HEADING  docs/00-primer.md:3" in out, "numbered heading flagged")
        ok("STATUS-IN-DOCS  docs/00-primer.md:4" in out, "status wording in a doc flagged")
        ok("[FAIL] EMOJI  docs/00-primer.md:6" in out, "emoji in a doc is a FAIL")
        ok("[FAIL] AI-TRAILER  src/api_v2.js:1" in out, "'generated with' line is a FAIL")
        ok("[WARN] AI-MENTION  src/notes.md:1" in out, "AI tool mention is a WARN")
        ok("SECRET-PATTERN  src/api_v2.js:2" in out, "key pattern flagged")
        ok("SECRET-FILE  .env" in out, "unignored .env flagged")
        ok("VERSION-SUFFIX  src/api_v2.js" in out, "version suffix flagged")
        ok("node_modules/pkg" not in out and "dist/bundle" not in out, "dependency and build folders are not scanned")
        ok(".studio/ is not ignored" in out and "node_modules/ is not ignored" in out, "gitignore gaps flagged")

        code, out = run("check", bad, "--json", "--house-style", "--no-ai-mentions")
        data = json.loads(out)
        ok(code == 1 and data["fails"] >= 5 and isinstance(data["findings"], list), "--json output parses and counts fails")

        target = os.path.join(work, "messy.zip")
        code, out = run("zip", bad, "--out", target)
        names = zipfile.ZipFile(target).namelist()
        ok(code == 0 and "messy/README.md" in names and "messy/src/api_v2.js" in names, "zip holds the project under one root folder")
        ok(not any("node_modules" in n or "/dist/" in n or "/.studio/" in n for n in names), "zip leaves out dependencies, build output and .studio")
        ok("messy/.env" not in names and "messy/.env.example" in names and "messy/server.log" not in names, "zip leaves out .env and logs, keeps .env.example")
        ok("not a git repository" in out, "zip says when there are no commits")

        code, out = run("zip", bad, "--out", os.path.join(work, "keep.zip"), "--keep", "dist")
        ok("messy/dist/bundle.js" in zipfile.ZipFile(os.path.join(work, "keep.zip")).namelist(), "--keep brings a skipped folder back")

        code, out = run("changed", bad, "--base", "HEAD", "--out", os.path.join(work, "x.zip"))
        ok(code == 2, "changed refuses a folder that is not a git repository")

        if HAS_GIT:
            git(clean, "init", "-q")
            git(clean, "add", "-A")
            git(clean, "commit", "-q", "-m", "Added the clock page")
            code, out = run("check", clean, "--kind", "new")
            ok(code == 0 and "AI-COMMIT" not in out, "plain commit passes")

            target = os.path.join(work, "clock.zip")
            code, out = run("zip", clean, "--out", target)
            names = zipfile.ZipFile(target).namelist()
            ok("clock/.git/HEAD" in names and "clock/src/clock.js" in names, "zip of a git project includes .git")

            write(clean, "src/alarm.js", "export function ringAlarm() { return true; }\n")
            write(clean, "src/clock.js", "export function formatTime(date) { return date.toISOString().slice(11, 19); }\n")
            os.remove(os.path.join(clean, "SETUP.md"))
            git(clean, "add", "-A")
            git(clean, "commit", "-q", "-m", "Added the alarm\n\nCo-Authored-By: Claude <noreply@anthropic.com>")
            target = os.path.join(work, "alarm.zip")
            code, out = run("changed", clean, "--base", "HEAD~1", "--out", target)
            names = sorted(zipfile.ZipFile(target).namelist())
            ok(code == 0 and names == ["src/alarm.js", "src/clock.js"], "changed zip holds only new and changed files with their paths")
            ok("deleted" in out and "SETUP.md" in out, "changed lists deleted files")

            code, out = run("check", clean)
            ok("AI-COMMIT" not in out, "co-author trailers are allowed by default")
            code, out = run("check", clean, "--house-style")
            ok("AI-COMMIT" not in out, "--house-style alone does not check AI mentions")
            code, out = run("check", clean, "--no-ai-mentions")
            ok(code == 1 and "AI-COMMIT" in out, "co-author trailer in a commit is a FAIL under --no-ai-mentions")

            write(clean, ".env", "SECRET=real\n")
            write(clean, "notes.txt", "draft\n")
            target = os.path.join(work, "wip.zip")
            code, out = run("changed", clean, "--base", "HEAD", "--out", target, "--include-uncommitted")
            names = zipfile.ZipFile(target).namelist()
            ok("notes.txt" in names and ".env" not in names, "--include-uncommitted adds untracked files but never secrets")

            code, out = run("changed", clean, "--base", "no-such-ref", "--out", target)
            ok(code == 2 and "unknown base ref" in out, "changed rejects an unknown ref")

            git(clean, "add", "-f", ".env")
            git(clean, "commit", "-q", "-m", "Added settings")
            code, out = run("check", clean)
            ok("SECRET-FILE  .env  secret file is tracked" in out, "tracked .env is a FAIL")
        else:
            print("skip  git not found: git-dependent tests not run")
    finally:
        shutil.rmtree(work, ignore_errors=True)

    print("\n%d passed, %d failed" % (passed, failed))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
