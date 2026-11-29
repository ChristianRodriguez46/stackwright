# Checking a build against DESIGN.md, and before/after

Load this for `compare`, or when the owner asks "does the build match the design tokens". Ideas adapted from design-extract's verify step (MIT): compare measured computed styles with the tokens, flag drift.

## compare (before and after)

1. Before changing anything, capture a baseline: `node scripts/qa-pass.mjs <url> --mode shots --label before --out .studio/qa/before`
2. Make the change (a redesign, polish, refactor).
3. Capture again with the same viewports: `... --mode shots --label after --out .studio/qa/after`. The file names must match, so keep `--label` equal in both runs (use `--out` to separate): run both with `--label page`.
4. Diff: `node scripts/compare.mjs .studio/qa/before/shots .studio/qa/after/shots --out .studio/qa/compare --threshold 0.5`
5. Read the diff images (red = changed). Report per viewport: what changed, whether it was meant to, and any unintended shift (a moved header, a lost section). A polish pass should change little; a redesign changes a lot. Whether the change is better is visual-design `critique`, not yours.
6. Also re-run `check` after; a polish that adds a console error or a failing target is a regression and a Major finding.

If the page has live content (dates, rotating banners, ads), freeze or mock it, or the diff will be noise.

## Tokens vs the build

Read `DESIGN.md` (colors, type scale, spacing base, radii). List 5 to 10 probes: a selector and the token it should use. Run the probe script below, then compare. Values the page returns are measured facts; the table says which token each should equal.

```js
// save as .studio/qa/tokens.mjs ; run: node .studio/qa/tokens.mjs http://127.0.0.1:3000
import { chromium } from 'playwright';
const url = process.argv[2];
const probes = [ // selector, CSS property, expected value as the browser reports it (colors as rgb(r, g, b))
  ['body', 'color', 'rgb(17, 17, 17)'],
  ['h1', 'font-size', '48px'],
  ['button', 'border-radius', '8px'],
];
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1280, height: 800 } });
await p.goto(url);
let drift = 0;
for (const [sel, prop, want] of probes) {
  const got = await p.$eval(sel, (el, pr) => getComputedStyle(el)[pr.replace(/-([a-z])/g, (_, c) => c.toUpperCase())], prop).catch(() => 'not found');
  const ok = got === want; if (!ok) drift++;
  console.log(`${ok ? 'PASS' : 'FAIL'} ${sel} ${prop}: wanted ${want}, got ${got}`);
}
await b.close(); process.exit(drift ? 1 : 0);
```

Convert hex tokens to `rgb(...)` first (or OKLCH to sRGB with visual-design's color script). A FAIL is drift: the build uses a raw value instead of a token, or the wrong one. Fix is `ui-build`; whether the token itself is right is visual-design. Measure at 375 and 1280, and in dark mode if the design has one. Report as `[Minor · high · confirmed] h1 @1280 — font-size 44px, DESIGN.md type-scale says 48px → use the token`.

Skip anything that copies another brand's exact values; that is reference-study's lane with its own limits.
