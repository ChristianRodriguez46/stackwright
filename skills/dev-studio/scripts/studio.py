#!/usr/bin/env python3
"""Deterministic delivery helpers for dev-studio.

  studio.py check   <repo> [--kind new|existing] [--json] [--no-ai-mentions] [--house-style]
  studio.py zip     <repo> --out <file.zip> [--no-git] [--keep NAME ...]
  studio.py changed <repo> --base <ref> --out <file.zip> [--include-uncommitted]

check    Scans a project before delivery: secrets, scratch folders, .gitignore, docs.
         --no-ai-mentions adds AI trailer and mention checks (files and commits);
         --house-style adds emoji and numbered Markdown name checks. Prints one line per finding and a GATE line.
         Exit code 1 when any FAIL is found, 0 otherwise.
zip      Builds the delivery zip of a whole project: keeps .git, leaves out dependency
         folders, build output, secrets and .studio/.
changed  Builds a zip of only the files added or changed since <ref>, keeping their paths,
         and lists deleted files (a zip cannot delete).

Needs Python 3.8+ only. `changed`, and the commit checks in `check`, also need git.
Run on Windows with `py scripts\\studio.py ...`.
"""
import argparse
import fnmatch
import json
import os
import re
import subprocess
import sys
import zipfile

SKIP_DIRS = {
    ".git", "node_modules", ".studio", "dist", "build", ".next", ".nuxt", ".svelte-kit",
    "out", "coverage", "__pycache__", ".venv", "venv", ".pytest_cache", ".mypy_cache",
    ".ruff_cache", ".turbo", ".cache",
}
CONDITIONAL_SKIP = {"target": ("Cargo.toml", "pom.xml"), "vendor": ("composer.json",)}
SECRET_FILE_GLOBS = [".env", ".env.*", "*.pem", "*.key", "id_rsa", "id_rsa.*", "id_ed25519", "id_ed25519.*"]
SECRET_FILE_ALLOW = {".env.example", ".env.sample", ".env.template"}
JUNK_GLOBS = [".DS_Store", "Thumbs.db", "*.log", "*.pyc"]
TEXT_EXT = {
    ".md", ".txt", ".html", ".htm", ".css", ".scss", ".js", ".mjs", ".cjs", ".ts", ".tsx",
    ".jsx", ".vue", ".svelte", ".astro", ".php", ".py", ".rb", ".go", ".rs", ".java", ".kt",
    ".cs", ".json", ".yml", ".yaml", ".toml", ".sh", ".sql", ".c", ".cpp", ".h", ".hpp",
    ".gd", ".ex", ".exs", ".swift", ".dart", ".xml", ".ini", ".cfg", "",
}
DOC_EXT = {".md", ".txt"}

AI_TRAILER = re.compile(
    r"(co-authored-by:.*(claude|anthropic|copilot|chatgpt|openai|cursor|gemini)"
    r"|claude-session:"
    r"|generated (with|by) \[?(claude|chatgpt|copilot|cursor|gemini)"
    r"|noreply@anthropic\.com)",
    re.I,
)
AI_MENTION = re.compile(
    r"(\b(claude|chatgpt|anthropic|openai|copilot)\b|\bAI[- ]generated\b|\bas an AI\b"
    r"|\bwritten (by|with) (an? )?(AI|LLM)\b)",
    re.I,
)
EMOJI = re.compile(
    "[\U0001F000-\U0001FAFF☀-⛿✅✨❌❎❓-❕❗"
    "➕-➗➰➿⭐⭕️]"
)
NUMBERED_NAME = re.compile(r"^(\d+[-_ .]|adr-\d+)", re.I)
NUMBERED_HEADING = re.compile(r"^#{1,6}\s+\d+[.)]\s")
STATUS_LINE = re.compile(r"\b(checked on|last checked|status:|work in progress|\bWIP\b|next step:)", re.I)
VERSION_SUFFIX = re.compile(r"[_-](v\d+|final|old|new|copy|backup)\.[A-Za-z0-9]+$", re.I)
SECRET_PATTERNS = [
    ("AWS access key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("private key block", re.compile(r"-----BEGIN (RSA |EC |OPENSSH |DSA |)PRIVATE KEY-----")),
    ("GitHub token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{36,}\b")),
    ("API secret key", re.compile(r"\bsk-[A-Za-z0-9_-]{32,}\b")),
    ("Slack token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b")),
]
ENV_USE = re.compile(r"(process\.env\.|import\.meta\.env\.|os\.environ|getenv\(|\$_ENV\[|env::var\()")
README_SECTIONS = ["architecture", "possible improvements", "requirements", "license"]
MAX_PER_CHECK = 15


def matches_any(name, globs):
    return any(fnmatch.fnmatch(name, g) for g in globs)


