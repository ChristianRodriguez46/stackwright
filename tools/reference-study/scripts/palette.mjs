#!/usr/bin/env node
// palette.mjs - dominant colors and accent hues per reference, with no Pillow (only Node + ffmpeg).
// Same output shape as sample_palette.py, so either one fills the board's "Palette (sampled)" line.
//
//   node palette.mjs <folder of key frames>      (PNG/JPG named <reference>-<n>.png, e.g. orchard-1.png)
//
// ffmpeg shrinks each frame to 160x100 RGB and this script groups the pixels. Values are approximate.
import { spawnSync } from "node:child_process";
import { readdirSync } from "node:fs";
import { join, resolve } from "node:path";

const dir = process.argv[2];
if (!dir) { console.error("usage: node palette.mjs <folder of key frames>"); process.exit(2); }
if (spawnSync("ffmpeg", ["-version"]).error) { console.error("ffmpeg not found on PATH."); process.exit(3); }
const W = 160, H = 100;
const hex = ([r, g, b]) => "#" + [r, g, b].map((v) => Math.round(v).toString(16).padStart(2, "0")).join("");
const groups = new Map();
for (const f of readdirSync(resolve(dir)).filter((n) => /\.(png|jpe?g)$/i.test(n)).sort()) {
  const key = f.replace(/\.[^.]+$/, "").replace(/-\d+$/, "");
  (groups.get(key) || groups.set(key, []).get(key)).push(join(resolve(dir), f));
}
if (!groups.size) { console.error("No PNG/JPG frames in " + dir); process.exit(2); }

function rgbOf(path) {
  const r = spawnSync("ffmpeg", ["-v", "error", "-i", path, "-vf", `scale=${W}:${H}`, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], { maxBuffer: 1 << 26 });
  if (r.status !== 0) throw new Error("ffmpeg could not read " + path);
  return r.stdout;
}
function hsv(r, g, b) {
  r /= 255; g /= 255; b /= 255; const mx = Math.max(r, g, b), mn = Math.min(r, g, b), d = mx - mn;
  let h = 0; if (d) h = mx === r ? ((g - b) / d) % 6 : mx === g ? (b - r) / d + 2 : (r - g) / d + 4;
  return [((h * 60) + 360) % 360, mx ? d / mx : 0, mx];
}
for (const [name, paths] of groups) {
  const buckets = new Map(), hues = Array.from({ length: 12 }, () => []); let total = 0;
  for (const p of paths) {
    const px = rgbOf(p);
    for (let i = 0; i + 2 < px.length; i += 3) {
      const r = px[i], g = px[i + 1], b = px[i + 2]; total++;
      const k = ((r >> 4) << 8) | ((g >> 4) << 4) | (b >> 4);
      const e = buckets.get(k) || { n: 0, r: 0, g: 0, b: 0 }; e.n++; e.r += r; e.g += g; e.b += b; buckets.set(k, e);
      const [h, s, v] = hsv(r, g, b); if (s > 0.45 && v > 0.35) hues[Math.floor(h / 30) % 12].push([r, g, b]);
    }
  }
  // merge near buckets, biggest first, so one gradient does not fill the list with look-alikes
  const dom = [];
  for (const e of [...buckets.values()].sort((a, b) => b.n - a.n)) {
    const c = [e.r / e.n, e.g / e.n, e.b / e.n];
    const near = dom.find((d) => Math.hypot(d.c[0] - c[0], d.c[1] - c[1], d.c[2] - c[2]) < 36);
    if (near) near.n += e.n; else dom.push({ c, n: e.n });
  }
  const top = dom.sort((a, b) => b.n - a.n).slice(0, 6);
  const acc = hues.filter((b) => b.length / total >= 0.0015).sort((a, b) => b.length - a.length).slice(0, 4).map((b) => {
    const med = [0, 1, 2].map((ch) => b.map((p) => p[ch]).sort((x, y) => x - y)[b.length >> 1]);
    return `${hex(med)} (${(100 * b.length / total).toFixed(1)}%)`;
  });
  console.log(name);
  console.log("  dominant:", top.map((t) => `${hex(t.c)} ${Math.round(100 * t.n / total)}%`).join(", "));
  console.log("  accents: ", acc.join(", ") || "none");
}
