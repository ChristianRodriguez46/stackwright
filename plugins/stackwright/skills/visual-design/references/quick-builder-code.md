# Quick builder code

Working code for the quick builders (`quick-builders.md`). When a project uses a builder, copy the blocks it needs into the project as files with the names shown, then adapt them. Nothing here runs on its own: it is front-end code for the site being built, and it loads no third-party library.

## Display panel: `prefs.css`

Styles for the Display settings dialog. Theme it with the `--prefs-*` custom properties.

```css
/* Display preferences panel. Each page maps its own tokens onto these:
   --prefs-bg, --prefs-ink, --prefs-muted, --prefs-line, --prefs-accent,
   --prefs-accent-ink, --prefs-focus. Fallbacks keep it readable anywhere. */
.prefs-toggle {
  position: fixed; inset-block-end: 1rem; inset-inline-start: 1rem; z-index: 50;
  display: inline-flex; align-items: center; gap: .5em;
  min-block-size: 2.75rem; padding: 0 1em;
  border: 1px solid var(--prefs-line, #767676); border-radius: 999px;
  background: var(--prefs-bg, #fff); color: var(--prefs-ink, #111);
  font: inherit; font-size: .9375rem; cursor: pointer;
  box-shadow: 0 .25rem 1rem rgb(0 0 0 / .12);
}
.prefs-toggle--inline { position: static; box-shadow: none; }
.prefs-toggle svg { inline-size: 1.25em; block-size: 1.25em; flex: none; }
.prefs-toggle:focus-visible,
.prefs-panel :focus-visible { outline: 2px solid var(--prefs-focus, #1b4fd8); outline-offset: 3px; }

.prefs-panel {
  margin: 0; inset-block: 0; inset-inline-start: 0; inset-inline-end: auto;
  max-block-size: 100dvh; block-size: 100%;
  inline-size: min(22rem, 100vw); padding: 1.25rem 1.25rem 1.5rem;
  border: 0; border-inline-end: 1px solid var(--prefs-line, #767676);
  background: var(--prefs-bg, #fff); color: var(--prefs-ink, #111);
  font: inherit; overflow-y: auto;
}
.prefs-panel::backdrop { background: rgb(0 0 0 / .35); }
.prefs-panel h2 { font-size: 1.25rem; line-height: 1.2; margin: 0; }
.prefs-panel__head { display: flex; align-items: center; justify-content: space-between; gap: 1rem; margin-block-end: .5rem; }
.prefs-panel__intro { color: var(--prefs-muted, #555); font-size: .9375rem; margin: 0 0 1rem; max-inline-size: 40ch; }
.prefs-panel fieldset { border: 0; padding: 0; margin: 0 0 1.25rem; }
.prefs-panel legend { font-weight: 600; padding: 0; margin-block-end: .5rem; }
.prefs-panel .prefs-hint { color: var(--prefs-muted, #555); font-size: .875rem; margin: .375rem 0 0; }
.prefs-options { display: flex; flex-wrap: wrap; gap: .5rem; }
.prefs-options label {
  position: relative; display: inline-flex; align-items: center;
  min-block-size: 2.75rem; padding: 0 1em; border-radius: .5rem;
  border: 1px solid var(--prefs-line, #767676); cursor: pointer;
}
.prefs-options input { position: absolute; opacity: 0; inline-size: 1px; block-size: 1px; }
.prefs-options input:checked + span { font-weight: 600; }
.prefs-options label:has(input:checked) { background: var(--prefs-accent, #111); color: var(--prefs-accent-ink, #fff); border-color: var(--prefs-accent, #111); }
.prefs-options label:has(input:focus-visible) { outline: 2px solid var(--prefs-focus, #1b4fd8); outline-offset: 3px; }
.prefs-close, .prefs-reset {
  display: inline-flex; align-items: center; gap: .5em; min-block-size: 2.75rem; padding: 0 1em;
  border: 1px solid var(--prefs-line, #767676); border-radius: .5rem;
  background: transparent; color: inherit; font: inherit; cursor: pointer;
}
.prefs-close svg { inline-size: 1.25em; block-size: 1.25em; }

/* What the preferences change on any page */
:root[data-theme="light"] { color-scheme: light; }
:root[data-theme="dark"] { color-scheme: dark; }
:root[data-text="large"] { font-size: 112.5%; }
:root[data-links="underline"] a { text-decoration-line: underline; }
:root[data-motion="still"] *, :root[data-motion="still"] *::before, :root[data-motion="still"] *::after {
  animation-duration: .01ms !important; animation-iteration-count: 1 !important;
  transition-duration: .01ms !important; scroll-behavior: auto !important;
}

/* Slide-in done in CSS (@starting-style + allow-discrete); no JavaScript animation */
:root:not([data-motion="still"]) .prefs-panel {
  transition: translate 240ms cubic-bezier(.2, .8, .2, 1), opacity 240ms ease, overlay 240ms allow-discrete, display 240ms allow-discrete;
}
:root:not([data-motion="still"]) .prefs-panel[open] { translate: 0 0; opacity: 1; }
:root:not([data-motion="still"]) .prefs-panel:not([open]) { translate: -100% 0; opacity: 0; }
@starting-style { :root:not([data-motion="still"]) .prefs-panel[open] { translate: -100% 0; opacity: 0; } }

/* View transitions also stop at Still */
:root[data-motion="still"]::view-transition-group(*),
:root[data-motion="still"]::view-transition-old(*),
:root[data-motion="still"]::view-transition-new(*) { animation: none !important; }
```

## Display panel: `prefs.js`

Load it in the `<head>` (not deferred) so saved choices apply before first paint. It sets `data-motion`, `data-theme`, text size and link underlines on `<html>`, adds a Display button wherever the page has `[data-prefs-slot]`, and fires a `prefschange` event.

