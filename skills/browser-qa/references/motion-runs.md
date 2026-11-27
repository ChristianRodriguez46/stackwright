# Running the motion QA (`motion <url>`)

Load this for `motion`. The checks are defined in motion-design's `references/motion-qa.md` (the plugin's house rules); this file only says how to run each one. Do not redefine them. If that file is not present, tell the owner and use the table below as the minimum.

`<skills>` in the commands below is the folder that holds this skill's own folder. When the skills are installed together (the dev-studio plugin), reference-study and motion-design sit beside browser-qa, so from this skill's folder `<skills>` is `..`. If a sibling skill is not there (browser-qa installed on its own), skip that row, report it as SKIP with the reason, and name the skill that provides the script.

## One command first

```
node scripts/qa-pass.mjs <url> --mode motion --out .studio/qa/motion [--trigger "<selector>"] [--css-budget 30 --js-budget 20]
```
It records a video of load and scroll, then runs the items marked "script". Everything else is below.

| Check (from motion-qa.md) | How it runs | Notes |
|---|---|---|
| Choreography | Script records `video/load-and-scroll.webm`. Make a contact sheet: `node <skills>/reference-study/scripts/recording.mjs sheet <video> --out .studio/qa/motion/sheet`; for a fine look use its `tiles --start <s>`. Compare with the motion spec table | Needs ffmpeg. The sheet is evidence for review by motion-design; the script does not judge it |
| Reduced motion | Script (in `check`): two screenshots 1 s apart must match. Then confirm by eye that a designed reduced form exists (opacity and color cues kept) | `playwright-cli set-reduced-motion reduce` for exploration |
| Weight parity | Manual: take the same view at each weight with the owner's switch (class, query or build flag): `node scripts/qa-pass.mjs "<url>?weight=light" --mode shots --viewports mobile,desktop --label light`, then medium, full. Tile: `ffmpeg -i light.png -i medium.png -i full.png -filter_complex "[0]scale=-1:900[a];[1]scale=-1:900[b];[2]scale=-1:900[c];[a][b][c]hstack=inputs=3" parity.png` | All three should read as one design. Judging that is visual-design; you supply the sheet |
| Budgets | Script: gzip size of own-origin CSS and JS responses vs `--css-budget` (FAIL) and `--js-budget` (WARN) | Or per file: `gzip -c file \| wc -c` (macOS/Linux) |
| Frame time | Script: 4x CPU throttle, 5 s scripted scroll, share of frames over 20 ms; long tasks | Headless software rendering: WARN-level, a relative signal. Real devices differ; list as owner-run |
| Layout shift | Script: `layout-shift` observer from first paint through load; CLS 0 target, FAIL above 0.1 | For a skeleton-to-content swap that happens after a click, use rung 1 `run-code` with the same observer around the click |
| Idle cost | Script: after scrolling to the bottom, FAIL on infinite animations running offscreen; WARN on page-requested animation frames while idle | Compare with `document.getAnimations()` in rung 1 |
| No JavaScript | Script: visible text with scripts off must be at least 80% of the text with them on; screenshot `shots/no-js.png` | Look at the shot: the Light look, all content visible |
| Replay and interruption | Script with `--trigger`: two quick clicks, then extra nodes and running animations are counted. Reversing mid-flight needs rung 1 | Pass the selector of the animated control |
| Leftover hints | Script: elements with `will-change` and no running animation (WARN) | Also grep source for inline `style="transform` left behind |
| Offscreen and hidden tab | Offscreen: covered by idle cost. Hidden tab: not testable headless; SKIP line | Owner-run: switch tabs, return, confirm loops resumed once |
| Static scan | `python3 -I <skills>/motion-design/scripts/motion-scan.py <path>` if the source is available | Candidates only; confirm by reading |
| Real device | Owner-run on a real mid-range phone: gestures, scroll-linked scenes, heavy 3D | Always listed when the page has any of these |

## Reporting

Write results to `.studio/qa/motion/report.md` (the script does) and add a short block: the contact sheet path, the parity sheet path, the owner-run list. Findings use the shared line; a motion that fails reduced-motion or layout-shift is Major, a missed budget is Major when over by more than 25%, otherwise Minor. Whether the motion looks good is motion-design's `review`, not yours.
