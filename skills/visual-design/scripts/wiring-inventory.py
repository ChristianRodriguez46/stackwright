#!/usr/bin/env python3
"""Record a page's wiring before a redesign, and check nothing went missing after it.

Needs Python 3.8+ and nothing else. On Windows, run it with `py` instead of `python3`.

  python3 wiring-inventory.py app/ --out .studio/design/wiring-before.json      before any edit
  python3 wiring-inventory.py app/ --compare .studio/design/wiring-before.json  after the redesign
  python3 wiring-inventory.py app/page.tsx                                      print the inventory

Records, per file and in total: links (href, to, router push/navigate), forms (action, method,
submit handler), fields (name and type, register("x"), label targets), event handlers, test hooks
(data-testid / data-test / data-cy / data-qa), ids, script sources, aria references and headings.
Items are matched across all scanned files, so markup may move between files.
Missing links, forms, fields, handlers, test hooks, ids or scripts are FAIL; missing headings and
aria references are WARN. It reads source text with patterns: values built at run time (CMS data,
mapped arrays) show as their source expression, so confirm the result in the browser too.
Exit code: 0 nothing missing (or plain inventory), 1 a FAIL, 2 a usage error.
"""
import argparse
import datetime
import json
import os
import re
import sys

SKIP_DIRS = {"node_modules", ".git", "dist", "build", ".next", "out", "coverage", ".turbo", ".vercel",
             ".svelte-kit", ".astro", ".cache", ".studio"}
EXTS = {".html", ".htm", ".jsx", ".tsx", ".js", ".ts", ".vue", ".svelte", ".astro", ".mdx"}
CATEGORIES = ["links", "forms", "fields", "handlers", "testids", "ids", "scripts", "aria", "headings"]
WARN_ONLY = {"headings", "aria"}


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def attr_values(tag, names):
    """Values of the given attributes in one tag: "x", 'x', {expr} or {`x`}."""
    out = []
    for m in re.finditer(r"(?<![\w-])(" + names + r")\s*=\s*", tag):
        name, rest = m.group(1), tag[m.end():]
        if rest[:1] in "\"'":
            q = rest[0]
            end = rest.find(q, 1)
            val = rest[1:end] if end > 0 else rest[1:]
        elif rest[:1] == "{":
            depth, j = 0, 0
            for j, ch in enumerate(rest):
                depth += ch == "{"
                depth -= ch == "}"
                if depth == 0:
                    break
            val = rest[1:j]
        else:
            val = re.match(r"[^\s>]*", rest).group(0)
        out.append((name, norm(val)))
    return out


def tags(text, names):
    """Opening tags (possibly multi-line) for the given element names."""
    for m in re.finditer(r"<(" + names + r")\b", text):
        depth, i = 0, m.end()
        while i < len(text):
            ch = text[i]
            if ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
            elif ch == ">" and depth == 0 and text[i - 1] != "=":
                break
            i += 1
        yield m.group(1), text[m.start():i + 1]


def inventory_file(path):
    text = open(path, encoding="utf-8", errors="replace").read()
    keep = lambda m: re.sub(r"[^\n]", " ", m.group(0))
    text = re.sub(r"<!--.*?-->", keep, text, flags=re.S)
    text = re.sub(r"\{/\*.*?\*/\}", keep, text, flags=re.S)
    inv = {c: [] for c in CATEGORIES}

    for name, tag in tags(text, r"a|Link|NuxtLink|RouterLink|router-link|link"):
        for attr, val in attr_values(tag, r"href|:href|to|:to"):
            if name == "link" and "stylesheet" not in tag and "preload" not in tag:
                continue
            inv["links"].append(val)
    for m in re.finditer(r"(?:router\.(?:push|replace)|navigate|redirect)\(\s*([^)]*)\)", text):
        inv["links"].append("nav: " + norm(m.group(1)))

    for _, tag in tags(text, r"form|Form"):
        parts = [f"{a}={v}" for a, v in attr_values(tag, r"action|method|onSubmit|@submit(?:\.\w+)*|on:submit|v-on:submit")]
        inv["forms"].append(" ".join(sorted(parts)) or "form (no action or handler)")

    for el, tag in tags(text, r"input|select|textarea|button|Input|Select|Textarea|Button|Checkbox|RadioGroup|Switch"):
        vals = dict(attr_values(tag, r"name|type"))
        if "name" in vals:
            inv["fields"].append(f"{vals['name']}" + (f" ({vals['type']})" if "type" in vals else ""))
        elif el.lower() == "button" and vals.get("type") == "submit":
            inv["fields"].append("submit button")
    for m in re.finditer(r"""\bregister\(\s*['"]([\w.\[\]-]+)['"]""", text):
        inv["fields"].append(m.group(1) + " (register)")
    for _, tag in tags(text, r"label|Label"):
        for _, val in attr_values(tag, r"for|htmlFor"):
            inv["fields"].append("label for " + val)

    for _, tag in tags(text, r"[A-Za-z][\w.:-]*"):
        for attr, val in attr_values(tag, r"on[A-Z]\w*|on[a-z]+|@[\w.-]+|v-on:[\w.-]+|on:[\w|-]+"):
            if attr in ("on",):
                continue
            inv["handlers"].append(f"{attr}: {val}")
        for attr, val in attr_values(tag, r"data-testid|data-test|data-cy|data-qa"):
            inv["testids"].append(val)
        for attr, val in attr_values(tag, r"id|:id"):
            inv["ids"].append(val)
        for attr, val in attr_values(tag, r"aria-controls|aria-labelledby|aria-describedby"):
            inv["aria"].append(f"{attr}={val}")

    for _, tag in tags(text, r"script|Script"):
        for _, val in attr_values(tag, r"src"):
            inv["scripts"].append(val)
    for m in re.finditer(r"<(h[1-6])\b[^>]*>(.*?)</\1>", text, re.S):
        words = norm(re.sub(r"<[^>]+>|\{[^}]*\}", " ", m.group(2)))
        if words:
            inv["headings"].append(f"{m.group(1)}: {words}")
    return {c: v for c, v in inv.items() if v}