```js
/* Display preferences: motion, theme, text size, link underlines.
   Load in <head> without defer so the saved choices apply before first paint:
     <link rel="stylesheet" href="shared/prefs.css">
     <script src="shared/prefs.js"></script>
   Pages read one attribute, <html data-motion="full|medium|light|still">,
   and listen for the "prefschange" event on document to restart or still
   their animations. The page's default motion weight comes from
   <html data-motion-default="full|medium|light"> (Medium if absent).
   Put an empty element with data-prefs-slot in the navigation to place the
   Display button there; without one it floats in the lower-left corner. */
(function () {
  "use strict";
  var KEY = "display-prefs";
  var DEFAULTS = { motion: "auto", theme: "auto", text: "default", links: "default" };
  var root = document.documentElement;
  var reduce = window.matchMedia ? window.matchMedia("(prefers-reduced-motion: reduce)") : null;

  var GROUPS = [
    { key: "motion", legend: "Motion", hint: "Match my device follows your system setting for reduced motion.",
      options: [["auto", "Match my device"], ["full", "Full"], ["medium", "Medium"], ["light", "Light"], ["still", "Still"]] },
    { key: "theme", legend: "Theme",
      options: [["auto", "Match my device"], ["light", "Light"], ["dark", "Dark"]] },
    { key: "text", legend: "Text size",
      options: [["default", "Default"], ["large", "Large"]] },
    { key: "links", legend: "Links",
      options: [["default", "Default"], ["underline", "Always underline"]] }
  ];

  function read() {
    var saved = {};
    try { saved = JSON.parse(localStorage.getItem(KEY) || "{}") || {}; } catch (e) { saved = {}; }
    var prefs = {};
    for (var k in DEFAULTS) {
      var allowed = GROUPS.filter(function (g) { return g.key === k; })[0].options.map(function (o) { return o[0]; });
      prefs[k] = allowed.indexOf(saved[k]) !== -1 ? saved[k] : DEFAULTS[k];
    }
    return prefs;
  }

  function write(prefs) {
    try { localStorage.setItem(KEY, JSON.stringify(prefs)); } catch (e) { /* storage blocked: the choice lasts for this page view */ }
  }

  function effectiveMotion(prefs) {
    if (prefs.motion !== "auto") return prefs.motion;
    if (reduce && reduce.matches) return "still";
    var d = root.getAttribute("data-motion-default");
    return d === "full" || d === "light" ? d : "medium";
  }

  var current = read();

  function apply() {
    root.setAttribute("data-motion", effectiveMotion(current));
    if (current.theme === "auto") root.removeAttribute("data-theme"); else root.setAttribute("data-theme", current.theme);
    if (current.text === "large") root.setAttribute("data-text", "large"); else root.removeAttribute("data-text");
    if (current.links === "underline") root.setAttribute("data-links", "underline"); else root.removeAttribute("data-links");
    document.dispatchEvent(new CustomEvent("prefschange", { detail: { prefs: current, motion: root.getAttribute("data-motion") } }));
  }

  apply();
  if (reduce && reduce.addEventListener) reduce.addEventListener("change", apply);

  window.SitePrefs = {
    get: function () { return Object.assign({}, current); },
    motion: function () { return root.getAttribute("data-motion"); },
    set: function (key, value) { current[key] = value; write(current); apply(); }
  };

  var NS = "http://www.w3.org/2000/svg";
  function icon(paths) {
    var svg = document.createElementNS(NS, "svg");
    svg.setAttribute("viewBox", "0 0 24 24"); svg.setAttribute("fill", "none"); svg.setAttribute("stroke", "currentColor");
    svg.setAttribute("stroke-width", "2"); svg.setAttribute("stroke-linecap", "round"); svg.setAttribute("stroke-linejoin", "round");
    svg.setAttribute("aria-hidden", "true");
    paths.forEach(function (d) { var p = document.createElementNS(NS, "path"); p.setAttribute("d", d); svg.appendChild(p); });
    return svg;
  }
  /* Lucide (ISC): sliders-horizontal, x */
  var SLIDERS = ["M21 4h-7", "M10 4H3", "M21 12h-9", "M8 12H3", "M21 20h-5", "M12 20H3", "M14 2v4", "M8 10v4", "M16 18v4"];
  var CLOSE = ["M18 6 6 18", "m6 6 12 12"];

  function el(tag, attrs, text) {
    var n = document.createElement(tag);
    for (var a in attrs || {}) n.setAttribute(a, attrs[a]);
    if (text) n.textContent = text;
    return n;
  }

  function build() {
    var toggle = el("button", { type: "button", "class": "prefs-toggle", "aria-haspopup": "dialog", "aria-controls": "prefs-panel" });
    toggle.appendChild(icon(SLIDERS));
    toggle.appendChild(el("span", null, "Display"));

    var panel = el("dialog", { id: "prefs-panel", "class": "prefs-panel", "aria-labelledby": "prefs-title" });
    var head = el("div", { "class": "prefs-panel__head" });
    head.appendChild(el("h2", { id: "prefs-title" }, "Display settings"));
    var close = el("button", { type: "button", "class": "prefs-close" });
    close.appendChild(icon(CLOSE)); close.appendChild(el("span", null, "Close"));
    head.appendChild(close);
    panel.appendChild(head);
    panel.appendChild(el("p", { "class": "prefs-panel__intro" }, "Saved in this browser only. Changes apply right away."));

    GROUPS.forEach(function (g) {
      var fs = el("fieldset");
      fs.appendChild(el("legend", null, g.legend));
      var wrap = el("div", { "class": "prefs-options" });
      g.options.forEach(function (o) {
        var label = el("label");
        var input = el("input", { type: "radio", name: "prefs-" + g.key, value: o[0] });
        if (current[g.key] === o[0]) input.checked = true;
        input.addEventListener("change", function () { if (input.checked) window.SitePrefs.set(g.key, o[0]); });
        label.appendChild(input); label.appendChild(el("span", null, o[1]));
        wrap.appendChild(label);
      });
      fs.appendChild(wrap);
      if (g.hint) fs.appendChild(el("p", { "class": "prefs-hint" }, g.hint));
      panel.appendChild(fs);
    });

    var reset = el("button", { type: "button", "class": "prefs-reset" }, "Reset to defaults");
    reset.addEventListener("click", function () {
      current = Object.assign({}, DEFAULTS); write(current); apply();
      GROUPS.forEach(function (g) {
        panel.querySelectorAll('input[name="prefs-' + g.key + '"]').forEach(function (i) { i.checked = i.value === current[g.key]; });
      });
    });
    panel.appendChild(reset);

    toggle.addEventListener("click", function () {
      if (typeof panel.showModal === "function") { panel.showModal(); toggle.setAttribute("aria-expanded", "true"); }
    });
    close.addEventListener("click", function () { panel.close(); });
    panel.addEventListener("close", function () { toggle.setAttribute("aria-expanded", "false"); toggle.focus(); });
    panel.addEventListener("click", function (e) { if (e.target === panel) panel.close(); });
    toggle.setAttribute("aria-expanded", "false");

    var slot = document.querySelector("[data-prefs-slot]");
    if (slot) { toggle.classList.add("prefs-toggle--inline"); slot.appendChild(toggle); } else document.body.appendChild(toggle);
    document.body.appendChild(panel);
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", build); else build();
})();
```

