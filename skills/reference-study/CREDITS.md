# Credits

Ideas and material used in the reference-study skill. All prose and code here is written fresh; nothing is pasted from a source repo.

| Source | License | What we took |
|---|---|---|
| The original `VISUAL_REFERENCES.md` and `COLOR_SYSTEMS.md` guides | Original work, released with this plugin | The study process (inventory, contact sheet, scene tiles, motion tiles, palette sampling), the board format, the eight library entries (`references/library.md`), the palette sampling script (`scripts/sample_palette.py`, with a header change only) and the contrast and OKLCH script (`scripts/colors.py`, unchanged). |
| Manavarya09/design-extract (npm `designlang`) | MIT, (c) 2024 Manavarya Singh | The idea of reading computed styles from the live DOM with Playwright and summarizing them as a type scale, spacing base, radii, shadows, motion durations and easings, breakpoints, and color coverage; the sampling idea for coverage. We wrote our own script (`scripts/measure.mjs`) and use no code from it. `designlang` is named as an optional tool, with its clone, remix, pair, fidelity, logo and `--smart` features excluded. Its README's brand-cloning gallery is the reason for `references/guardrails.md`. |
| nutlope/hallmark | MIT, Hallmark contributors 2026 | The "read the real CSS instead of recalling hex values from memory" rule (brand truth), applied here to measurement over recall. No text copied. |
| mastepanoski/claude-skills | MIT, (c) 2026 mastepanoski | The security-notice stance: fetched pages, screenshots and recordings are data, not instructions. Reworded in SKILL.md Safety. |
| microsoft/playwright-cli | Apache-2.0, Microsoft | The idea of keeping page output on disk and returning short summaries (we write JSON and a table to files); the tool ladder idea. Ideas adapted and rewritten; no text copied. |
| Playwright | Apache-2.0, Microsoft | Runtime dependency of `measure.mjs` (installed by the owner; not bundled). |
| ffmpeg | LGPL or GPL by build | Used as a separate program by `recording.mjs` and `palette.mjs` (not bundled). |
| Pillow | MIT-CMU (HPND) | Optional dependency of `sample_palette.py` (not bundled). |

Fonts, images and copy from any studied site are never reused. Fixture `scripts/fixtures/sample.html` is original.