def walk(paths):
    for p in paths:
        if os.path.isfile(p):
            yield p
            continue
        for root, dirs, files in os.walk(p):
            dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS and not d.startswith("."))
            for f in sorted(files):
                if os.path.splitext(f)[1].lower() in EXTS:
                    yield os.path.join(root, f)


def totals(files):
    tot = {c: {} for c in CATEGORIES}
    for inv in files.values():
        for c, vals in inv.items():
            for v in vals:
                tot[c][v] = tot[c].get(v, 0) + 1
    return tot


def compare(before, after):
    rows, fails, warns, added = [], [], [], []
    for c in CATEGORIES:
        b, a = before["totals"].get(c, {}), after["totals"].get(c, {})
        if not b and not a:
            continue
        kept = sum(1 for v in b if v in a)
        rows.append(f"{kept}/{len(b)} {c}")
        for v, n in sorted(b.items()):
            where = next((f for f, inv in before["files"].items() if v in inv.get(c, [])), "?")
            if v not in a:
                (warns if c in WARN_ONLY else fails).append(f"{'WARN' if c in WARN_ONLY else 'FAIL'} missing {c[:-1] if c.endswith('s') else c}: {v}   (was in {where})")
            elif a[v] < n:
                warns.append(f"WARN fewer {c}: {v} ({n} before, {a[v]} after)")
        for v in sorted(set(a) - set(b)):
            added.append(f"new {c[:-1] if c.endswith('s') else c}: {v}")
    return rows, fails, warns, added


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--out", help="write the inventory JSON here")
    ap.add_argument("--compare", help="an inventory JSON from before the change")
    ap.add_argument("--json", action="store_true", help="print JSON instead of text")
    a = ap.parse_args(argv)
    missing = [p for p in a.paths if not os.path.exists(p)]
    if missing:
        print(f"error: not found: {', '.join(missing)}", file=sys.stderr)
        return 2
    files = {}
    for f in walk(a.paths):
        try:
            inv = inventory_file(f)
        except OSError:
            continue
        if inv:
            files[f] = inv
    data = {"created": datetime.datetime.now().isoformat(timespec="seconds"), "paths": a.paths,
            "files": files, "totals": totals(files)}
    if a.out:
        os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
        with open(a.out, "w", encoding="utf-8") as fh:
            json.dump(data, fh, indent=2)
    if a.compare:
        try:
            before = json.load(open(a.compare, encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            print(f"error: cannot read {a.compare}: {exc}", file=sys.stderr)
            return 2
        rows, fails, warns, added = compare(before, data)
        if a.json:
            print(json.dumps({"kept": rows, "fail": fails, "warn": warns, "added": added}, indent=2))
        else:
            print("Kept    " + " · ".join(rows))
            for line in fails + warns:
                print(line)
            if added:
                print(f"{len(added)} new items (check any that replace a missing one):")
                for line in added[:30]:
                    print("  " + line)
            print("RESULT  " + ("FAIL: restore each missing item or record why it was dropped" if fails
                                else "PASS: every recorded link, form, field, handler, test hook, id and script is still there"))
        return 1 if fails else 0
    if a.json:
        print(json.dumps(data, indent=2))
    else:
        for c in CATEGORIES:
            vals = data["totals"][c]
            if vals:
                print(f"{c} ({sum(vals.values())}): " + "; ".join(f"{v}" + (f" x{n}" if n > 1 else "") for v, n in sorted(vals.items())))
        if a.out:
            print(f"wrote {a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