## Horizon scene (Low sun, Field notes): `horizon-scene.js`

The canvas valley. Markup, tokens and motion weights are in the comment at the top.

```js
/* Horizon scene: layered ridges in atmospheric perspective, haze on each crest,
   dust at three depths, a low sun with a bloom, and fine grain. Canvas only draws
   pictures; all text stays in HTML.

   Markup:   <div class="band"><canvas id="sky" aria-hidden="true"></canvas></div>
   Tokens:   --glow, --spark, --ridge-1 ... --ridge-5 (far to near), light and dark values.
   Motion:   reads <html data-motion="still|light|medium|full"> (set by display-panel/prefs.js
             or by your own code) and listens for the "prefschange" event.
             Still: one designed frame. Light: drifts for 4 s then stops. Medium: dust drifts,
             ridges parallax on scroll. Full: adds pointer tilt and dust that parts around the pointer.
   Pauses off screen (IntersectionObserver) and in hidden tabs.
   Optional: anime.js eases the sun into place. Load it yourself, pinned, from the official
   source (for example https://cdn.jsdelivr.net/npm/animejs@3.2.2/lib/anime.min.js, MIT);
   without it the sun jumps to its resting place. Written against anime.js v3's API. */
(() => {
'use strict';
const $ = (s, r = document) => r.querySelector(s);
const el = (t) => document.createElement(t);
const root = document.documentElement, anim = window.anime;
const mqDark = matchMedia('(prefers-color-scheme: dark)');
/* ---------- Horizon canvas: five ridges, three depths of dust, a sun bloom and fine grain ---------- */
const cv = $('#sky'), cx = cv.getContext('2d'), band = $('.band');
const kx = document.createElement('canvas').getContext('2d', { willReadFrequently: true }); kx.canvas.width = kx.canvas.height = 1;
const probe = el('i'); probe.style.cssText = 'position:absolute;visibility:hidden'; document.body.append(probe);
const SUN_REST = 14, SETTLE_STEP = 2, SETTLE_MAX = 6;
let col = {}, W = 0, H = 0, dpr = 1, dust = [[], [], []], scrollY = 0, activeMs = 0, mode = root.dataset.motion || 'medium', inView = true, raf = 0, last = 0, pointer = null, visits = 0, awayFromTop = false;
const sun = { y: 0 }, aim = { x: 0, y: 0 }, tilt = { x: 0, y: 0 };
function tone(v) {
  probe.style.color = `var(${v})`; kx.clearRect(0, 0, 1, 1); kx.fillStyle = getComputedStyle(probe).color; kx.fillRect(0, 0, 1, 1);
  const d = kx.getImageData(0, 0, 1, 1).data; return `${d[0]},${d[1]},${d[2]}`;
}
function readColors() { col = { glow: tone('--glow'), spark: tone('--spark'), ridge: [1, 2, 3, 4, 5].map((i) => tone('--ridge-' + i)) }; }
const dark = () => (root.dataset.theme ? root.dataset.theme === 'dark' : mqDark.matches);
/* base and amp are fractions of the band height; par is scroll parallax, shift is pointer tilt in px, haze is the mist laid on each crest */
const RIDGES = [
  { base: .56, amp: .07, f: [1.2, 2.9, 5.8], ph: [.4, 1.9, 3.3], par: .02, shift: .8, haze: .34 },
  { base: .64, amp: .08, f: [1.4, 3.1, 6.2], ph: [2.2, .7, 4.1], par: .04, shift: 1.6, haze: .26 },
  { base: .73, amp: .09, f: [1.1, 2.7, 5.5], ph: [4.0, 2.5, .9], par: .07, shift: 2.6, haze: .18 },
  { base: .83, amp: .08, f: [.9, 2.3, 4.8], ph: [1.2, 3.4, 2.2], par: .10, shift: 3.8, haze: .10 },
  { base: .93, amp: .06, f: [.8, 2.0, 4.1], ph: [5.0, .3, 1.7], par: .13, shift: 5, haze: 0 }
];
/* dust at three depths: size, drift speed and opacity grow toward the viewer; each layer is drawn between two ridges */
const DEPTHS = [{ r: [.5, 1], v: [2, 4], a: [.18, .3], shift: 1, after: 1 }, { r: [.8, 1.5], v: [4, 8], a: [.25, .45], shift: 2.5, after: 2 }, { r: [1.4, 2.6], v: [8, 14], a: [.3, .55], shift: 4.5, after: 4 }];
const rng = (seed) => () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
const grain = (() => {
  const g = document.createElement('canvas'), n = 128; g.width = g.height = n;
  const gx = g.getContext('2d'), img = gx.createImageData(n, n), r = rng(11);
  for (let i = 0; i < img.data.length; i += 4) { img.data[i] = img.data[i + 1] = img.data[i + 2] = r() < .5 ? 0 : 255; img.data[i + 3] = Math.floor(r() * 14); }
  gx.putImageData(img, 0, 0); return cx.createPattern(g, 'repeat');
})();
function seedParticles() {
  const r = rng(7), base = mode === 'still' ? 190 : mode === 'full' ? 230 : 150;
  const n = Math.round(base * Math.min(1, Math.max(.45, W / 1100)));
  dust = [[], [], []];
  for (let i = 0; i < n; i++) {
    const q = r(), z = q < .5 ? 0 : q < .85 ? 1 : 2, D = DEPTHS[z], pick = ([a, b]) => a + r() * (b - a);
    dust[z].push({ fx: r(), fy: .1 + .85 * (1 - Math.pow(r(), 1.6)), v: pick(D.v), r: pick(D.r), a: pick(D.a), ph: r() * 6.28, d: 0, ox: 0, oy: 0 });
  }
}
function hillY(L, x) { const u = x / W * Math.PI * 2; return H * L.base - H * L.amp * (.55 * Math.sin(u * L.f[0] + L.ph[0]) + .3 * Math.sin(u * L.f[1] + L.ph[1]) + .15 * Math.sin(u * L.f[2] + L.ph[2])); }
function drawRidge(L, i, dx, dy, night) {
  cx.beginPath(); cx.moveTo(-14, H + 90);
  for (let x = -14; x <= W + 14; x += 6) cx.lineTo(x, hillY(L, x - dx) + dy);
  cx.lineTo(W + 14, H + 90); cx.closePath(); cx.fillStyle = `rgb(${col.ridge[i]})`; cx.fill();
  if (!L.haze) return;
  const top = H * (L.base - L.amp) + dy, mist = cx.createLinearGradient(0, top, 0, top + H * .3);
  mist.addColorStop(0, `rgba(${col.glow},${(L.haze * (night ? .7 : 1)).toFixed(2)})`); mist.addColorStop(1, `rgba(${col.glow},0)`);
  cx.fillStyle = mist; cx.fill();
}
function drawDust(z, dx, moving, night, t) {
  const D = DEPTHS[z], al = night ? .8 : .9;
  dust[z].forEach((p) => {
    const x = (((p.fx * W + p.d + p.ox) % W) + W) % W + dx, y = p.fy * H + p.oy + (moving || mode === 'light' ? Math.sin(t / 5000 + p.ph) * (1.5 + z * 1.5) : 0);
    if (z === 2) { cx.fillStyle = `rgba(${col.spark},${(p.a * al * .22).toFixed(2)})`; cx.beginPath(); cx.arc(x, y, p.r * 2.6, 0, 6.2832); cx.fill(); }
    cx.fillStyle = `rgba(${col.spark},${(p.a * al).toFixed(2)})`; cx.beginPath(); cx.arc(x, y, p.r, 0, 6.2832); cx.fill();
  });
}
function draw() {
  if (!W) return;
  const night = dark(), moving = mode === 'medium' || mode === 'full', tiltOn = mode === 'full', sc = Math.min(scrollY, 500), t = performance.now();
  cx.setTransform(dpr, 0, 0, dpr, 0, 0); cx.globalCompositeOperation = 'source-over'; cx.clearRect(0, 0, W, H);
  const sky = cx.createLinearGradient(0, 0, 0, H * .85);
  sky.addColorStop(0, `rgba(${col.glow},0)`); sky.addColorStop(1, `rgba(${col.glow},${night ? .85 : .6})`);
  cx.fillStyle = sky; cx.fillRect(0, 0, W, H);
  const sr = Math.max(20, Math.min(46, W * .035, H * .14)), sx = W * .70 - (tiltOn ? tilt.x * 1.5 : 0), sy = H * .44 + sun.y - (tiltOn ? tilt.y : 0);
  const rb = Math.min(sr * 9, sy * .96), bloom = cx.createRadialGradient(sx, sy, sr, sx, sy, rb);
  bloom.addColorStop(0, `rgba(${col.glow},${night ? .55 : .5})`); bloom.addColorStop(.4, `rgba(${col.glow},${night ? .2 : .18})`); bloom.addColorStop(1, `rgba(${col.glow},0)`);
  cx.fillStyle = bloom; cx.fillRect(sx - rb, sy - rb, rb * 2, rb * 2);
  const halo = cx.createRadialGradient(sx, sy, sr * .6, sx, sy, sr * 3);
  halo.addColorStop(0, `rgba(${col.glow},${night ? .8 : .85})`); halo.addColorStop(1, `rgba(${col.glow},0)`);
  cx.fillStyle = halo; cx.fillRect(sx - sr * 3, sy - sr * 3, sr * 6, sr * 6);
  cx.fillStyle = `rgba(${col.spark},.28)`; cx.beginPath(); cx.arc(sx, sy, sr * 1.18, 0, 6.2832); cx.fill();
  cx.fillStyle = `rgb(${col.spark})`; cx.beginPath(); cx.arc(sx, sy, sr, 0, 6.2832); cx.fill();
  RIDGES.forEach((L, i) => {
    drawRidge(L, i, tiltOn ? tilt.x * L.shift : 0, (moving ? sc * L.par : 0) + (tiltOn ? tilt.y * L.shift * .5 : 0), night);
    DEPTHS.forEach((D, z) => { if (D.after === i) drawDust(z, tiltOn ? tilt.x * D.shift : 0, moving, night, t); });
  });
  cx.globalCompositeOperation = 'source-atop'; cx.fillStyle = grain; cx.fillRect(0, 0, W, H); cx.globalCompositeOperation = 'source-over';
}
function step(dt) {
  const s = dt / 1000, full = mode === 'full';
  tilt.x += ((full ? aim.x : 0) - tilt.x) * .06; tilt.y += ((full ? aim.y : 0) - tilt.y) * .06;
  dust.forEach((layer) => layer.forEach((p) => {
    p.d += p.v * s;
    if (full && pointer) {
      const x = (((p.fx * W + p.d + p.ox) % W) + W) % W, y = p.fy * H + p.oy, dx = x - pointer.x, dy = y - pointer.y, dist = Math.hypot(dx, dy);
      if (dist < 110 && dist > .1) { const f = (110 - dist) / 110 * 2.2; p.ox += dx / dist * f; p.oy += dy / dist * f; }
    }
    p.ox *= .96; p.oy *= .96;
  }));
}
const wantRun = () => inView && !document.hidden && (mode === 'medium' || mode === 'full' || (mode === 'light' && activeMs < 4000));
function tick(now) {
  const dt = Math.min(now - last, 50); last = now; step(dt); draw();
  if (mode === 'light') { activeMs += dt; if (activeMs >= 4000) { raf = 0; return; } }
  raf = requestAnimationFrame(tick);
}
function sync() {
  if (wantRun()) { if (!raf) { last = performance.now(); raf = requestAnimationFrame(tick); } }
  else { if (raf) cancelAnimationFrame(raf); raf = 0; draw(); }
}
function resize() {
  const r = band.getBoundingClientRect(); dpr = Math.min(window.devicePixelRatio || 1, 2);
  W = Math.round(r.width); H = Math.round(r.height); cv.width = W * dpr; cv.height = H * dpr; seedParticles(); draw();
}
const reportSun = () => { band.dataset.sunOffset = sun.y.toFixed(1); };
function moveSun(to, ms) {
  if (anim) anim.remove(sun);
  if (anim && ms && (mode === 'medium' || mode === 'full')) anim({ targets: sun, y: to, duration: ms, easing: 'easeInOutSine', update: reportSun, complete: reportSun });
  else { sun.y = to; reportSun(); }
}
function playSun() { visits = 0; sun.y = 0; moveSun(SUN_REST, 6000); }
/* Full only: each return to the top lets the sun sink a little further, a few pixels in all */
function settleSun() {
  if (mode !== 'full') return;
  visits += 1; moveSun(SUN_REST + Math.min(visits * SETTLE_STEP, SETTLE_MAX), 1800);
}
new ResizeObserver(resize).observe(band);
new IntersectionObserver((e) => { inView = e[0].isIntersecting; sync(); }).observe(band);
document.addEventListener('visibilitychange', sync);
addEventListener('scroll', () => {
  scrollY = window.scrollY;
  if (scrollY > innerHeight * .5) awayFromTop = true;
  else if (scrollY < 8 && awayFromTop) { awayFromTop = false; settleSun(); }
}, { passive: true });
addEventListener('pointermove', (e) => { aim.x = e.clientX / innerWidth * 2 - 1; aim.y = e.clientY / innerHeight * 2 - 1; });
root.addEventListener('pointerleave', () => { aim.x = aim.y = 0; });
band.addEventListener('pointermove', (e) => { const r = band.getBoundingClientRect(); pointer = { x: e.clientX - r.left, y: e.clientY - r.top }; });
band.addEventListener('pointerleave', () => { pointer = null; });

/* ---------- Display panel (shared/prefs.js): motion level and theme arrive as html attributes ---------- */
function setMode(m) {
  mode = m; activeMs = 0; tilt.x = tilt.y = 0; seedParticles(); playSun();
  sync();
}
document.addEventListener('prefschange', () => {
  readColors(); const m = root.dataset.motion || 'medium';
  if (m !== mode) setMode(m); else draw();
});
mqDark.addEventListener('change', () => { readColors(); draw(); });
readColors(); resize(); setMode(mode);
if (document.fonts && document.fonts.ready) document.fonts.ready.then(resize);
})();
```