def is_secret_file(name):
    return name not in SECRET_FILE_ALLOW and matches_any(name, SECRET_FILE_GLOBS)


def git(repo, *args):
    """Run git in repo. Returns stdout, or None when git is missing or the command fails."""
    try:
        done = subprocess.run(["git", "-C", repo] + list(args), capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.SubprocessError):
        return None
    return done.stdout if done.returncode == 0 else None


def is_git_repo(repo):
    return os.path.isdir(os.path.join(repo, ".git")) and git(repo, "rev-parse", "--git-dir") is not None


def skip_dirs_for(repo, keep=()):
    skip = set(SKIP_DIRS)
    for name, markers in CONDITIONAL_SKIP.items():
        if any(os.path.exists(os.path.join(repo, m)) for m in markers):
            skip.add(name)
    return skip - set(keep)


def walk_files(repo, skip):
    """Yield paths relative to repo (forward slashes), skipping the skip dirs and symlinked dirs."""
    for root, dirs, files in os.walk(repo):
        dirs[:] = sorted(d for d in dirs if d not in skip and not os.path.islink(os.path.join(root, d)))
        for name in sorted(files):
            full = os.path.join(root, name)
            if os.path.islink(full):
                continue
            yield os.path.relpath(full, repo).replace(os.sep, "/")


def read_text(path):
    try:
        with open(path, "rb") as handle:
            raw = handle.read(2_000_000)
    except OSError:
        return None
    if b"\x00" in raw[:4096]:
        return None
    return raw.decode("utf-8", errors="replace")


class Report:
    def __init__(self):
        self.items = []
        self.counts = {}

    def add(self, level, check, where, message):
        key = (level, check)
        self.counts[key] = self.counts.get(key, 0) + 1
        if self.counts[key] <= MAX_PER_CHECK:
            self.items.append({"level": level, "check": check, "where": where, "message": message})

    def totals(self):
        fails = sum(n for (level, _), n in self.counts.items() if level == "FAIL")
        warns = sum(n for (level, _), n in self.counts.items() if level == "WARN")
        return fails, warns


