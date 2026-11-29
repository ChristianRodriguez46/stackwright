#!/usr/bin/env node
// self-test.mjs - proves the checks in qa-pass.mjs and compare.mjs can fail (and can pass).
// Needs: Node 18+, Playwright with a browser (same as qa-pass.mjs). No other dependencies.
//   node self-test.mjs        (macOS, Linux, Windows; serves scripts/fixtures on 127.0.0.1 with Node's http module)
// Asserts: the good fixture has zero FAIL lines; the bad fixture FAILs every check it was built to break.
import { createServer } from "node:http";
import { readFileSync, existsSync, mkdtempSync, rmSync } from "node:fs";
import { join, dirname, extname } from "node:path";
import { fileURLToPath } from "node:url";
import { tmpdir } from "node:os";
import { spawn } from "node:child_process";

const here = dirname(fileURLToPath(import.meta.url));
const root = join(here, "fixtures");
const server = createServer((req, res) => {
  const p = join(root, decodeURIComponent(new URL(req.url, "http://x").pathname));
  const f = existsSync(p) && extname(p) ? p : join(p, "index.html");
  if (!f.startsWith(root) || !existsSync(f)) { res.writeHead(404).end("not found"); return; }
  res.writeHead(200, { "content-type": "text/html" }).end(readFileSync(f));
});
await new Promise((r) => server.listen(0, "127.0.0.1", r));
const base = `http://127.0.0.1:${server.address().port}`;
const tmp = mkdtempSync(join(tmpdir(), "qa-self-"));
let failures = 0;
const ok = (cond, msg) => { console.log((cond ? "ok   " : "FAIL ") + msg); if (!cond) failures++; };
// async spawn: the fixture server lives in this process, so it must not be blocked while the child runs
const run = (script, a) => new Promise((done) => { const c = spawn(process.execPath, [join(here, script), ...a]); let out = ""; c.stdout.on("data", (d) => (out += d)); c.stderr.on("data", (d) => (out += d)); c.on("close", (status) => done({ status, out })); });
const report = (dir) => JSON.parse(readFileSync(join(tmp, dir, "report.json"), "utf8"));
const failed = (r, check) => r.lines.some((l) => l.check === check && l.status === "FAIL");
const status = (r, check) => r.lines.filter((l) => l.check === check).map((l) => l.status);

const g = await run("qa-pass.mjs", [base + "/good/", "--out", join(tmp, "good")]);
ok(g.status === 0, "good page: exit 0");
const gr = report("good");
ok(gr.counts.fail === 0, "good page: no FAIL lines");
ok(status(gr, "axe").every((s) => s === "SKIP" || s === "PASS"), "axe line is SKIP (not available) or PASS, never silently absent");

const b = await run("qa-pass.mjs", [base + "/bad/", "--out", join(tmp, "bad")]);
ok(b.status === 1, "bad page: exit 1");
const br = report("bad");
for (const c of ["console", "pageerror", "request-failed", "http-status", "off-origin", "tap-size", "img-alt", "input-label", "doc-basics", "focus-visible"]) ok(failed(br, c), `bad page: ${c} FAILs`);
ok(br.lines.some((l) => l.check === "overflow-x" && l.vp === "narrow" && l.status === "FAIL"), "bad page: overflow-x FAILs at 320");
ok(!br.lines.some((l) => l.check === "overflow-x" && l.vp === "desktop" && l.status === "FAIL"), "bad page: no overflow at 1280 (check is not just always failing)");

const m = await run("qa-pass.mjs", [base + "/bad/", "--mode", "motion", "--out", join(tmp, "badm")]);
const mr = report("badm");
ok(failed(mr, "cls"), "bad page, motion: layout shift FAILs");
ok(failed(mr, "idle-loops"), "bad page, motion: offscreen loop FAILs");
ok(failed(mr, "no-js"), "bad page, motion: no-JS content loss FAILs");
const gm = await run("qa-pass.mjs", [base + "/good/", "--mode", "motion", "--out", join(tmp, "goodm")]);
ok(gm.status === 0, "good page, motion: exit 0");

// compare.mjs: same image = 0 change, different pages = change above threshold
const c1 = await run("compare.mjs", [join(tmp, "good", "shots", "desktop.png"), join(tmp, "good", "shots", "desktop.png"), "--out", join(tmp, "cmp-same")]);
ok(c1.status === 0, "compare: identical images exit 0");
const c2 = await run("compare.mjs", [join(tmp, "good", "shots", "desktop.png"), join(tmp, "bad", "shots", "desktop.png"), "--out", join(tmp, "cmp-diff"), "--threshold", "1"]);
ok(c2.status === 1, "compare: different pages exit 1 above the threshold");

server.close();
if (failures === 0) rmSync(tmp, { recursive: true, force: true }); else console.log("kept for inspection: " + tmp);
console.log(failures === 0 ? "\nSELF-TEST PASS" : `\nSELF-TEST FAIL (${failures})`);
process.exit(failures ? 1 : 0);