## Bounce hero (Playfield, Compile): `bounce-hero.js`

The ball on a perspective floor, bouncing off the heading's letters and the buttons. Load as a module. The markup and the CSS it expects are in the comment at the top.

```js
/* Bounce hero: a shaded ball with a contact shadow on a faint perspective floor,
   fixed-step physics at 120 Hz, bouncing off the real letters of the heading and the
   action buttons. Letters kick and settle with a CSS spring; buttons pulse a 1px ring.
   Full motion adds a paddle (pointer or arrow keys) and a hit counter.

   Markup (inside the hero section):
     <section id="hero" aria-label="Introduction">
       <canvas id="floor" aria-hidden="true"></canvas>
       <h1><span class="visually-hidden">Your Name</span>
           <span aria-hidden="true"><span class="l">Y</span><span class="l">o</span>...</span></h1>
       <div id="actions"><a href="...">...</a></div>
       <p>Hits <span id="hits">0</span></p>
       <button type="button" id="serve"><span id="serve-label">Serve</span></button>
       <canvas id="ball" aria-hidden="true"></canvas>
     </section>
   Tokens: --spark (ball), --accent (paddle, floor ring), --border (grid), --shade (shadow), --spring.
   CSS the script expects:
     .l { display: inline-block; transform-origin: 50% 80%; }
     :root:is([data-motion="medium"],[data-motion="full"]) .l { transition: rotate 650ms var(--spring), translate 650ms var(--spring); }
     :root:is([data-motion="medium"],[data-motion="full"]) .l.kick { rotate: var(--kick-r); translate: 0 -.035em; transition-duration: 70ms; }
     @keyframes thud { from { box-shadow: 0 0 0 1px var(--spark) } to { box-shadow: 0 0 0 1px transparent } }
     :root:not([data-motion="still"]) .thud { animation: thud 260ms ease-out; }
   Still motion: the ball rests against the last letter as a designed still; nothing runs.
   Pauses off screen and in hidden tabs. No libraries needed. */
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const root = document.documentElement;
const mqDark = matchMedia('(prefers-color-scheme: dark)'), mqStill = matchMedia('(prefers-reduced-motion: reduce)');
const clamp = (v, lo, hi) => Math.max(lo, Math.min(hi, v));
const el = (tag, props = {}, ...kids) => {
  const n = document.createElement(tag);
  for (const [k, v] of Object.entries(props)) { if (v === false || v == null) continue; if (k === 'class') n.className = v; else n.setAttribute(k, v === true ? '' : v); }
  n.append(...kids); return n;
};

/* ---------- hero: a ball on a perspective floor, fixed-step physics at 120 Hz ---------- */
const hero = $('#hero'), floorCv = $('#floor'), ballCv = $('#ball'), fctx = floorCv.getContext('2d'), ctx = ballCv.getContext('2d');
const serveBtn = $('#serve'), serveLabel = $('#serve-label'), hitsEl = $('#hits');
const letters = $$('.l', hero), actionEls = $$('#actions a', hero);
const STEP = 1 / 120, GRAVITY = 2600;
const motion = () => root.dataset.motion || (mqStill.matches ? 'still' : 'medium');
const still = () => motion() === 'still', rich = () => motion() === 'medium' || motion() === 'full';
const G = { state: 'idle', t: 0, acc: 0, last: 0, raf: 0, vis: true, tabVis: true, W: 0, H: 0, dpr: 1, R: 9, speed: 500, hits: 0, auto: false,
  imp: { t: -1e9, a: 0 }, rects: [], c: null, ball: { x: 0, y: 0, z: 0, vx: 0, vy: 0, vz: 0 }, rest: { x: 0, y: 0 }, pose: { x: 0, y: 0 },
  paddle: { x: 0, w: 96, h: 10, y: 0 }, trail: [], from: null };

const probe = el('span', { 'aria-hidden': 'true', style: 'display:none' }); hero.append(probe);
const rgbOf = v => { probe.style.color = v; return getComputedStyle(probe).color.match(/[\d.]+/g).slice(0, 3).map(Number); };   /* resolves light-dark() for the canvas */
const rgba = (c, a = 1) => `rgba(${c[0]},${c[1]},${c[2]},${a})`;
const mix = (a, b, t) => a.map((v, i) => Math.round(v + (b[i] - v) * t));
const depth = y => .88 + .24 * clamp(y / (G.H || 1), 0, 1);       /* farther up the floor reads smaller */

function readColors() {
  const c = n => rgbOf(`var(${n})`);
  G.c = { spark: c('--spark'), accent: c('--accent'), border: c('--border'), shade: c('--shade') };
  drawFloor(); draw();
}
function measure() {
  const hb = hero.getBoundingClientRect();
  G.W = hb.width; G.H = hb.height; G.dpr = Math.min(devicePixelRatio || 1, 2);
  for (const c of [floorCv, ballCv]) { c.width = Math.round(G.W * G.dpr); c.height = Math.round(G.H * G.dpr); }
  G.R = clamp(G.W * 0.0095 + 4, 10, 16); G.speed = clamp(G.W * 0.5, 360, 620);
  const rel = (n, inset, kind) => {          /* letter boxes are inset so the ball can thread the gaps; buttons use the full box */
    const b = n.getBoundingClientRect(), ix = inset ? b.width * .12 : 0, iy = inset ? b.height * .08 : 0;
    return { l: b.left - hb.left + ix, t: b.top - hb.top + iy, r: b.right - hb.left - ix, b: b.bottom - hb.top - iy, el: n, kind, cool: -1e9 };
  };
  G.rects = [...letters.map(n => rel(n, true, 'letter')), ...actionEls.map(n => rel(n, false, 'btn'))];
  const z = G.rects[letters.length - 1];
  G.pose = { x: z.r + G.R + 5, y: (z.t + z.b) / 2 };           /* designed still: the ball rests against the last letter */
  const sb = serveBtn.getBoundingClientRect();
  const sx = sb.width ? sb.left - hb.left : G.W - 40, sy = sb.width ? sb.top - hb.top + sb.height / 2 : G.H - 40;
  G.rest = { x: Math.max(G.R + 12, sx - G.R - 16), y: Math.min(sy, G.H - G.R - 4) };
  G.paddle.y = G.H - 34;
  if (!G.paddle.set) { G.paddle.x = (G.W - G.paddle.w) / 2; G.paddle.set = true; }
  if (G.state === 'idle') Object.assign(G.ball, still() ? G.pose : G.rest, { vx: 0, vy: 0, z: 0, vz: 0 });
  else { G.ball.x = clamp(G.ball.x, G.R, G.W - G.R); G.ball.y = clamp(G.ball.y, G.R, G.H - G.R); }
  drawFloor(); draw();
}
function drawFloor() {                      /* faint perspective grid and one court ring, drawn once per size or theme change */
  const c = G.c, d = G.dpr, W = G.W, H = G.H;
  if (!c) return;
  fctx.setTransform(d, 0, 0, d, 0, 0); fctx.clearRect(0, 0, W, H);
  const vx = W / 2, vy = -H * .55, k = (H - vy);
  fctx.lineWidth = 1; fctx.strokeStyle = rgba(c.border, .16);
  fctx.beginPath();
  for (let i = -9; i <= 9; i++) { const bx = vx + i * W / 9; fctx.moveTo(vx + (bx - vx) * (0 - vy) / k, 0); fctx.lineTo(bx, H); }      /* lines meeting at the vanishing point */
  for (let n = 1; n <= 10; n++) { const y = H * (n / 10) ** 1.8; fctx.moveTo(0, y); fctx.lineTo(W, y); }                          /* rows that widen toward the viewer */
  fctx.stroke();
  fctx.strokeStyle = rgba(c.accent, .3); fctx.lineWidth = 3;                                                                        /* the ring on the floor */
  const rx = Math.min(W * .14, 190), cy = H * .6;
  fctx.beginPath(); fctx.ellipse(W * (W > H ? .74 : .5), cy, rx, rx * .3, 0, 0, 7); fctx.stroke();
}
function wall(a) { G.imp = { t: G.t, a }; if (rich()) G.ball.vz = Math.max(G.ball.vz, 150); }
function bounce(b, r, R, e) {              /* circle against box; true on contact */
  const cx = clamp(b.x, r.l, r.r), cy = clamp(b.y, r.t, r.b);
  let dx = b.x - cx, dy = b.y - cy, d2 = dx * dx + dy * dy, nx, ny, pen;
  if (d2 >= R * R) return false;
  if (d2 === 0) {                           /* centre inside the box: leave by the nearest face */
    const m = [[b.x - r.l, -1, 0], [r.r - b.x, 1, 0], [b.y - r.t, 0, -1], [r.b - b.y, 0, 1]].sort((p, q) => p[0] - q[0])[0];
    nx = m[1]; ny = m[2]; pen = m[0] + R;
  } else { const d = Math.sqrt(d2); nx = dx / d; ny = dy / d; pen = R - d; }
  b.x += nx * pen; b.y += ny * pen;
  const vn = b.vx * nx + b.vy * ny;
  if (vn < 0) { b.vx -= (1 + e) * vn * nx; b.vy -= (1 + e) * vn * ny; }
  const w = (Math.random() - .5) * .14, c = Math.cos(w), sn = Math.sin(w);
  const x = b.vx * c - b.vy * sn; b.vy = b.vx * sn + b.vy * c; b.vx = x;
  G.imp = { t: G.t, a: Math.atan2(ny, nx) };
  return true;
}
function onHit(r) {
  if (G.t - r.cool < 220) return;
  r.cool = G.t;
  if (motion() === 'full') hitsEl.textContent = ++G.hits;
  if (rich()) G.ball.vz = Math.max(G.ball.vz, 300 + Math.random() * 60);        /* the hit kicks the ball up off the floor */
  const n = r.el;
  if (r.kind === 'btn') {                   /* buttons never move: a 1px ring pulses (CSS animation, restarted here) */
    n.classList.remove('thud'); void n.offsetWidth; n.classList.add('thud');
    return;
  }
  if (!rich()) return;                      /* the letter kicks, then a CSS spring settles it */
  n.style.setProperty('--kick-r', `${(Math.random() < .5 ? -1 : 1) * (3 + Math.random() * 3)}deg`);
  n.classList.add('kick'); setTimeout(() => n.classList.remove('kick'), 70);
}
function step() {
  const b = G.ball, R = G.R, settle = G.state === 'settle', e = settle ? .8 : 1;
  if (settle) { const f = Math.exp(-2.4 * STEP); b.vx *= f; b.vy *= f; }
  b.x += b.vx * STEP; b.y += b.vy * STEP;
  if (b.x < R) { b.x = R; b.vx = Math.abs(b.vx) * e; wall(0); } else if (b.x > G.W - R) { b.x = G.W - R; b.vx = -Math.abs(b.vx) * e; wall(Math.PI); }
  if (b.y < R) { b.y = R; b.vy = Math.abs(b.vy) * e; wall(Math.PI / 2); } else if (b.y > G.H - R) { b.y = G.H - R; b.vy = -Math.abs(b.vy) * e; wall(-Math.PI / 2); }
  b.z += b.vz * STEP; b.vz -= GRAVITY * STEP;                        /* height above the floor; the shadow stays on the floor */
  if (b.z <= 0) { b.z = 0; b.vz = b.vz < -90 ? -b.vz * .38 : 0; }
  for (const r of G.rects) if (bounce(b, r, R, e)) onHit(r);
  const p = G.paddle;
  if (!settle && motion() === 'full' && b.vy > 0 && b.y + R >= p.y && b.y + R <= p.y + p.h + 8 && b.x >= p.x - R && b.x <= p.x + p.w + R) {
    const a = clamp((b.x - p.x - p.w / 2) / (p.w / 2 + R), -1, 1) * Math.PI / 3;
    b.vx = Math.sin(a) * G.speed; b.vy = -Math.cos(a) * G.speed; b.y = p.y - R; G.imp = { t: G.t, a: Math.PI / 2 }; b.vz = Math.max(b.vz, 260);
  }
  if (!settle) {                            /* constant speed, never a flat horizontal rally */
    if (Math.abs(b.vy) < G.speed * .2) b.vy = (b.vy < 0 ? -1 : 1) * G.speed * .2;
    const k = G.speed / Math.hypot(b.vx, b.vy); b.vx *= k; b.vy *= k;
  }
}
function advance() {
  const b = G.ball, runFor = G.auto ? 5000 : motion() === 'full' ? 15000 : 8000;
  if (G.state === 'play' && G.t - G.start > runFor) toSettle();
  else if (G.state === 'settle' && (G.t - G.sStart > 3000 || (G.t - G.sStart > 500 && Math.hypot(b.vx, b.vy) < 40 && b.z < 1))) {
    G.state = 'rest'; G.rStart = G.t; G.from = { x: b.x, y: b.y }; b.vx = b.vy = b.vz = 0; b.z = 0; syncBtn();
  } else if (G.state === 'rest') {
    const u = clamp((G.t - G.rStart) / 380, 0, 1), k = 1 - (1 - u) ** 3;
    b.x = G.from.x + (G.rest.x - G.from.x) * k; b.y = G.from.y + (G.rest.y - G.from.y) * k;
    if (u === 1) { G.state = 'idle'; syncBtn(); }
  }
}
function toSettle() { G.state = 'settle'; G.sStart = G.t; G.trail.length = 0; syncBtn(); }

function drawBall(x, y, z, ang, sa, sb, alpha) {       /* shaded sphere, specular highlight, soft contact shadow that follows height */
  const c = G.c, s = depth(y), r = G.R * s, lift = clamp(1 - z / (r * 7), .3, 1);
  ctx.save(); ctx.globalAlpha = alpha;
  ctx.translate(x, y + r * .8); ctx.scale(1, .36);                      /* shadow: an ellipse on the floor, smaller and fainter as the ball rises */
  const sh = ctx.createRadialGradient(0, 0, 0, 0, 0, r * 1.15 * lift);
  sh.addColorStop(0, rgba(c.shade, .42 * lift)); sh.addColorStop(.55, rgba(c.shade, .2 * lift)); sh.addColorStop(1, rgba(c.shade, 0));
  ctx.fillStyle = sh; ctx.beginPath(); ctx.arc(0, 0, r * 1.15 * lift, 0, 7); ctx.fill(); ctx.restore();
  ctx.save(); ctx.globalAlpha = alpha; ctx.translate(x, y - z); ctx.rotate(ang); ctx.scale(sa, sb); ctx.rotate(-ang);    /* squash and stretch along the impact axis */
  const g = ctx.createRadialGradient(-r * .35, -r * .4, r * .06, 0, 0, r * 1.05);
  g.addColorStop(0, rgba(mix(c.spark, [255, 255, 255], .7))); g.addColorStop(.3, rgba(mix(c.spark, [255, 255, 255], .2)));
  g.addColorStop(.62, rgba(c.spark)); g.addColorStop(1, rgba(mix(c.spark, [0, 0, 0], .52)));
  ctx.fillStyle = g; ctx.beginPath(); ctx.arc(0, 0, r, 0, 7); ctx.fill();
  ctx.clip();
  const bounceLight = ctx.createRadialGradient(r * .45, r * .55, 0, r * .45, r * .55, r * .7);                      /* light bounced up from the floor */
  bounceLight.addColorStop(0, rgba(mix(c.accent, [255, 255, 255], .3), .3)); bounceLight.addColorStop(1, rgba(c.accent, 0));
  ctx.fillStyle = bounceLight; ctx.fillRect(-r, -r, r * 2, r * 2);
  const hl = ctx.createRadialGradient(-r * .38, -r * .44, 0, -r * .38, -r * .44, r * .3);
  hl.addColorStop(0, 'rgba(255,255,255,.95)'); hl.addColorStop(1, 'rgba(255,255,255,0)');
  ctx.fillStyle = hl; ctx.fillRect(-r, -r, r * 2, r * 2);
  ctx.restore();
}
function draw() {
  const c = G.c, b = G.ball, d = G.dpr;
  if (!c) return;
  ctx.setTransform(d, 0, 0, d, 0, 0); ctx.clearRect(0, 0, G.W, G.H);
  const full = motion() === 'full', playing = G.state === 'play';
  if (full && playing) {
    G.trail.forEach((p, i) => { const u = (i + 1) / G.trail.length; ctx.fillStyle = rgba(c.spark, u * .22); ctx.beginPath(); ctx.arc(p.x, p.y - p.z, G.R * depth(p.y) * (.4 + .5 * u), 0, 7); ctx.fill(); });   /* short motion trail */
    const p = G.paddle; ctx.fillStyle = rgba(c.shade, .3); ctx.beginPath(); ctx.roundRect(p.x + 3, p.y + 8, p.w, p.h, 5); ctx.fill();
    ctx.fillStyle = rgba(c.accent); ctx.beginPath(); ctx.roundRect(p.x, p.y, p.w, p.h, 5); ctx.fill();
    ctx.fillStyle = rgba(mix(c.accent, [0, 0, 0], .35)); ctx.fillRect(p.x + 2, p.y + p.h - 2, p.w - 4, 4);
  }
  let ang = 0, sa = 1, sb = 1;
  if (rich()) {
    const k = Math.exp(-(G.t - G.imp.t) / 70);
    if (k > .05) { ang = G.imp.a; sa = 1 - .26 * k; sb = 1 + .16 * k; }
    else if (full && playing) { ang = Math.atan2(b.vy, b.vx); sa = 1.16; sb = .95; }
  }
  drawBall(b.x, b.y, b.z, ang, sa, sb, 1);
}
const canRun = () => G.vis && G.tabVis && !still();
function frame(ts) {
  G.raf = 0; if (!canRun()) return;
  if (!G.last) G.last = ts;
  G.acc += Math.min(.1, (ts - G.last) / 1000); G.last = ts;       /* same physics at any refresh rate */
  while (G.acc >= STEP) { G.acc -= STEP; G.t += STEP * 1000; if (G.state === 'play' || G.state === 'settle') step(); advance(); }
  if (G.state === 'play') { G.trail.push({ x: G.ball.x, y: G.ball.y, z: G.ball.z }); if (G.trail.length > 12) G.trail.shift(); }
  draw(); schedule();
}
function schedule() { if (!G.raf && G.state !== 'idle' && canRun()) G.raf = requestAnimationFrame(frame); }
function resume() { G.last = 0; G.acc = 0; schedule(); }
function syncBtn() {
  serveLabel.textContent = G.state === 'play' ? 'Stop' : 'Serve';
  if (['settle', 'rest'].includes(G.state)) serveBtn.setAttribute('aria-disabled', 'true'); else serveBtn.removeAttribute('aria-disabled');
}
function serve(auto = false) {
  if (still()) return;
  if (G.state === 'play') { if (!auto) toSettle(); return; }          /* the same control stops play */
  if (G.state !== 'idle') return;
  const a = Math.PI * (1.2 + Math.random() * .2);
  Object.assign(G.ball, { vx: Math.cos(a) * G.speed, vy: Math.sin(a) * G.speed });
  G.state = 'play'; G.auto = auto; G.start = G.t; G.hits = 0; hitsEl.textContent = '0'; G.trail.length = 0;
  syncBtn(); resume();
}
serveBtn.addEventListener('click', () => serve());
hero.addEventListener('click', e => { if (e.target === hero || e.target.id === 'top') serve(); });      /* click or tap on open floor */
hero.addEventListener('keydown', e => {
  if (e.target === hero && (e.key === ' ' || e.key === 'Enter')) { e.preventDefault(); serve(); }
  if (motion() === 'full' && ['ArrowLeft', 'ArrowRight'].includes(e.key)) { e.preventDefault(); G.paddle.x = clamp(G.paddle.x + (e.key === 'ArrowLeft' ? -48 : 48), 0, G.W - G.paddle.w); }
});
hero.addEventListener('pointermove', e => { if (motion() === 'full') G.paddle.x = clamp(e.clientX - hero.getBoundingClientRect().left - G.paddle.w / 2, 0, G.W - G.paddle.w); });
new IntersectionObserver(([e]) => { G.vis = e.isIntersecting; resume(); }).observe(hero);
document.addEventListener('visibilitychange', () => { G.tabVis = !document.hidden; resume(); });
new ResizeObserver(measure).observe(hero);
document.fonts.ready.then(measure);

/* the Display panel (shared/prefs.js) sets data-motion and fires "prefschange" */
let lastMotion = null;
function applyMotion() {
  const m = motion(), full = m === 'full';
  letters.forEach(l => l.classList.remove('kick'));
  if (full) { hero.setAttribute('tabindex', '0'); hero.setAttribute('role', 'group'); hero.setAttribute('aria-label', 'Introduction. Space or Enter serves the ball; arrow keys move the paddle.'); }
  else { hero.removeAttribute('tabindex'); hero.removeAttribute('role'); hero.setAttribute('aria-label', 'Introduction'); }
  if (still()) { G.state = 'idle'; G.trail.length = 0; if (G.raf) { cancelAnimationFrame(G.raf); G.raf = 0; } }
  syncBtn(); readColors(); measure();
  if (m !== lastMotion && rich() && lastMotion !== null) setTimeout(() => serve(true), 150);
  lastMotion = m;
}
document.addEventListener('prefschange', applyMotion);
mqDark.addEventListener('change', readColors);
applyMotion();
setTimeout(() => { if (rich()) serve(true); }, 600);     /* Medium and Full serve once by themselves, for five seconds */
```