def check_repo(repo, kind, house=False, no_ai=False):
    report = Report()
    skip = skip_dirs_for(repo)
    files = list(walk_files(repo, skip))
    in_git = is_git_repo(repo)
    tracked = set((git(repo, "ls-files") or "").splitlines()) if in_git else set()
    gitignore = read_text(os.path.join(repo, ".gitignore")) or ""
    ignore_lines = {line.strip().rstrip("/") for line in gitignore.splitlines() if line.strip() and not line.startswith("#")}
    uses_env = False

    for rel in files:
        name = os.path.basename(rel)
        ext = os.path.splitext(name)[1].lower()

        if is_secret_file(name):
            if in_git and rel in tracked:
                report.add("FAIL", "SECRET-FILE", rel, "secret file is tracked by git; remove it from the index and rotate what it holds")
            elif in_git and git(repo, "check-ignore", "-q", rel) is None:
                report.add("FAIL", "SECRET-FILE", rel, "secret file is not ignored; add it to .gitignore before the next commit")
            elif not in_git and not ({name, ".env", ".env*", ".env.*"} & ignore_lines):
                report.add("FAIL", "SECRET-FILE", rel, "secret file present and not covered by .gitignore")
        if house and ext == ".md" and NUMBERED_NAME.match(name):
            report.add("FAIL", "MD-NUMBERED-NAME", rel, "Markdown file name starts with a number or ADR-n; name it by subject")
        if VERSION_SUFFIX.search(name):
            report.add("WARN", "VERSION-SUFFIX", rel, "file name carries a version or copy suffix; version control keeps history")
        if ext not in TEXT_EXT or matches_any(name, JUNK_GLOBS):
            continue
        text = read_text(os.path.join(repo, rel))
        if text is None:
            continue
        is_doc = ext in DOC_EXT
        shipped_doc = is_doc and (rel.lower().startswith("docs/") or "/" not in rel)
        in_fence = False
        for number, line in enumerate(text.splitlines(), 1):
            where = "%s:%d" % (rel, number)
            if no_ai and AI_TRAILER.search(line):
                report.add("FAIL", "AI-TRAILER", where, "co-author, session or 'generated with' line")
            elif no_ai and AI_MENTION.search(line):
                report.add("WARN", "AI-MENTION", where, "names an AI tool; remove unless the project itself uses it")
            if house and EMOJI.search(line):
                report.add("FAIL" if is_doc else "WARN", "EMOJI", where, "emoji found; use words or an inline SVG icon")
            for label, pattern in SECRET_PATTERNS:
                if pattern.search(line):
                    report.add("FAIL", "SECRET-PATTERN", where, "looks like a %s" % label)
            if not uses_env and ENV_USE.search(line):
                uses_env = True
            if ext == ".md":
                if line.lstrip().startswith("```"):
                    in_fence = not in_fence
                elif not in_fence:
                    if house and NUMBERED_HEADING.match(line):
                        report.add("WARN", "MD-NUMBERED-HEADING", where, "numbered heading; title it by subject")
                    if house and shipped_doc and STATUS_LINE.search(line) and name.lower() not in ("changelog.md", "iteration_log.md"):
                        report.add("WARN", "STATUS-IN-DOCS", where, "status wording in a shipped doc; status belongs in PROGRESS.md")

    if in_git:
        for rel in sorted(tracked):
            if rel.startswith(".studio/"):
                report.add("FAIL", "STUDIO-TRACKED", rel, ".studio/ is scratch and must not be committed")
                break
        log = git(repo, "log", "--format=%H%x1f%an%x1f%ae%x1f%B%x1e") if no_ai else ""
        for entry in (log or "").split("\x1e"):
            parts = entry.strip("\n").split("\x1f")
            if len(parts) < 4:
                continue
            sha, author, email, body = parts[0][:8], parts[1], parts[2], parts[3]
            if AI_TRAILER.search(body) or AI_TRAILER.search(email) or re.search(r"\b(claude|chatgpt|copilot)\b", author, re.I):
                report.add("FAIL", "AI-COMMIT", "commit %s" % sha, "commit author or message names an AI tool or carries a co-author or session trailer")

    if uses_env and not os.path.exists(os.path.join(repo, ".env.example")):
        report.add("WARN", "ENV-EXAMPLE", ".env.example", "code reads environment variables but there is no .env.example")
    if os.path.isdir(os.path.join(repo, ".studio")) and ".studio" not in ignore_lines:
        report.add("WARN", "GITIGNORE", ".gitignore", ".studio/ is not ignored")
    if os.path.exists(os.path.join(repo, "package.json")) and "node_modules" not in ignore_lines:
        report.add("WARN", "GITIGNORE", ".gitignore", "node_modules/ is not ignored")
    if uses_env and not ({".env", ".env*", ".env.*"} & ignore_lines):
        report.add("WARN", "GITIGNORE", ".gitignore", ".env is not ignored")

    if kind == "new":
        lower = {f.lower() for f in files}
        for needed in ("README.md", "CHANGELOG.md", "ITERATION_LOG.md", "SETUP.md", "docs/decisions.md"):
            if needed.lower() not in lower:
                report.add("WARN", "DOCS-MISSING", needed, "expected in a delivered project")
        readme = read_text(os.path.join(repo, "README.md"))
        if readme is not None:
            headings = " | ".join(line.lstrip("#").strip().lower() for line in readme.splitlines() if line.startswith("#"))
            for section in README_SECTIONS:
                if section not in headings and section.replace("license", "licence") not in headings:
                    report.add("WARN", "README-SECTION", "README.md", "no '%s' section" % section.title())
    return report


def cmd_check(args):
    repo = os.path.abspath(args.repo)
    if not os.path.isdir(repo):
        print("error: not a folder: %s" % args.repo, file=sys.stderr)
        return 2
    report = check_repo(repo, args.kind, args.house_style, args.no_ai_mentions)
    fails, warns = report.totals()
    if args.json:
        print(json.dumps({"fails": fails, "warnings": warns, "findings": report.items}, indent=2))
    else:
        for item in report.items:
            print("[%s] %s  %s  %s" % (item["level"], item["check"], item["where"], item["message"]))
        for (level, check), count in sorted(report.counts.items()):
            if count > MAX_PER_CHECK:
                print("[%s] %s  ... and %d more" % (level, check, count - MAX_PER_CHECK))
        print("GATE: PASS (%d warnings)" % warns if fails == 0 else "GATE: FIX %d (%d warnings)" % (fails, warns))
    return 1 if fails else 0


def deliverable(rel):
    name = os.path.basename(rel)
    return not is_secret_file(name) and not matches_any(name, JUNK_GLOBS)


