# Template: browser game

**Pattern:** pure core + browser shell (functional core, imperative shell) with a fixed-timestep loop.
**Use for:** 2D games that run in the browser with no server: arcade, puzzle, sports. Runs on any static host.
**Proven on:** a top-down arcade sports game (Canvas 2D, Web Audio, `node --test`, Playwright, GitHub Actions).

## Layout

```
<game>/
  index.html            page shell: nav, game root, canvas, dialogs, live region
  style.css             design tokens first, then layout and components
  package.json          "type": "module"; scripts only, dev tools only
  jsconfig.json         type-checks JSDoc types with tsc
  src/core/             the rules; no DOM, no clocks, no Math.random
    constants.js        every tunable number, with units in the names
    types.js            JSDoc types
    vector.js           2D math
    random.js           seeded random (mulberry32) + ?seed= parsing
    collision.js        swept tests (no tunneling)
    <world>.js          bounds, geometry
    <entities>.js       player, opponents, objects
    <ai>.js             state machines, difficulty tiers as data
    rules.js            phases, rounds, outcomes, scoring
    game.js             stepGame(state, intent, rng): one fixed step
    settings.js         validation of saved data (never throws)
    ui-strings.js       every string the player sees
  src/browser/          thin shell around the core
    main.js             wiring; reads ?seed=, settings
    loop.js             requestAnimationFrame + fixed-step accumulator
    renderer.js         canvas, DPR, world to screen, interpolation
    layer.js            static background drawn once offscreen
    input.js            keyboard/mouse to one Intent per step
    touch-controls.js   on-screen stick and buttons
    audio.js            Web Audio, created on first user gesture
    storage.js          safe localStorage wrapper
    ui.js               screens, HUD, dialogs, focus, announcements
  tests/
    helpers/            seeded/sequence/counting rng, fake storage
    unit/               one file per core module
    integration/        scripted full rounds through stepGame
    stats/              seeded trials that keep difficulty tiers in order
    site/               links, no third-party requests, purity of core
    smoke.mjs           browser smoke script (Playwright): load, play, layouts
  docs/                 decisions.md, one doc per feature, learning/
  README.md  CHANGELOG.md  SETUP.md
```

## Data flow

```mermaid
flowchart TD
  K[Keyboard / mouse / touch] --> I[input.js: one Intent per step]
  R[requestAnimationFrame] --> L[loop.js: accumulator, fixed steps]
  I --> G
  L --> G[core/game.js stepGame]
  G --> P[physics + collisions]
  G --> A[AI]
  G --> U[rules + scoring]
  G --> E[events]
  E --> UI[ui.js: HUD, banners, announcements]
  E --> AU[audio.js]
  E --> ST[storage.js: settings, best scores]
  L --> RD[renderer.js: draw with interpolation]
```

## Rules that keep it fast and correct

- Contracts as code first: `constants.js`, `types.js`, stubs that throw. The manager writes `vector.js` and `random.js` before builders start.
- Slices: physics, then rules + AI (uses physics), in parallel with the browser shell (uses the contracts only). Do not run dependent slices in parallel.
- Every random choice uses the injected `rng`; every test is repeatable. Balance numbers live in `constants.js` and are checked by the stats tests.
- Draw players larger than their physics size on small screens (drawing only).
- `npm run verify` = `node --test` + `tsc` + `tests/smoke.mjs`. Builders, the reviewer and CI run it.

## Fixed-step loop (the heart of `loop.js`)

```js
const STEP = 1 / 120;              // seconds per physics step
let acc = 0, last = 0, raf = 0;
function frame(ts) {
  raf = 0;
  if (!last) last = ts;
  acc += Math.min(0.1, (ts - last) / 1000);   // clamp long pauses
  last = ts;
  while (acc >= STEP) { acc -= STEP; state = stepGame(state, input.read(), rng); }
  renderer.draw(state, acc / STEP);            // interpolation factor
  if (running()) raf = requestAnimationFrame(frame);
}
document.addEventListener('visibilitychange', () => { if (document.hidden) pause(); });
```

## Known failure modes (give this list to the reviewer)

- Focus stays on a clicked button (Pause, Mute) and eats Space or arrow keys.
- Sprites and the ball too small to see on a 375 px phone.
- Fast objects pass through thin ones between steps (needs swept tests).
- Difficulty untested: the AI is unbeatable or trivial (needs stats tests).
- A fixed site nav covers the HUD; site CSS resets break `<dialog>` centering.
- Tampered or corrupt localStorage (wrong types, `__proto__`, huge numbers) crashes or sticks.
- requestAnimationFrame keeps running while paused or on menus; no auto-pause on tab hide.
- Sound plays before a user gesture (blocked) or has no visual equivalent.
- Flashing faster than 3 times a second; no reduced-motion fallback.
- Sideways page scroll at 320 px.

## README: Architecture section

````markdown
## Architecture

Layout: browser game (pure core + browser shell, fixed-timestep loop).

```mermaid
flowchart LR
  Input --> Loop --> Core[Core rules] --> Renderer
  Core --> UI
  Core --> Storage[(localStorage)]
```
````

## Reusable parts

`src/core/vector.js`, `random.js`, `settings.js` (pattern), `src/browser/loop.js`, `storage.js`, `tests/helpers/*`, `package.json` scripts, `jsconfig.json`, a CI workflow that runs `npm run verify`, the docs layout.

## Changelog

- First public version.
