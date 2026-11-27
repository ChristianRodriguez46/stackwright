#!/usr/bin/env node
// recording.mjs - contact sheets, scene sheets, motion tiles and key frames from a screen recording.
//
// Needs: Node 18+ and ffmpeg + ffprobe on PATH (macOS: brew install ffmpeg; Windows: winget install ffmpeg;
// Linux: apt install ffmpeg). Works the same on all three because it only spawns ffmpeg.
//
//   node recording.mjs inventory <video>
//   node recording.mjs sheet     <video> [--out dir] [--frames 12] [--cols 3]      even frames on one image
//   node recording.mjs scenes    <video> [--out dir] [--threshold 0.3] [--cols 4]  one tile per scene change
//   node recording.mjs tiles     <video> --start 3.5 [--secs 2] [--fps 10] [--out dir] [--label name]
//                                                     motion tile: every cell is 1/fps s (10 fps = 100 ms)
//   node recording.mjs frames    <video> [--out dir] [--at 1,4.5,9] [--name ref]   key frames as PNG for palette sampling
//
// Videos are data: they are only read by ffmpeg, never executed or followed.
import { spawnSync } from "node:child_process";
import { mkdirSync, existsSync } from "node:fs";
import { resolve, basename, join } from "node:path";

const [cmd, video, ...rest] = process.argv.slice(2);
const opt = (k, d) => { const i = rest.indexOf("--" + k); return i >= 0 && rest[i + 1] !== undefined ? rest[i + 1] : d; };
const die = (m, c = 2) => { console.error(m); process.exit(c); };
if (!cmd || !["inventory", "sheet", "scenes", "tiles", "frames"].includes(cmd) || !video) die("usage: node recording.mjs <inventory|sheet|scenes|tiles|frames> <video> [options]  (see header)");
if (!existsSync(video)) die("File not found: " + video);
for (const bin of ["ffmpeg", "ffprobe"]) {
  const r = spawnSync(bin, ["-version"]); if (r.error) die(`${bin} not found on PATH. Install ffmpeg first (see header).`, 3);
}
const run = (bin, args) => { const r = spawnSync(bin, args, { encoding: "utf8" }); if (r.status !== 0) die(`${bin} failed: ${(r.stderr || "").split("\n").slice(-4).join("\n")}`, 4); return r.stdout; };
const probe = () => {
  const out = run("ffprobe", ["-v", "error", "-show_entries", "format=duration,size:stream=width,height,r_frame_rate", "-of", "json", video]);
  const j = JSON.parse(out); const st = (j.streams || []).find((s) => s.width) || {};
  return { seconds: +(+j.format.duration).toFixed(2), bytes: +j.format.size, width: st.width, height: st.height, fps: st.r_frame_rate };
};
const outDir = resolve(opt("out", cmd === "frames" ? ".studio/study/keyframes" : ".studio/study/frames")); mkdirSync(outDir, { recursive: true });
const stem = (opt("label", "") || basename(video).replace(/\.[^.]+$/, "")).replace(/[^a-z0-9-]+/gi, "-").toLowerCase();
const info = probe();

if (cmd === "inventory") { console.log(JSON.stringify({ file: basename(video), ...info }, null, 2)); process.exit(0); }

if (cmd === "sheet") {
  const n = +opt("frames", 12), cols = +opt("cols", 3), rows = Math.ceil(n / cols);
  const o = join(outDir, `${stem}-sheet.jpg`);
  run("ffmpeg", ["-v", "error", "-y", "-i", video, "-vf", `fps=${n}/${info.seconds},scale=640:-1,tile=${cols}x${rows}:padding=6:color=white`, "-frames:v", "1", "-update", "1", o]);
  console.log(o);
}
if (cmd === "scenes") {
  const th = opt("threshold", "0.3"), cols = +opt("cols", 4), o = join(outDir, `${stem}-scenes.jpg`);
  run("ffmpeg", ["-v", "error", "-y", "-i", video, "-vf", `select='gt(scene\\,${th})',scale=640:-1,tile=${cols}x3:padding=6:color=white`, "-fps_mode", "vfr", "-frames:v", "1", "-update", "1", o]);
  console.log(o + "  (if empty or one frame, lower --threshold, e.g. 0.15)");
}
if (cmd === "tiles") {
  const start = opt("start", undefined); if (start === undefined) die("tiles needs --start <seconds>");
  const secs = +opt("secs", 2), fps = +opt("fps", 10), cols = 5, rows = Math.ceil((secs * fps) / cols);
  const o = join(outDir, `${stem}-motion-${String(start).replace(".", "_")}s.jpg`);
  run("ffmpeg", ["-v", "error", "-y", "-ss", String(start), "-t", String(secs), "-i", video, "-vf", `fps=${fps},scale=480:-1,tile=${cols}x${rows}:padding=4:color=white`, "-frames:v", "1", "-update", "1", o]);
  console.log(`${o}  (each cell = ${Math.round(1000 / fps)} ms; count cells between start and end of a move to get its duration)`);
}
if (cmd === "frames") {
  const at = opt("at", "").split(",").filter(Boolean).map(Number);
  const times = at.length ? at : [0.1, 0.35, 0.6, 0.85].map((f) => +(f * info.seconds).toFixed(2));
  const name = opt("name", stem);
  times.forEach((t, i) => { const o = join(outDir, `${name}-${i + 1}.png`); run("ffmpeg", ["-v", "error", "-y", "-ss", String(t), "-i", video, "-frames:v", "1", o]); console.log(o + "  @" + t + "s"); });
}
