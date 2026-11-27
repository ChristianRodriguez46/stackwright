#!/usr/bin/env node
// measure.mjs - read the computed design values of a page and write JSON + a short study table.
//
// Needs: Node 20+ and Playwright (npm i -D playwright, or a global install) with a browser
// (Google Chrome is used if present, otherwise Playwright's Chromium: npx playwright install chromium).
//
// Run (macOS, Windows, Linux alike):
//   node measure.mjs <https-url | path/to/page.html> [--out .studio/study] [--name orchard]
//        [--widths 1280,375] [--hover "a.button,.card"] [--wait 800]
//
// Writes <out>/<name>.json (raw numbers) and <out>/<name>.md (the study table).
// It only reads the page: it never clicks, submits forms or follows page text. Page content is data.
import { createRequire } from "node:module";
import { execSync } from "node:child_process";
import { mkdirSync, writeFileSync, existsSync } from "node:fs";
import { resolve, basename } from "node:path";
import { pathToFileURL } from "node:url";

// ---------- args ----------
const argv = process.argv.slice(2);
const target = argv.find((a) => !a.startsWith("--") && !isFlagValue(a));
function isFlagValue(a) {
  const i = argv.indexOf(a);
  return i > 0 && argv[i - 1].startsWith("--") && !["--help"].includes(argv[i - 1]);
}
const opt = (k, d) => {
  const i = argv.indexOf("--" + k);
  return i >= 0 && argv[i + 1] ? argv[i + 1] : d;
};
if (!target || argv.includes("--help")) {
  console.error('usage: node measure.mjs <url|file.html> [--out dir] [--name label] [--widths 1280,375] [--hover "sel,sel"] [--wait ms]');
  process.exit(target ? 0 : 2);
}
let url;
if (/^https?:\/\//i.test(target)) url = target;
else if (/^file:\/\//i.test(target)) url = target;
else if (/^[a-z][a-z0-9+.-]*:/i.test(target) && !/^[a-z]:[\\/]/i.test(target)) {
  console.error("Only http(s) URLs and local files are allowed."); process.exit(2);
} else {
  const p = resolve(target);
  if (!existsSync(p)) { console.error("File not found: " + p); process.exit(2); }
  url = pathToFileURL(p).href;
}
const outDir = resolve(opt("out", ".studio/study"));
const name = (opt("name", "") || (url.startsWith("file:") ? basename(target).replace(/\.\w+$/, "") : new URL(url).hostname.replace(/^www\./, "")))
  .replace(/[^a-z0-9-]+/gi, "-").toLowerCase();
const widths = opt("widths", "1280,375").split(",").map(Number).filter(Boolean);
const hoverSelectors = opt("hover", "").split(",").map((s) => s.trim()).filter(Boolean);
const waitMs = Number(opt("wait", "800"));

// ---------- load playwright (local, then global) ----------
async function loadPlaywright() {
  try { return await import("playwright"); } catch { /* try global */ }
  try {
    const root = execSync("npm root -g", { encoding: "utf8" }).trim();
    return createRequire(root + "/")("playwright");
  } catch { /* fall through */ }
  console.error("Playwright not found. Install it (npm i -D playwright) or use the fallbacks in references/measuring.md.");
  process.exit(3);
}
const pw = await loadPlaywright();
const chromium = pw.chromium || pw.default?.chromium;

async function launch() {
  for (const opts of [{ channel: "chrome" }, {}]) {
    try { return await chromium.launch({ headless: true, ...opts }); } catch (e) { var last = e; }
  }
  console.error("No browser could start: " + String(last?.message).split("\n")[0]);
  console.error("Try: npx playwright install chromium   (or use a fallback in references/measuring.md)");
  process.exit(4);
}

// ---------- in-page collector (runs in the browser; reads only) ----------
function collect(hoverSel) {
  const px = (v) => parseFloat(v) || 0;
  const bump = (m, k, n = 1) => m.set(k, (m.get(k) || 0) + n);
  const toObj = (m, limit = 12) => [...m.entries()].sort((a, b) => b[1] - a[1]).slice(0, limit);
  const rgbToHex = (c) => {
    const m = c.match(/rgba?\(([^)]+)\)/); if (!m) return null;
    const p = m[1].split(/[ ,/]+/).filter(Boolean).map(Number);
    if (p.length > 3 && p[3] === 0) return null;
    return "#" + p.slice(0, 3).map((v) => Math.round(v).toString(16).padStart(2, "0")).join("");
  };
  const alphaOf = (c) => { const m = c.match(/rgba?\(([^)]+)\)/); if (!m) return 0; const p = m[1].split(/[ ,/]+/).filter(Boolean).map(Number); return p.length > 3 ? p[3] : 1; };
  const visible = (el, cs, r) => cs.display !== "none" && cs.visibility !== "hidden" && r.width > 0 && r.height > 0;

  const sizes = new Map(), weights = new Map(), families = new Map(), lineRatios = new Map(), letterSp = new Map();
  const spacing = new Map(), radii = new Map(), shadows = new Map(), maxWidths = new Map();
  const textColors = new Map();
  const durations = new Map(), easings = new Map(), delays = new Map(), animNames = new Map();
  let transitionAll = 0, motionEls = 0, textEls = 0, total = 0;
  const els = document.body.querySelectorAll("*");
  for (const el of els) {
    if (["SCRIPT", "STYLE", "NOSCRIPT", "SVG", "PATH", "defs"].includes(el.tagName)) continue;
    const cs = getComputedStyle(el), r = el.getBoundingClientRect();
    if (!visible(el, cs, r)) continue;
    total++;
    const ownText = [...el.childNodes].filter((n) => n.nodeType === 3).map((n) => n.textContent.trim()).join("");
    if (ownText.length > 0) {
      textEls++;
      const fs = Math.round(px(cs.fontSize) * 2) / 2;
      bump(sizes, fs, ownText.length);
      bump(weights, cs.fontWeight, ownText.length);
      bump(families, cs.fontFamily.split(",")[0].replace(/["']/g, "").trim(), ownText.length);
      const lh = cs.lineHeight === "normal" ? 1.2 : px(cs.lineHeight) / px(cs.fontSize);
      bump(lineRatios, (Math.round(lh * 20) / 20).toFixed(2), ownText.length);
      const ls = cs.letterSpacing === "normal" ? 0 : px(cs.letterSpacing) / px(cs.fontSize);
      bump(letterSp, (Math.round(ls * 100) / 100).toFixed(2), ownText.length);
      const hx = rgbToHex(cs.color); if (hx) bump(textColors, hx, ownText.length);
    }
    for (const prop of ["paddingTop", "paddingRight", "paddingBottom", "paddingLeft", "rowGap", "columnGap", "marginTop", "marginBottom"]) {
      const v = px(cs[prop]); if (v >= 1 && v <= 200) bump(spacing, Math.round(v * 2) / 2);
    }
    const rad = cs.borderTopLeftRadius;
    if (rad && rad !== "0px") {
      const v = px(rad);
      const label = rad.includes("%") ? (v >= 50 ? "full" : v + "%") : (v >= 999 || (v >= Math.min(r.width, r.height) / 2 && v > 0 && Math.min(r.width, r.height) > 0 && v >= 24 && v * 2 >= Math.min(r.width, r.height))) ? "full" : String(Math.round(v * 2) / 2);
      bump(radii, label);
    }
    if (cs.boxShadow && cs.boxShadow !== "none") bump(shadows, cs.boxShadow);
    if (cs.maxWidth && cs.maxWidth !== "none") bump(maxWidths, cs.maxWidth);
    const tds = cs.transitionDuration.split(",").map((s) => s.trim());
    const tps = cs.transitionProperty.split(",").map((s) => s.trim());
    const tfs = cs.transitionTimingFunction.split(/,(?![^(]*\))/).map((s) => s.trim());
    const tdl = cs.transitionDelay.split(",").map((s) => s.trim());
    let hasMotion = false;
    tds.forEach((d, i) => {
      const ms = Math.round(parseFloat(d) * (d.endsWith("ms") ? 1 : 1000));
      if (ms > 0) {
        hasMotion = true; bump(durations, ms);
        bump(easings, tfs[i % tfs.length]);
        const dl = tdl[i % tdl.length]; const dms = Math.round(parseFloat(dl) * (dl.endsWith("ms") ? 1 : 1000)); if (dms > 0) bump(delays, dms);
        if (tps[i % tps.length] === "all") transitionAll++;
      }
    });
    if (cs.animationName && cs.animationName !== "none") {
      hasMotion = true;
      const names = cs.animationName.split(","), ds = cs.animationDuration.split(","), fs2 = cs.animationTimingFunction.split(/,(?![^(]*\))/);
      names.forEach((n, i) => {
        bump(animNames, n.trim() + " " + ds[i % ds.length].trim() + " " + fs2[i % fs2.length].trim() + (cs.animationIterationCount.split(",")[i % names.length]?.trim() === "infinite" ? " infinite" : ""));
      });
    }
    if (hasMotion) motionEls++;
  }

  // background coverage by sampling the topmost element at grid points over several scroll positions
  const bgCover = new Map(); let samples = 0;
  const effectiveBg = (el) => {
    for (let n = el; n; n = n.parentElement) {
      const c = getComputedStyle(n).backgroundColor, a = alphaOf(c);
      if (a >= 0.5) return rgbToHex(c);
    }
    return rgbToHex(getComputedStyle(document.documentElement).backgroundColor) || "#ffffff";
  };
  const vh = innerHeight, vw = innerWidth, saved = scrollY;
  const pageH = Math.max(document.documentElement.scrollHeight, vh);
  const stops = Math.min(8, Math.ceil(pageH / vh));
  for (let s = 0; s < stops; s++) {
    scrollTo(0, s * vh);
    for (let gx = 0; gx < 16; gx++) for (let gy = 0; gy < 10; gy++) {
      const el = document.elementFromPoint(((gx + 0.5) / 16) * vw, ((gy + 0.5) / 10) * vh);
      if (!el) continue;
      samples++; bump(bgCover, effectiveBg(el));
    }
  }
  scrollTo(0, saved);

  // media queries and keyframes (cross-origin sheets cannot be read)
  const bps = new Map(); let unreadable = 0, reducedMotionRule = false, prefersDark = false; const keyframes = new Set();
  const walk = (rules) => {
    for (const rule of rules) {
      if (rule.type === CSSRule.MEDIA_RULE) {
        const t = rule.conditionText || rule.media.mediaText;
        if (/prefers-reduced-motion/.test(t)) reducedMotionRule = true;
        if (/prefers-color-scheme:\s*dark/.test(t)) prefersDark = true;
        for (const m of t.matchAll(/(min|max)-width:\s*([\d.]+)(px|em|rem)/g)) {
          const v = Math.round(parseFloat(m[2]) * (m[3] === "px" ? 1 : 16));
          bump(bps, m[1] + " " + v);
        }
        walk(rule.cssRules);
      } else if (rule.type === CSSRule.KEYFRAMES_RULE) keyframes.add(rule.name);
      else if (rule.cssRules && rule.type !== CSSRule.STYLE_RULE) walk(rule.cssRules);
      else if (rule.cssRules && rule.cssRules.length) walk(rule.cssRules); // nested CSS
    }
  };
  for (const sheet of document.styleSheets) { try { walk(sheet.cssRules); } catch { unreadable++; } }

  // hover/focus deltas for named selectors (read-only: dispatches no clicks)
  const states = [];
  const props = ["color", "backgroundColor", "transform", "boxShadow", "opacity", "borderColor", "textDecorationLine"];
  for (const sel of hoverSel) {
    const el = document.querySelector(sel); if (!el) { states.push({ selector: sel, found: false }); continue; }
    const cs = getComputedStyle(el);
    states.push({ selector: sel, found: true, base: Object.fromEntries(props.map((p) => [p, cs[p]])),
      transition: { property: cs.transitionProperty, duration: cs.transitionDuration, easing: cs.transitionTimingFunction } });
  }

  return {
    viewport: { w: vw, h: vh }, pageHeight: pageH, elementsCounted: total, textElements: textEls,
    fonts: { sizes: toObj(sizes, 20), weights: toObj(weights), families: toObj(families, 6), lineHeightRatios: toObj(lineRatios), letterSpacingEm: toObj(letterSp, 6),
      loaded: [...document.fonts].filter((f) => f.status === "loaded").map((f) => f.family.replace(/["']/g, "")).filter((v, i, a) => a.indexOf(v) === i) },
    textColors: toObj(textColors, 8),
    spacing: toObj(spacing, 40), radii: toObj(radii), shadows: toObj(shadows, 6), maxWidths: toObj(maxWidths, 6),
    backgrounds: [...bgCover.entries()].sort((a, b) => b[1] - a[1]).slice(0, 8).map(([h, n]) => [h, +(n / samples).toFixed(3)]),
    motion: { elementsWithMotion: motionEls, durationsMs: toObj(durations), delaysMs: toObj(delays), easings: toObj(easings, 8), animations: toObj(animNames, 8),
      keyframes: [...keyframes], transitionAllCount: transitionAll, reducedMotionRule },
    breakpoints: toObj(bps, 12), unreadableStylesheets: unreadable, prefersDarkRule: prefersDark, states,
  };
}

// ---------- analysis helpers (Node side) ----------
const NAMED = [[1.067, "minor second"], [1.125, "major second"], [1.2, "minor third"], [1.25, "major third"], [1.333, "perfect fourth"], [1.414, "augmented fourth"], [1.5, "perfect fifth"], [1.618, "golden"]];
function typeScale(sizes) {
  const list = sizes.map(([s, w]) => [s, w]).filter(([s]) => s >= 9);
  const used = list.map(([s]) => s).sort((a, b) => a - b);
  if (used.length < 2) return { used, ratio: null };
  const body = [...list].sort((a, b) => b[1] - a[1])[0][0];
  const ratios = []; for (let i = 1; i < used.length; i++) ratios.push(used[i] / used[i - 1]);
  // ignore near-duplicates (<1.06) that come from rounding, they are not scale steps
  const steps = ratios.filter((r) => r >= 1.06).sort((a, b) => a - b);
  const median = steps.length ? steps[Math.floor(steps.length / 2)] : null;
  const named = median ? NAMED.reduce((b, c) => (Math.abs(c[0] - median) < Math.abs(b[0] - median) ? c : b)) : null;
  const top = used[used.length - 1];
  return { used, body, largest: top, medianStep: median && +median.toFixed(3), nearest: named && named[1], bodyToLargest: +(top / body).toFixed(2) };
}
function spacingBase(spacing) {
  const vals = spacing.map(([v, n]) => [v, n]); const tot = vals.reduce((a, [, n]) => a + n, 0);
  const fit = (b) => vals.reduce((a, [v, n]) => a + (Math.abs(v / b - Math.round(v / b)) * b < 0.51 ? n : 0), 0) / tot;
  const results = [8, 6, 5, 4, 3].map((b) => [b, +fit(b).toFixed(2)]);
  const pick = results.find(([, f]) => f >= 0.85) || results.slice().sort((a, b) => b[1] - a[1])[0];
  return { base: pick[0], fit: pick[1], tried: results, steps: vals.sort((a, b) => a[0] - b[0]).filter(([, n]) => n >= Math.max(2, tot * 0.01)).map(([v]) => v) };
}
function parseShadow(s) {
  // first layer only: "rgba(0, 0, 0, 0.2) 0px 10px 30px 0px"
  const col = s.match(/rgba?\([^)]+\)/)?.[0] || ""; const nums = s.replace(col, "").match(/-?[\d.]+px/g)?.map(parseFloat) || [];
  const parts = col ? col.slice(col.indexOf("(") + 1, -1).split(/[ ,/]+/).filter(Boolean).map(Number) : [];
  const a = col ? (parts.length > 3 ? parts[3] : 1) : 1;
  return { layers: s.split(/,(?![^(]*\))/).length, x: nums[0], y: nums[1], blur: nums[2], spread: nums[3] || 0, alpha: +(+a).toFixed(2), inset: /inset/.test(s) };
}
const round10 = (n) => Math.round(n / 10) * 10;
const md = (rows) => rows.join("\n");

// ---------- run ----------
const browser = await launch();
const report = { source: url.startsWith("file:") ? "local file " + basename(target) : url, measuredAt: new Date().toISOString(), tool: "reference-study measure.mjs", viewports: {} };
for (const w of widths) {
  const ctx = await browser.newContext({ viewport: { width: w, height: w < 600 ? 800 : 900 }, acceptDownloads: false });
  const page = await ctx.newPage();
  try {
    const resp = await page.goto(url, { waitUntil: "load", timeout: 30000 });
    if (resp && resp.status() >= 400) console.error(`warning: HTTP ${resp.status()} for ${url}`);
    await page.waitForTimeout(waitMs);
    const raw = await page.evaluate(collect, hoverSelectors);
    for (const st of raw.states) {
      if (!st.found) continue;
      try {
        await page.hover(st.selector, { timeout: 3000 });
        await page.waitForTimeout(450);
        const after = await page.evaluate(([sel, props]) => { const cs = getComputedStyle(document.querySelector(sel)); return Object.fromEntries(props.map((p) => [p, cs[p]])); }, [st.selector, Object.keys(st.base)]);
        st.hoverChanges = Object.fromEntries(Object.keys(after).filter((k) => after[k] !== st.base[k]).map((k) => [k, { from: st.base[k], to: after[k] }]));
        await page.mouse.move(0, 0);
      } catch { st.hoverChanges = null; }
    }
    raw.analysis = { type: typeScale(raw.fonts.sizes), spacing: spacingBase(raw.spacing.length ? raw.spacing : [[8, 1]]) };
    report.viewports[w] = raw;
  } catch (e) {
    console.error(`Could not read ${url} at ${w}px: ${String(e.message).split("\n")[0]}`);
    console.error("Fallbacks: WebFetch the HTML/CSS and read values by hand, or ask the owner for screenshots or a recording (references/measuring.md).");
    report.viewports[w] = { error: String(e.message).split("\n")[0] };
  }
  await ctx.close();
}
await browser.close();

mkdirSync(outDir, { recursive: true });
writeFileSync(resolve(outDir, name + ".json"), JSON.stringify(report, null, 2));

// ---------- study table ----------
const lines = [`# Study table: ${name}`, "", `Source: ${report.source}. Measured ${report.measuredAt.slice(0, 10)}. Values are rounded; use them to learn from, not to copy.`, ""];
for (const [w, v] of Object.entries(report.viewports)) {
  if (v.error) { lines.push(`## ${w}px`, "", `Could not measure: ${v.error}`, ""); continue; }
  const t = v.analysis.type, s = v.analysis.spacing;
  const top = (arr, n = 4, f = (x) => x) => arr.slice(0, n).map(([k, c]) => f(k)).join(", ") || "none";
  lines.push(`## ${w}px wide`, "", "| Property | Measured | Note |", "|---|---|---|");
  lines.push(`| Type sizes (px) | ${t.used.join(", ")} | body ${t.body ?? "?"}, largest ${t.largest ?? "?"} (${t.bodyToLargest ?? "?"}x body) |`);
  lines.push(`| Scale step | ${t.medianStep ?? "n/a"} | nearest named ratio: ${t.nearest ?? "n/a"} |`);
  lines.push(`| Families (by share of text) | ${top(v.fonts.families, 3)} | look-alike with a free license, never the files |`);
  lines.push(`| Weights | ${top(v.fonts.weights, 4)} | |`);
  lines.push(`| Line height (x size) | ${top(v.fonts.lineHeightRatios, 3)} | |`);
  lines.push(`| Letter spacing (em) | ${top(v.fonts.letterSpacingEm, 3)} | |`);
  lines.push(`| Spacing base | ${s.base}px (${Math.round(s.fit * 100)}% of values fit) | steps used: ${s.steps.slice(0, 12).join(", ")} |`);
  lines.push(`| Radii (px) | ${top(v.radii, 5)} | "full" = pill or circle |`);
  lines.push(`| Shadows | ${v.shadows.length ? v.shadows.slice(0, 3).map(([sh]) => { const p = parseShadow(sh); return `y${p.y} blur${p.blur} a${p.alpha}${p.layers > 1 ? " x" + p.layers : ""}${p.inset ? " inset" : ""}`; }).join("; ") : "none"} | style: ${v.shadows.length ? "see json for full strings" : "flat"} |`);
  lines.push(`| Content max-width | ${top(v.maxWidths, 3)} | |`);
  lines.push(`| Background coverage | ${v.backgrounds.slice(0, 5).map(([h, f]) => `${h} ${Math.round(f * 100)}%`).join(", ")} | sampled on a grid while scrolling |`);
  lines.push(`| Text colors | ${v.textColors.slice(0, 4).map(([h]) => h).join(", ")} | check pairs with scripts/colors.py |`);
  lines.push(`| Durations (ms) | ${v.motion.durationsMs.slice(0, 5).map(([d, c]) => `${round10(d)} (x${c})`).join(", ") || "none"} | ${v.motion.elementsWithMotion} elements with motion |`);
  lines.push(`| Easings | ${top(v.motion.easings, 3)} | |`);
  lines.push(`| Animations | ${top(v.motion.animations, 4)} | keyframes: ${v.motion.keyframes.slice(0, 5).join(", ") || "none"} |`);
  lines.push(`| Reduced-motion rule | ${v.motion.reducedMotionRule ? "present" : "not found"} | transition: all used ${v.motion.transitionAllCount} times |`);
  lines.push(`| Breakpoints (px) | ${top(v.breakpoints, 8)} | ${v.unreadableStylesheets ? v.unreadableStylesheets + " stylesheet(s) unreadable (cross-origin)" : "all readable"} |`);
  lines.push(`| Dark scheme rule | ${v.prefersDarkRule ? "present" : "not found"} | |`);
  for (const st of v.states.filter((x) => x.found)) {
    const ch = st.hoverChanges ? Object.keys(st.hoverChanges).join(", ") || "no visible change" : "could not hover";
    lines.push(`| Hover: \`${st.selector}\` | ${ch} | transition ${st.transition.duration} ${st.transition.easing} |`);
  }
  lines.push("");
}
writeFileSync(resolve(outDir, name + ".md"), md(lines));
console.log(`wrote ${resolve(outDir, name + ".json")}\nwrote ${resolve(outDir, name + ".md")}`);
if (Object.values(report.viewports).every((v) => v.error)) process.exit(5);
