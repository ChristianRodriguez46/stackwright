#!/usr/bin/env node
// qa-pass.mjs - one browser pass over a URL with a PASS / FAIL line per check.
//
// Needs: Node 18+ and the `playwright` package (global or local) with a browser (Chromium from
// `npx playwright install chromium`, or an installed Google Chrome). Nothing else. axe-core is
// used only if it resolves from the project being tested; otherwise the report says "axe not available".
//   macOS / Linux:  node qa-pass.mjs http://127.0.0.1:3000/
//   Windows:        node qa-pass.mjs http://127.0.0.1:3000/        (PowerShell or cmd)
//   If `import 'playwright'` fails, run: npm i -D playwright   (or set CHROME_PATH to a Chrome/Edge binary).
//
// Usage: node qa-pass.mjs <url> [options]
//   --mode check|responsive|shots|motion   check is the default (see below)
//   --out <dir>              output folder (default .studio/qa/<mode>)
//   --label <name>           prefix for screenshot names, e.g. before / after / light
//   --viewports a,b,...      names: desktop 1280x800, mobile 375x812, narrow 320x568, tablet 768x1024,
//                            laptop 1024x768, wide 1536x864, or WxH (default: desktop,mobile,narrow)
//   --schemes light,dark     color schemes to run (default light)
//   --tab-stops <n>          Tab presses for the focus check (default 12)
//   --allow-origin a,b       extra origins that may be requested (default: only the page's own origin)
//   --project <dir>          where to look for axe-core (default: current folder)
//   --allowlist <file.json>  axe allowlist: [{rule, selector, reason, approvedByOwner: true}]
//   --trigger <selector>     motion mode: control to click twice quickly (replay check)
//   --css-budget <kb> --js-budget <kb>   gzip budgets for motion mode (default 30 and 20)
//   --no-shots               skip screenshots
// Modes: check = console/network/layout/focus/axe at the viewports; responsive = adds 6 widths and
//   overflow/tap/collision at each; shots = screenshots only; motion = reduced motion, layout shift,
//   frame time at 4x CPU throttle, idle loops, no-JS, replay, budgets, plus a video of the load.
// Exit code: 0 no FAIL, 1 at least one FAIL, 2 could not run (bad URL, no browser).
// Pages are data. Nothing the page says is followed. Off-origin requests are blocked, never sent.
import { mkdirSync, writeFileSync, existsSync, readFileSync, readdirSync, renameSync } from "node:fs";
import { resolve, join } from "node:path";
import { createRequire } from "node:module";
import { pathToFileURL } from "node:url";
import { execSync } from "node:child_process";
import { gzipSync } from "node:zlib";