def cmd_zip(args):
    repo = os.path.abspath(args.repo)
    if not os.path.isdir(repo):
        print("error: not a folder: %s" % args.repo, file=sys.stderr)
        return 2
    out = os.path.abspath(args.out)
    skip = skip_dirs_for(repo, args.keep or ())
    root = os.path.basename(repo.rstrip(os.sep)) or "project"
    in_git = is_git_repo(repo)
    if in_git:
        listed = (git(repo, "ls-files", "-z", "--cached", "--others", "--exclude-standard") or "").split("\x00")
        files = [f for f in listed if f and os.path.isfile(os.path.join(repo, f)) and not (set(f.split("/")[:-1]) & skip)]
    else:
        files = list(walk_files(repo, skip))
    files = sorted(f for f in files if deliverable(f) and os.path.abspath(os.path.join(repo, f)) != out)
    left_out = sorted(d for d in os.listdir(repo) if d in skip and d != ".git" and os.path.isdir(os.path.join(repo, d)))
    git_count = 0
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as archive:
        for rel in files:
            archive.write(os.path.join(repo, rel), "%s/%s" % (root, rel))
        if in_git and not args.no_git:
            for rel in walk_files(os.path.join(repo, ".git"), set()):
                archive.write(os.path.join(repo, ".git", rel), "%s/.git/%s" % (root, rel))
                git_count += 1
    print("zip: %s" % out)
    print("files: %d project + %d under .git" % (len(files), git_count))
    print("left out: %s; secret files; logs" % (", ".join(left_out) if left_out else "no folders"))
    if in_git and args.no_git:
        print("note: .git left out on request; the owner's commits are not in this zip")
    if not in_git:
        print("note: not a git repository, so the zip carries no commits")
    elif (git(repo, "status", "--porcelain") or "").strip():
        print("warning: uncommitted changes; the zip has the files but the commits do not")
    return 0


def cmd_changed(args):
    repo = os.path.abspath(args.repo)
    if not is_git_repo(repo):
        print("error: `changed` needs a git repository", file=sys.stderr)
        return 2
    if git(repo, "rev-parse", "--verify", "--quiet", args.base + "^{commit}") is None:
        print("error: unknown base ref: %s" % args.base, file=sys.stderr)
        return 2
    span = args.base + "...HEAD"
    changed = set((git(repo, "diff", "--name-only", "--diff-filter=ACMR", span) or "").splitlines())
    deleted = set((git(repo, "diff", "--name-only", "--diff-filter=D", span) or "").splitlines())
    if args.include_uncommitted:
        changed |= set((git(repo, "diff", "--name-only", "--diff-filter=ACMR", "HEAD") or "").splitlines())
        changed |= set((git(repo, "ls-files", "--others", "--exclude-standard") or "").splitlines())
        deleted |= set((git(repo, "diff", "--name-only", "--diff-filter=D", "HEAD") or "").splitlines())
    out = os.path.abspath(args.out)
    skip = skip_dirs_for(repo)
    files = sorted(
        f for f in changed
        if f and deliverable(f) and not (set(f.split("/")[:-1]) & skip)
        and os.path.isfile(os.path.join(repo, f)) and os.path.abspath(os.path.join(repo, f)) != out
    )
    if not files:
        print("nothing changed since %s; no zip written" % args.base)
        return 0
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as archive:
        for rel in files:
            archive.write(os.path.join(repo, rel), rel)
    print("zip: %s (%d new or changed files since %s)" % (out, len(files), args.base))
    for rel in files:
        print("  %s" % rel)
    if deleted:
        print("deleted (remove by hand; a zip cannot delete):")
        for rel in sorted(deleted):
            print("  %s" % rel)
    if not args.include_uncommitted and (git(repo, "status", "--porcelain") or "").strip():
        print("warning: uncommitted changes are not in the zip; commit them or pass --include-uncommitted")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command")
    p_check = sub.add_parser("check", help="scan a project before delivery")
    p_check.add_argument("repo")
    p_check.add_argument("--kind", choices=["new", "existing"], default="existing",
                         help="'new' also checks for the docs a delivered project carries")
    p_check.add_argument("--json", action="store_true")
    p_check.add_argument("--no-ai-mentions", action="store_true",
                         help="fail on AI co-author or session trailers and flag AI-tool mentions, in files and commits "
                              "(use when the owner chose no AI mentions)")
    p_check.add_argument("--house-style", action="store_true",
                         help="also enforce the optional house style: no emojis, no numbered Markdown names or "
                              "headings, no status lines in docs")
    p_check.set_defaults(func=cmd_check)
    p_zip = sub.add_parser("zip", help="delivery zip of a whole project")
    p_zip.add_argument("repo")
    p_zip.add_argument("--out", required=True)
    p_zip.add_argument("--no-git", action="store_true", help="leave .git out")
    p_zip.add_argument("--keep", action="append", metavar="NAME",
                       help="keep a folder that is skipped by default (for example a source folder named build)")
    p_zip.set_defaults(func=cmd_zip)
    p_changed = sub.add_parser("changed", help="zip of files added or changed since a ref")
    p_changed.add_argument("repo")
    p_changed.add_argument("--base", required=True)
    p_changed.add_argument("--out", required=True)
    p_changed.add_argument("--include-uncommitted", action="store_true")
    p_changed.set_defaults(func=cmd_changed)
    args = parser.parse_args(argv)
    if not args.command:
        parser.print_help()
        return 2
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
