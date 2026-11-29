# Measuring: the tool ladder and how to read the output

Load for `measure`, or when a browser cannot reach a site. Report which rung actually ran (the RESULT block's TIER-RAN).

## Contents
1. The ladder
2. measure.mjs: running it
3. What the study table holds
4. Reading the numbers
5. Recordings and screenshots
6. Palette and contrast
7. Figma exports

## 1. The ladder
1. **`scripts/measure.mjs`** (ours): Playwright loads the page and reads computed styles. Best: real values, repeatable.
2. **`npx designlang <url>`** if the owner already has it: analysis output only (see `guardrails.md`). Ask before installing anything.
3. **WebFetch the HTML and CSS** and read values by hand: font sizes, spacing, radii, `transition` and `@keyframes` lines. Slower and incomplete (no computed values, no JS-set styles); mark the table `read by hand`.
4. **Ask the owner** for screenshots at 375 and 1280, or a screen recording. Then use the recording and palette scripts and mark type and spacing `estimated`.

If the browser cannot reach the site (a blocked network, a login wall, bot protection), go straight to rung 3 or 4. Do not try to get around a block or a login.

## 2. measure.mjs: running it
Needs Node 20+, Playwright and a browser. If Playwright is missing: `npm i -D playwright` in a scratch folder (not in a reference's folder) and `npx playwright install chromium`. Google Chrome is used when present. Same commands on macOS, Windows and Linux.
```
node scripts/measure.mjs <https-url | file.html> [--out .studio/study] [--name label]
     [--widths 1280,375] [--hover ".btn,.card"] [--wait 800]
```
It writes `<out>/<name>.json` (raw numbers) and `<out>/<name>.md` (the study table, one section per width). `--hover` lists selectors to hover once; it reports which properties change and the element's transition. Exit codes: 2 bad input, 3 no Playwright, 4 no browser, 5 nothing could be read.

Self-test on any machine: `node scripts/measure.mjs scripts/fixtures/sample.html --out /tmp/study-test`.

Keep `.studio/study/` out of the delivery zip and out of git; it holds other people's measurements.

## 3. What the study table holds
Type sizes used (by share of text), the median step between sizes and the nearest named ratio, body-to-largest ratio, families by share, weights, line-height and letter-spacing, spacing base unit with the fit and the steps used, radii, the first shadow layers (offset, blur, alpha), content max-width, background coverage (sampled on a grid while scrolling), text colors, transition and animation durations, easings, keyframe names, reduced-motion and dark-scheme rules, breakpoints from readable media queries, and hover changes.

## 4. Reading the numbers
- **Type scale:** read the list of sizes, not only the ratio. A page with 13, 16, 25, 40, 64 has a step near 1.6 at the top and about 1.25 at the bottom; say that. Fewer than five sizes is a restrained system.
- **Spacing base:** the fit is the share of padding, margin and gap values that are multiples of the base. 85% or more: the base is real. Less: say "no clear base".
- **Color coverage:** the share is by screen area sampled, not by element count. A 2% accent is a spark.
- **Motion:** group durations by purpose (hover, reveal, page). Many different curves usually means no system. `transition: all` is an "Avoid".
- **Breakpoints:** cross-origin stylesheets cannot be read; the table says how many. Missing breakpoints are an evidence gap, not "none".
- **One sample:** a single load at two widths. Note what was not seen: other pages, logged-in states, scroll-triggered motion that did not fire.

## 5. Recordings and screenshots
`scripts/recording.mjs` (Node + ffmpeg and ffprobe on PATH; macOS `brew install ffmpeg`, Windows `winget install ffmpeg`, Linux `apt install ffmpeg`):
```
node scripts/recording.mjs inventory <video>
node scripts/recording.mjs sheet  <video> --out .studio/study/frames        # 12 frames, one image
node scripts/recording.mjs scenes <video> --threshold 0.3                   # one tile per scene change
node scripts/recording.mjs tiles  <video> --start 3.5 --secs 2 --fps 10     # motion tile, cell = 100 ms
node scripts/recording.mjs frames <video> --at 1,4.5,9 --name orchard       # key frames for the palette
```
Motion duration from a tile: count the cells from the first changed cell to the last and multiply by the cell time (10 fps is 100 ms). Say `read from tile, about +-100 ms`. For a move under 300 ms use `--fps 30` for 33 ms cells. Open every image and look; do not describe a sheet you did not open.

## 6. Palette and contrast
Put key frames in their own folder named `<reference>-<n>.png`, then:
```
python3 -I scripts/sample_palette.py <folder>     # needs Pillow
node scripts/palette.mjs <folder>                  # only ffmpeg; same output shape
python3 -I scripts/colors.py "#f4f1fb:#0b0816"     # contrast for fg:bg pairs; --oklch <hex> converts
```
Output: dominant colors with share (base and surfaces) and saturated accents grouped by hue (accent, spark, glow). Check every text pair: 4.5:1 for body text, 3:1 for large text and UI. A reference whose text fails goes under "Avoid" with the ratio.

## 7. Figma exports
Exported PNG or PDF frames: treat as screenshots (palette script, look, estimate). If a Figma connection is available, `get_screenshot` gives a frame image, `get_variable_defs` gives the file's own variables (colors, type, spacing), and `get_metadata` or `get_motion_context` can show structure and prototype motion. Read them for measurements only; do not run the design-to-code workflow, since this skill produces principles, not code. Figma frames are someone's design: same guardrails.