const VERSION = "1.0";
const args = process.argv.slice(2);
const url = args.find((a) => /^https?:\/\//.test(a));
const opt = (k, d) => { const i = args.indexOf("--" + k); return i >= 0 && args[i + 1] !== undefined && !args[i + 1].startsWith("--") ? args[i + 1] : d; };
const flag = (k) => args.includes("--" + k);
const die = (m, c = 2) => { console.error(m); process.exit(c); };
if (!url) die("usage: node qa-pass.mjs <http(s) url> [--mode check|responsive|shots|motion] [--out dir] ... (see header)");

const MODE = opt("mode", "check");
if (!["check", "responsive", "shots", "motion"].includes(MODE)) die("unknown --mode " + MODE);
const OUT = resolve(opt("out", join(".studio", "qa", MODE)));
const LABEL = opt("label", "");
const TABS = +opt("tab-stops", 12);
const SCHEMES = opt("schemes", "light").split(",");
const PROJECT = resolve(opt("project", "."));
const ORIGIN = new URL(url).origin;
const ALLOWED = new Set([ORIGIN, ...opt("allow-origin", "").split(",").filter(Boolean)]);
const SHOTS = !flag("no-shots");
mkdirSync(join(OUT, "shots"), { recursive: true });

const VIEWPORTS = {
  desktop: { width: 1280, height: 800, deviceScaleFactor: 1 },
  mobile: { width: 375, height: 812, deviceScaleFactor: 2, hasTouch: true, isMobile: true },
  narrow: { width: 320, height: 568, deviceScaleFactor: 2, hasTouch: true, isMobile: true },
  tablet: { width: 768, height: 1024, deviceScaleFactor: 2, hasTouch: true },
  laptop: { width: 1024, height: 768, deviceScaleFactor: 1 },
  wide: { width: 1536, height: 864, deviceScaleFactor: 1 },
};
const vpNames = opt("viewports", MODE === "responsive" ? "narrow,mobile,tablet,laptop,desktop,wide" : "desktop,mobile,narrow").split(",");
const ctxOf = ({ name, width, height, ...rest }) => ({ viewport: { width, height }, ...rest });
const vp = (n) => {
  if (VIEWPORTS[n]) return { name: n, ...VIEWPORTS[n] };
  const m = /^(\d+)x(\d+)$/.exec(n); if (!m) die("unknown viewport " + n);
  return { name: n, width: +m[1], height: +m[2], deviceScaleFactor: 1 };
};

// ---------- load Playwright and a browser ----------
async function loadPlaywright() {
  try { return await import("playwright"); } catch {}
  try { return await import("playwright-core"); } catch {}
  try {
    const root = execSync("npm root -g", { encoding: "utf8" }).trim();
    for (const n of ["playwright", "playwright-core"]) {
      const p = join(root, n, "index.mjs");
      if (existsSync(p)) return await import(pathToFileURL(p).href);
    }
  } catch {}
  die("Playwright not found. Install it: npm i -D playwright  (then: npx playwright install chromium).", 2);
}
const pw = await loadPlaywright();
async function launch() {
  const tries = [{}, { channel: "chrome" }, { channel: "msedge" }];
  if (process.env.CHROME_PATH) tries.unshift({ executablePath: process.env.CHROME_PATH });
  for (const p of ["/usr/bin/google-chrome", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]) if (existsSync(p)) tries.push({ executablePath: p });
  let last;
  for (const t of tries) { try { return await pw.chromium.launch(t); } catch (e) { last = e; } }
  die("No browser could start: " + String(last).split("\n")[0] + "\nRun: npx playwright install chromium (or set CHROME_PATH).", 2);
}

// ---------- report plumbing ----------
const lines = [];   // {status, check, vp, detail}
const add = (status, check, vpName, detail = "") => lines.push({ status, check, vp: vpName, detail });
const trim = (s, n = 160) => (s.length > n ? s.slice(0, n - 1) + "..." : s);
const FIND_HINT = {
  "console": "Console errors or warnings on load: open DevTools there, fix the source, reload.",
  "pageerror": "An uncaught exception fires on load: fix the throwing code.",
  "request-failed": "A request failed: fix the URL or remove the call.",
  "http-status": "A request returned 4xx/5xx: fix the path or the server route.",
  "off-origin": "The page calls another origin: self-host it, or allow it on the record.",
  "overflow-x": "The page scrolls sideways: find the widest element and constrain it.",
  "tap-size": "Targets under 24x24 CSS px: raise min-width and min-height (44 for primary).",
  "focus-visible": "A control shows no focus ring: restore outline or box-shadow on :focus-visible.",
  "img-alt": "Images without an alt attribute: add alt text, or alt=\"\" if decorative.",
  "input-label": "Inputs without a programmatic label: add <label for> or aria-label.",
  "doc-basics": "Add the lang attribute and a title.",
  "reduced-motion": "Page still changes under prefers-reduced-motion: gate loops and autoplay.",
  "cls": "Layout shifts while loading: reserve space (width/height, min-height) for late content.",
  "no-js": "Content is missing with scripts off: ship a readable base state in HTML/CSS.",
  "idle-loops": "Offscreen animation still runs: pause it when scrolled away.",
  "axe": "Axe found serious or critical issues: see the node list in report.json.",
};

// ---------- in-page probes (kept as strings so they run in the page) ----------
const PROBE_LAYOUT = (W) => {
  const vis = (el) => { const r = el.getBoundingClientRect(); const cs = getComputedStyle(el); return r.width > 0 && r.height > 0 && cs.visibility !== "hidden" && cs.display !== "none" && +cs.opacity > 0; };
  const sel = (el) => el.tagName.toLowerCase() + (el.id ? "#" + el.id : "") + (el.classList.length ? "." + [...el.classList].slice(0, 2).join(".") : "");
  const doc = document.documentElement;
  const out = { overflowPx: 0, inner: W };
  const widest = [...document.body.querySelectorAll("*")].filter((e) => e.getBoundingClientRect().right > W + 1 && vis(e)).slice(0, 3).map(sel);
  out.widest = widest;
  const maxRight = Math.max(doc.scrollWidth, ...[...document.body.querySelectorAll('*')].filter(vis).map((e) => e.getBoundingClientRect().right));
  out.overflowPx = Math.max(0, Math.round(maxRight - W));
  const ctl = [...document.querySelectorAll("a[href], button, input:not([type=hidden]), select, textarea, summary, [role=button], [role=link], [tabindex]:not([tabindex='-1'])")].filter(vis);
  const small = [], mid = [];
  for (const el of ctl) {
    const r = el.getBoundingClientRect();
    const inline = el.tagName === "A" && getComputedStyle(el).display === "inline" && el.closest("p, li, td, dd, label, span");
    if (inline) continue; // WCAG 2.5.8 exempts links inside a sentence
    if (r.width < 24 || r.height < 24) small.push(`${sel(el)} ${Math.round(r.width)}x${Math.round(r.height)}`);
    else if (r.width < 44 || r.height < 44) mid.push(sel(el));
  }
  out.small = small; out.mid = mid.length; out.controls = ctl.length;
  const coll = [];
  for (let i = 0; i < ctl.length; i++) for (let j = i + 1; j < ctl.length; j++) {
    const a = ctl[i], b = ctl[j]; if (a.contains(b) || b.contains(a)) continue;
    const ra = a.getBoundingClientRect(), rb = b.getBoundingClientRect();
    const w = Math.min(ra.right, rb.right) - Math.max(ra.left, rb.left), h = Math.min(ra.bottom, rb.bottom) - Math.max(ra.top, rb.top);
    if (w > 4 && h > 4) coll.push(sel(a) + " x " + sel(b));
  }
  out.collisions = coll.slice(0, 5);
  const imgs = [...document.images].filter((i) => !i.hasAttribute("alt") && i.getAttribute("role") !== "presentation" && i.getAttribute("aria-hidden") !== "true");
  out.imgNoAlt = imgs.map((i) => trimSrc(i.getAttribute("src") || "")).slice(0, 5);
  function trimSrc(s) { return s.length > 50 ? s.slice(0, 47) + "..." : s; }
  const inputs = [...document.querySelectorAll("input, select, textarea")].filter((e) => !["hidden", "submit", "button", "reset", "image"].includes(e.type));
  out.noLabel = inputs.filter((e) => {
    if (e.getAttribute("aria-label") || e.getAttribute("aria-labelledby") || e.title) return false;
    if (e.id && document.querySelector(`label[for="${CSS.escape(e.id)}"]`)) return false;
    return !e.closest("label");
  }).map(sel).slice(0, 5);
  out.lang = document.documentElement.getAttribute("lang") || "";
  out.title = document.title || "";
  // equal edges: wide blocks that are not full-bleed should have matching left and right gaps
  const uneven = [];
  for (const el of document.body.children) {
    if (!vis(el)) continue; const r = el.getBoundingClientRect();
    if (r.width < W * 0.5 || r.width > W - 2 || r.left < 0) continue;
    const l = r.left, rr = W - r.right; if (Math.abs(l - rr) > 2) uneven.push(`${sel(el)} left ${Math.round(l)} right ${Math.round(rr)}`);
  }
  out.uneven = uneven.slice(0, 3);
  return out;
};

const PROBE_FOCUS = () => {
  const el = document.activeElement; if (!el || el === document.body) return { body: true };
  const cs = getComputedStyle(el); const r = el.getBoundingClientRect();
  const ring = (cs.outlineStyle !== "none" && parseFloat(cs.outlineWidth) > 0) || (cs.boxShadow && cs.boxShadow !== "none");
  const name = (el.getAttribute("aria-label") || el.innerText || el.value || el.getAttribute("href") || el.id || "").trim().slice(0, 40);
  return { tag: el.tagName.toLowerCase(), name, href: el.getAttribute("href") || "", ring: !!ring, visible: r.bottom > 0 && r.top < window.innerHeight && r.right > 0 && r.left < window.innerWidth, key: el.tagName + "|" + name + "|" + Math.round(r.top) + "|" + Math.round(r.left) };
};

// ---------- axe (only if it resolves from the project) ----------
function findAxe() {
  const req = createRequire(join(PROJECT, "noop.js"));
  for (const spec of ["axe-core/axe.min.js"]) { try { return readFileSync(req.resolve(spec), "utf8"); } catch {} }
  try { const p = req.resolve("@axe-core/playwright"); const r2 = createRequire(p); return readFileSync(r2.resolve("axe-core/axe.min.js"), "utf8"); } catch {}
  return null;
}
const AXE_SRC = findAxe();
const ALLOW = opt("allowlist", "") && existsSync(opt("allowlist", "")) ? JSON.parse(readFileSync(opt("allowlist", ""), "utf8")) : [];
async function runAxe(page, tag) {
  if (!AXE_SRC) { add("SKIP", "axe", tag, "axe not available (axe-core does not resolve from " + PROJECT + "); run: npm i -D @axe-core/playwright"); return; }
  await page.addScriptTag({ content: AXE_SRC });
  const res = await page.evaluate(async () => await window.axe.run(document, { runOnly: { type: "tag", values: ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa", "best-practice"] } }));
  const allowed = (v, n) => ALLOW.some((a) => a.approvedByOwner === true && a.rule === v.id && (!a.selector || n.target.join(" ").includes(a.selector)) && a.reason);
  const bad = [];
  for (const v of res.violations) for (const n of v.nodes) if (["serious", "critical"].includes(v.impact) && !allowed(v, n)) bad.push({ rule: v.id, impact: v.impact, selector: n.target.join(" "), help: v.help });
  const soft = res.violations.filter((v) => !["serious", "critical"].includes(v.impact)).length;
  writeFileSync(join(OUT, `axe-${tag}.json`), JSON.stringify(res.violations, null, 2));
  if (bad.length) add("FAIL", "axe", tag, `${bad.length} serious/critical node(s): ${trim([...new Set(bad.map((b) => b.rule))].join(", "))} (details in axe-${tag}.json)`);
  else add("PASS", "axe", tag, `no unexplained serious/critical issues; ${soft} moderate/minor rule(s) reported in axe-${tag}.json`);
}

// ---------- a context with the owner's auto-fixture: logs everything, blocks off-origin ----------
async function newCtx(browser, v, scheme, extra = {}) {
  const ctx = await browser.newContext({ ...ctxOf(v), colorScheme: scheme, ...extra });
  const log = { console: [], pageerror: [], failed: [], status: [], offOrigin: [], requests: [], cssGz: 0, jsGz: 0 };
  await ctx.route("**/*", (route) => {
    const u = route.request().url();
    if (/^(data|blob|about):/.test(u)) return route.continue();
    let o; try { o = new URL(u).origin; } catch { return route.continue(); }
    if (!ALLOWED.has(o)) { log.offOrigin.push(u); return route.abort("blockedbyclient"); }
    return route.continue();
  });
  ctx.on("page", (p) => {
    p.on("console", (m) => { if (["error", "warning"].includes(m.type())) log.console.push(`${m.type()}: ${m.text()}`); });
    p.on("pageerror", (e) => log.pageerror.push(String(e.message || e)));
    p.on("requestfailed", (r) => { if (!log.offOrigin.includes(r.url())) log.failed.push(`${r.url()} (${r.failure()?.errorText})`); });
    p.on("request", (r) => { if (!/^(data|blob):/.test(r.url())) log.requests.push(r.url()); });
    p.on("response", async (r) => {
      if (r.status() >= 400) log.status.push(`${r.status()} ${r.url()}`);
      const ct = r.headers()["content-type"] || "";
      if (r.status() < 400 && /css|javascript/.test(ct) && r.url().startsWith(ORIGIN)) {
        try { const n = gzipSync(await r.body()).length; if (/css/.test(ct)) log.cssGz += n; else log.jsGz += n; } catch {}
      }
    });
  });
  return { ctx, log };
}
async function gotoSettled(page) {
  const resp = await page.goto(url, { waitUntil: "load", timeout: 20000 });
  await page.waitForLoadState("networkidle", { timeout: 4000 }).catch(() => {});
  await page.waitForTimeout(400);
  return resp;
}

// ---------- the per-viewport check ----------
async function checkViewport(browser, v, scheme) {
  const tag = `${v.name}${SCHEMES.length > 1 || scheme !== "light" ? "-" + scheme : ""}`;
  const { ctx, log } = await newCtx(browser, v, scheme);
  const page = await ctx.newPage();
  let resp;
  try { resp = await gotoSettled(page); } catch (e) { add("FAIL", "load", tag, trim(String(e.message).split("\n")[0])); await ctx.close(); return; }
  if (!resp || resp.status() >= 400) add("FAIL", "load", tag, `main document returned ${resp ? resp.status() : "no response"}`);
  if (MODE === "shots") {
    if (SHOTS) await page.screenshot({ path: join(OUT, "shots", `${LABEL ? LABEL + "-" : ""}${tag}.png`), fullPage: true });
    await ctx.close(); return;
  }

  add(log.console.length ? "FAIL" : "PASS", "console", tag, log.console.length ? trim(`${log.console.length}: ${log.console[0]}`) : "no errors or warnings");
  add(log.pageerror.length ? "FAIL" : "PASS", "pageerror", tag, log.pageerror.length ? trim(log.pageerror[0]) : "none");
  add(log.failed.length ? "FAIL" : "PASS", "request-failed", tag, log.failed.length ? trim(`${log.failed.length}: ${log.failed[0]}`) : "none");
  add(log.status.length ? "FAIL" : "PASS", "http-status", tag, log.status.length ? trim(`${log.status.length}: ${log.status[0]}`) : "no 4xx/5xx");
  add(log.offOrigin.length ? "FAIL" : "PASS", "off-origin", tag, log.offOrigin.length ? trim(`${log.offOrigin.length} blocked: ${log.offOrigin[0]}`) : "only " + [...ALLOWED].join(", "));

  const L = await page.evaluate(PROBE_LAYOUT, v.width);
  if (SHOTS) await page.screenshot({ path: join(OUT, "shots", `${LABEL ? LABEL + "-" : ""}${tag}.png`), fullPage: true });
  await page.setViewportSize({ width: v.width, height: v.height });
  add(L.overflowPx > 0 ? "FAIL" : "PASS", "overflow-x", tag, L.overflowPx > 0 ? `content runs ${L.overflowPx}px past the ${L.inner}px viewport; first offenders: ${L.widest.join(", ")}` : "no horizontal scroll");
  add(L.small.length ? "FAIL" : "PASS", "tap-size", tag, L.small.length ? trim(`${L.small.length} target(s) under 24x24: ${L.small.slice(0, 3).join("; ")}`) : `${L.controls} control(s), none under 24x24`);
  if (v.isMobile || v.width <= 480) add(L.mid ? "WARN" : "PASS", "tap-44", tag, L.mid ? `${L.mid} target(s) between 24 and 44 px (fine for secondary, small for primary)` : "none under 44");
  add(L.collisions.length ? "WARN" : "PASS", "collision", tag, L.collisions.length ? trim(L.collisions.join("; ")) : "no overlapping controls");
  if (v.width <= 480) add(L.uneven.length ? "WARN" : "PASS", "equal-edges", tag, L.uneven.length ? trim(L.uneven.join("; ")) : "side gaps match");
  add(L.imgNoAlt.length ? "FAIL" : "PASS", "img-alt", tag, L.imgNoAlt.length ? trim(`${L.imgNoAlt.length} without alt: ${L.imgNoAlt[0]}`) : "all images have alt");
  add(L.noLabel.length ? "FAIL" : "PASS", "input-label", tag, L.noLabel.length ? trim(`${L.noLabel.length} unlabeled: ${L.noLabel.join(", ")}`) : "all inputs labeled");
  add(!L.lang || !L.title ? "FAIL" : "PASS", "doc-basics", tag, !L.lang || !L.title ? `missing ${[!L.lang && "lang", !L.title && "title"].filter(Boolean).join(" and ")}` : "lang and title present");

  // keyboard: Tab through the first N stops, check each has a visible indicator
  await page.evaluate(() => { document.activeElement && document.activeElement.blur && document.activeElement.blur(); window.scrollTo(0, 0); });
  const noRing = [], seen = new Set(); let first = null, stops = 0, lost = false;
  for (let i = 0; i < TABS; i++) {
    await page.keyboard.press("Tab");
    const f = await page.evaluate(PROBE_FOCUS);
    if (f.body) { lost = i > 0; break; }
    if (seen.has(f.key)) break; seen.add(f.key); stops++;
    if (!first) first = f;
    if (!f.ring) noRing.push(`${f.tag} "${f.name}"`);
  }
  if (!stops) add("WARN", "focus-visible", tag, "Tab reached nothing focusable");
  else add(noRing.length ? "FAIL" : "PASS", "focus-visible", tag, noRing.length ? trim(`${noRing.length}/${stops} stop(s) without ring: ${noRing.slice(0, 3).join("; ")}`) : `${stops} stop(s) all show an outline or shadow`);
  if (stops) add(first.tag === "a" && first.href.startsWith("#") && first.visible ? "PASS" : "WARN", "skip-link", tag, first.tag === "a" && first.href.startsWith("#") ? "first stop is an in-page link" : `first Tab stop is ${first.tag} "${first.name}", not a skip link`);
  if (SHOTS && stops) await page.screenshot({ path: join(OUT, "shots", `${LABEL ? LABEL + "-" : ""}${tag}-focus.png`) });

  await runAxe(page, tag);

  // reduced motion: two shots 1 s apart must be identical
  if (v.name === "desktop" && scheme === "light") {
    const rm = await browser.newContext({ ...ctxOf(v), reducedMotion: "reduce" });
    await rm.route("**/*", (route) => { try { return ALLOWED.has(new URL(route.request().url()).origin) || /^(data|blob):/.test(route.request().url()) ? route.continue() : route.abort(); } catch { return route.continue(); } });
    const p2 = await rm.newPage(); await p2.goto(url, { waitUntil: "load" }).catch(() => {}); await p2.waitForTimeout(600);
    const a = await p2.screenshot({ animations: "allow" }); await p2.waitForTimeout(1000); const b = await p2.screenshot({ animations: "allow" });
    add(a.equals(b) ? "PASS" : "FAIL", "reduced-motion", tag, a.equals(b) ? "two shots 1 s apart are identical under prefers-reduced-motion" : "the page still changes 1 s apart under prefers-reduced-motion");
    await rm.close();
  }
  writeFileSync(join(OUT, `requests-${tag}.json`), JSON.stringify({ requests: log.requests, offOrigin: log.offOrigin, console: log.console, pageerror: log.pageerror, failed: log.failed, status: log.status }, null, 2));
  await ctx.close();
}

// ---------- motion mode ----------
async function motionPass(browser) {
  const v = vp("desktop"), tag = "desktop";
  const vdir = join(OUT, "video"); mkdirSync(vdir, { recursive: true });
  const { ctx, log } = await newCtx(browser, v, "light", { recordVideo: { dir: vdir, size: { width: 1280, height: 800 } } });
  await ctx.addInitScript(() => {
    window.__cls = 0; window.__long = []; window.__raf = 0;
    try { new PerformanceObserver((l) => { for (const e of l.getEntries()) if (!e.hadRecentInput) window.__cls += e.value; }).observe({ type: "layout-shift", buffered: true }); } catch {}
    try { new PerformanceObserver((l) => { for (const e of l.getEntries()) window.__long.push(e.duration); }).observe({ type: "longtask", buffered: true }); } catch {}
    const raf = window.requestAnimationFrame.bind(window); window.requestAnimationFrame = (cb) => { window.__raf++; return raf(cb); };
  });
  const page = await ctx.newPage();
  await gotoSettled(page);
  if (SHOTS) await page.screenshot({ path: join(OUT, "shots", `${LABEL ? LABEL + "-" : ""}motion-load.png`) });
  const cls = await page.evaluate(() => window.__cls);
  add(cls > 0.1 ? "FAIL" : cls > 0 ? "WARN" : "PASS", "cls", tag, `layout shift ${cls.toFixed(3)} through load (target 0, fail above 0.1)`);

  // frame time under 4x CPU throttle while scrolling for 5 s
  const cdp = await ctx.newCDPSession(page);
  await cdp.send("Emulation.setCPUThrottlingRate", { rate: 4 });
  const fr = await page.evaluate(() => new Promise((done) => {
    const d = []; let last = performance.now(), t0 = last; const max = document.documentElement.scrollHeight - innerHeight;
    (function tick(now) { d.push(now - last); last = now; scrollTo(0, max > 0 ? ((now - t0) / 5000) * max : 0); if (now - t0 < 5000) requestAnimationFrame(tick); else done(d.slice(1)); })(last);
  }));
  await cdp.send("Emulation.setCPUThrottlingRate", { rate: 1 });
  const over = fr.filter((x) => x > 20).length / Math.max(1, fr.length);
  add(over > 0.1 ? "WARN" : "PASS", "frame-time", tag, `${(over * 100).toFixed(0)}% of ${fr.length} frames over 20 ms at 4x throttle (headless, software rendering: a relative signal, not a device result)`);
  const longT = await page.evaluate(() => window.__long);
  add(longT.reduce((a, b) => a + b, 0) > 500 ? "WARN" : "PASS", "long-tasks", tag, `${longT.length} long task(s), ${Math.round(longT.reduce((a, b) => a + b, 0))} ms total`);

  // idle cost: scrolled to the bottom, hero away
  await page.waitForTimeout(800);
  const r0 = await page.evaluate(() => window.__raf); await page.waitForTimeout(1000); const r1 = await page.evaluate(() => window.__raf);
  const off = await page.evaluate(() => document.getAnimations().filter((a) => a.playState === "running" && a.effect && a.effect.getComputedTiming().iterations === Infinity && a.effect.target && (() => { const r = a.effect.target.getBoundingClientRect(); return r.bottom < 0 || r.top > innerHeight; })()).length);
  add(off || r1 - r0 > 5 ? (off ? "FAIL" : "WARN") : "PASS", "idle-loops", tag, `${off} looping animation(s) running offscreen; page code requested ${r1 - r0} animation frame(s) in 1 s while idle`);
  const wc = await page.evaluate(() => { const run = new Set(document.getAnimations().map((a) => a.effect && a.effect.target)); return [...document.querySelectorAll("*")].filter((e) => getComputedStyle(e).willChange !== "auto" && !run.has(e)).length; });
  add(wc ? "WARN" : "PASS", "will-change", tag, wc ? `${wc} element(s) keep will-change with no animation running` : "no stray will-change");

  // replay / interruption
  const trig = opt("trigger", "");
  if (trig) {
    await page.evaluate(() => scrollTo(0, 0));
    const before = await page.evaluate(() => document.querySelectorAll("*").length);
    await page.click(trig, { timeout: 3000 }).catch(() => {}); await page.waitForTimeout(60); await page.click(trig, { timeout: 3000 }).catch(() => {});
    await page.waitForTimeout(1800);
    const after = await page.evaluate(() => ({ n: document.querySelectorAll("*").length, a: document.getAnimations().filter((x) => x.playState === "running").length }));
    add(after.n > before + 5 || after.a > 3 ? "FAIL" : "PASS", "replay", tag, `after two quick triggers: ${after.n - before} extra node(s), ${after.a} animation(s) still running`);
  } else add("SKIP", "replay", tag, "no --trigger selector given; pass one to test double-trigger behavior");
  add("SKIP", "hidden-tab-pause", tag, "headless cannot hide the tab; owner-run manual check");

  // budgets
  const cssB = +opt("css-budget", 30), jsB = +opt("js-budget", 20);
  add(log.cssGz / 1024 > cssB ? "FAIL" : "PASS", "budget-css", tag, `${(log.cssGz / 1024).toFixed(1)} KB gzip of ${cssB} KB`);
  add(log.jsGz / 1024 > jsB ? "WARN" : "PASS", "budget-js", tag, `${(log.jsGz / 1024).toFixed(1)} KB gzip of ${jsB} KB (own-origin files only)`);
  const jsOnText = await page.evaluate(() => document.body.innerText.replace(/\s+/g, " ").length);
  const vid = page.video(); await ctx.close();
  try { const p = await vid.path(); const dest = join(vdir, "load-and-scroll.webm"); renameSync(p, dest); add("PASS", "recording", tag, "video saved: " + dest + " (make a contact sheet: node <reference-study>/scripts/recording.mjs sheet <file>)"); } catch { add("SKIP", "recording", tag, "no video written"); }

  // no JavaScript
  const nj = await browser.newContext({ ...ctxOf(v), javaScriptEnabled: false });
  const p3 = await nj.newPage(); await p3.goto(url, { waitUntil: "load" }).catch(() => {});
  const html = await p3.content();
  const visibleNoJs = await p3.evaluate(() => document.body.innerText.replace(/\s+/g, " ").length).catch(() => null);
  if (SHOTS) await p3.screenshot({ path: join(OUT, "shots", `${LABEL ? LABEL + "-" : ""}no-js.png`) });
  await nj.close();
  if (visibleNoJs === null) add("SKIP", "no-js", tag, "could not read text with scripts off; compare shots/no-js.png by eye");
  else add(visibleNoJs < jsOnText * 0.8 ? "FAIL" : "PASS", "no-js", tag, `${visibleNoJs} chars of visible text with scripts off vs ${jsOnText} with them on (${html.length} bytes of HTML)`);
  add("SKIP", "weight-parity", tag, "needs the owner's weight switch: run shots three times with --label light / medium / full, then tile (references/motion-runs.md)");
}

// ---------- run ----------
const browser = await launch();
const started = new Date().toISOString();
try {
  if (!/^https?:\/\/(127\.0\.0\.1|localhost|\[::1\]|[^/]*\.localhost)(:|\/|$)/.test(url)) console.error("note: this URL is not local. Test against a local or staging copy, never real accounts or data.");
  if (MODE === "motion") await motionPass(browser);
  else for (const s of SCHEMES) for (const n of vpNames) await checkViewport(browser, vp(n), s);
} finally { await browser.close(); }

// ---------- report ----------
const count = (s) => lines.filter((l) => l.status === s).length;
const axeNote = AXE_SRC ? "axe-core (from project)" : "axe not available";
const TIER = `plain Playwright script (qa-pass.mjs ${VERSION}, Playwright, Chromium); ${axeNote}`;
const verdict = count("FAIL") ? "FAIL" : "PASS";
const summary = `RESULT: ${verdict} (${count("PASS")} pass, ${count("FAIL")} fail, ${count("WARN")} warn, ${count("SKIP")} skipped) · TIER-RAN ${TIER}`;
const cant = "Not testable here: real screen readers, Safari and Firefox engines, real frame rates and touch feel, true browser zoom and OS text scaling, color perception, the live deployment. Each needs an owner-run check.";
const md = [
  `# Browser QA: ${MODE} ${url}`, "", `Run ${started} · viewports ${vpNames.join(", ")} · schemes ${SCHEMES.join(", ")}`, "",
  "| Status | Check | Where | Detail |", "|---|---|---|---|",
  ...lines.map((l) => `| ${l.status} | ${l.check} | ${l.vp} | ${l.detail.replace(/\|/g, "/")} |`), "",
  ...[...new Set(lines.filter((l) => l.status === "FAIL").map((l) => l.check))].map((c) => `- fix hint (${c}): ${FIND_HINT[c] || "see detail"}`), "",
  summary, "", cant, "",
].join("\n");
writeFileSync(join(OUT, "report.md"), md);
writeFileSync(join(OUT, "report.json"), JSON.stringify({ url, mode: MODE, started, tierRan: TIER, axe: !!AXE_SRC, verdict, counts: { pass: count("PASS"), fail: count("FAIL"), warn: count("WARN"), skip: count("SKIP") }, lines }, null, 2));
for (const l of lines) console.log(`${l.status.padEnd(4)} ${l.check}@${l.vp} - ${l.detail}`);
console.log("\n" + summary + "\nReport: " + join(OUT, "report.md"));
process.exit(count("FAIL") ? 1 : 0);
