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
