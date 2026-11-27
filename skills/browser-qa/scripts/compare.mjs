#!/usr/bin/env node
// compare.mjs - pixel diff of two screenshots, or of two folders of screenshots (matched by file name).
//
// Needs: Node 18+ and Playwright with a browser (the same as qa-pass.mjs). It decodes the PNGs in a headless
// page, so there is no other dependency. Works the same on macOS, Windows and Linux.
//   node compare.mjs <before.png|dir> <after.png|dir> [--out dir] [--threshold 0.5] [--tolerance 24]
//     --threshold  percent of changed pixels above which the exit code is 1 (default 0.5)
//     --tolerance  per-channel difference (0-255) a pixel may have and still count as unchanged (default 24)
// Images of different sizes are placed at the top-left of a white canvas, never stretched, so a size
// change shows up as difference. Writes <name>-diff.png (changed pixels in red over a faded copy) and compare.md.
import { readFileSync, writeFileSync, mkdirSync, readdirSync, statSync, existsSync } from "node:fs";
import { resolve, join, basename } from "node:path";
import { createRequire } from "node:module";
import { pathToFileURL } from "node:url";
import { execSync } from "node:child_process";

const argv = process.argv.slice(2);
const pos = argv.filter((a, i) => !a.startsWith("--") && !(i > 0 && argv[i - 1].startsWith("--")));
const opt = (k, d) => { const i = argv.indexOf("--" + k); return i >= 0 ? argv[i + 1] : d; };
const [A, B] = pos;
if (!A || !B || !existsSync(A) || !existsSync(B)) { console.error("usage: node compare.mjs <before.png|dir> <after.png|dir> [--out dir] [--threshold 0.5] [--tolerance 24]"); process.exit(2); }
const OUT = resolve(opt("out", join(".studio", "qa", "compare"))); mkdirSync(OUT, { recursive: true });
const THRESH = +opt("threshold", 0.5), TOL = +opt("tolerance", 24);

async function loadPlaywright() {
  try { return await import("playwright"); } catch {}
  try { return await import("playwright-core"); } catch {}
  try { const root = execSync("npm root -g", { encoding: "utf8" }).trim(); const p = join(root, "playwright", "index.mjs"); if (existsSync(p)) return await import(pathToFileURL(p).href); } catch {}
  console.error("Playwright not found: npm i -D playwright"); process.exit(2);
}
const pw = await loadPlaywright();
let browser;
for (const t of [{}, { channel: "chrome" }, { executablePath: process.env.CHROME_PATH || "/usr/bin/google-chrome" }]) { try { browser = await pw.chromium.launch(t); break; } catch {} }
if (!browser) { console.error("No browser could start (set CHROME_PATH or run: npx playwright install chromium)"); process.exit(2); }

const pairs = [];
if (statSync(A).isDirectory() && statSync(B).isDirectory()) {
  const names = readdirSync(A).filter((f) => f.endsWith(".png"));
  for (const n of names) pairs.push([n, join(A, n), existsSync(join(B, n)) ? join(B, n) : null]);
  for (const n of readdirSync(B)) if (n.endsWith(".png") && !names.includes(n)) pairs.push([n, null, join(B, n)]);
} else pairs.push([basename(B), A, B]);

const page = await browser.newPage();
const rows = []; let over = 0;
for (const [name, a, b] of pairs) {
  if (!a || !b) { rows.push(`| ${name} | ${a ? "removed" : "added"} | - |`); continue; }
  const res = await page.evaluate(async ({ a, b, tol }) => {
    const img = (src) => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = no; i.src = src; });
    const [ia, ib] = await Promise.all([img(a), img(b)]);
    const w = Math.max(ia.width, ib.width), h = Math.max(ia.height, ib.height);
    const get = (i) => { const c = document.createElement("canvas"); c.width = w; c.height = h; const x = c.getContext("2d"); x.fillStyle = "#fff"; x.fillRect(0, 0, w, h); x.drawImage(i, 0, 0); return x.getImageData(0, 0, w, h); };
    const da = get(ia), db = get(ib); const out = new ImageData(w, h); let n = 0;
    for (let p = 0; p < da.data.length; p += 4) {
      const d = Math.max(Math.abs(da.data[p] - db.data[p]), Math.abs(da.data[p + 1] - db.data[p + 1]), Math.abs(da.data[p + 2] - db.data[p + 2]));
      if (d > tol) { n++; out.data[p] = 255; out.data[p + 1] = 0; out.data[p + 2] = 80; out.data[p + 3] = 255; }
      else { out.data[p] = out.data[p + 1] = out.data[p + 2] = 255 - (255 - db.data[p]) * 0.25; out.data[p + 3] = 255; }
    }
    const c = document.createElement("canvas"); c.width = w; c.height = h; c.getContext("2d").putImageData(out, 0, 0);
    return { pct: (n / (w * h)) * 100, w, h, sizeA: [ia.width, ia.height], sizeB: [ib.width, ib.height], png: c.toDataURL("image/png") };
  }, { a: "data:image/png;base64," + readFileSync(a).toString("base64"), b: "data:image/png;base64," + readFileSync(b).toString("base64"), tol: TOL });
  writeFileSync(join(OUT, name.replace(/\.png$/, "") + "-diff.png"), Buffer.from(res.png.split(",")[1], "base64"));
  const changed = res.pct > THRESH; if (changed) over++;
  rows.push(`| ${name} | ${changed ? "CHANGED" : "SAME"} | ${res.pct.toFixed(2)}% of ${res.w}x${res.h} px (before ${res.sizeA.join("x")}, after ${res.sizeB.join("x")}) |`);
}
await browser.close();
const md = ["# Compare", "", `threshold ${THRESH}% changed pixels, per-channel tolerance ${TOL}`, "", "| File | Result | Detail |", "|---|---|---|", ...rows, "", `RESULT: ${over ? "CHANGED" : "SAME"} (${over} of ${pairs.length} over threshold). Changed is not wrong: check each diff image against what was meant to change.`, ""].join("\n");
writeFileSync(join(OUT, "compare.md"), md); console.log(md);
process.exit(over ? 1 : 0);
