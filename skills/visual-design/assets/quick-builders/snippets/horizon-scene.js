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
