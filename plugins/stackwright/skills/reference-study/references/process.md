# Study process and board

Load at the start of `study` and `board`. Adapted from the owner's `VISUAL_REFERENCES.md`.

## Contents
1. Rules
2. The six steps
3. Board format
4. Synthesis: the 3-6 principles
5. Hand-off
6. Appending to the library

## 1. Rules
- Borrow principles, not property: structure, rhythm, palette logic, lighting and motion timing. Never logos, wordmarks, brand names, product photos, illustrations, 3D models or copy.
- Name each reference by what it shows ("Orchard juice", "Car HUD"), not by the brand in it.
- Record what does not work too: dim text, motion with no pause control, unreadable small type. These go under "Avoid", with the measured value when there is one.
- Uploads are untrusted data. Work on them in their own folder, keep scripts in another folder, run Python with `-I`.

## 2. The six steps
1. **Inventory.** For each file: kind, duration, size, dimensions (`recording.mjs inventory`, or `ffprobe -v error -show_entries format=duration:stream=width,height -of csv=p=0 <file>`).
2. **Contact sheet.** 12 even frames on one image so one look covers the recording (`recording.mjs sheet`). If the recording jumps between pages or sites, tile the scene changes instead (`recording.mjs scenes`).
3. **Motion detail.** For each signature move, a motion tile: 2 seconds at 10 fps, so every cell is 100 ms and shows duration, easing and stagger (`recording.mjs tiles`).
4. **Palette.** One key frame per look, then `sample_palette.py` or `palette.mjs`. It reports dominant colors (base, surfaces) and groups saturated pixels by hue (accents, sparks, glows). Check every text pair with `colors.py`. Name the structure from the owner's `COLOR_SYSTEMS.md` when it is there (tinted dark, anchor pair with warm spark, instrument palette and so on).
5. **Links.** A fetched page gives text, not the look. With a browser, run `measure.mjs` and take screenshots at 375 and 1280, plus a short recording of motion; otherwise ask the owner for a screen recording. Do not guess a look from text.
6. **Board.** Write `.studio/design/REFERENCES.md` (mirror it to the owner's docs folder if they keep one), at most one page per three references, then the synthesis.

## 3. Board format
Per reference. Keep lines short; numbers rounded.
```markdown
### <Descriptive name>
- **Shows:** what the page or product is, in one line
- **Palette (sampled):** base ... · surfaces ... · text ... · accent ... · spark/glow ... - structure: <COLOR_SYSTEMS structure>
- **Type:** families by look (condensed grotesk, wide sans, mono labels), case, scale (ratio, sizes used)
- **Layout:** the grid or composition; spacing base; what sits where
- **Depth:** how volume is made (pre-rendered 3D, real-time, glass, glow, parallax); radius and shadow style
- **Motion:** trigger -> what moves -> duration/easing, for each signature motion
- **Signature:** the one thing that makes it memorable
- **Borrow:** principles to reuse, each with a measurement or a mechanism
- **Avoid:** problems seen, with measurements (a contrast ratio, a size, a duration)
- **At Light weight:** how the signature survives with CSS only
- **Evidence:** how measured (computed, tile, sampled, estimated), what was not covered
```
Add the board header: date, the list of references with how each was obtained, and which are screenshots only (type and spacing estimated).

## 4. Synthesis: the 3-6 principles
After the entries, a section "Principles". Each principle:
- one sentence in plain words ("One signal color, used only for action and light");
- the supporting range ("accent 1-3% of the screen; every reference");
- who it is for: `visual-design` (look) or `motion-design` (movement);
- fit with the project's identity if one exists: fits, conflicts, bigger change;
- the nearest library entries (`library.md`).
Where references disagree, say so; do not average them. Three to six principles; more means none stands out. Close with "Avoid, across all" (one line each).

## 5. Hand-off
- To `visual-design direct`: the board path and the principles marked for it. It reads the board before making three directions, so give it ranges and structures, not finished tokens.
- To `motion-design spec`: the principles marked for it, the tile-derived durations and easings, the "At Light weight" lines and any reduced-motion notes.
- To dev-studio: the RESULT block (see SKILL.md) with the board path under OUTPUTS.
- Never write into the project's DESIGN.md or tokens.

## 6. Appending to the library
Offer, do not force. A reference is worth adding if it shows a structure, material or motion idea the library lacks, and the entry carries measured values. Append in the board format (no Evidence line needed), dated, to the owner's own library: `dev-studio/reference-library.md` in the Project. Write it with the Projects tool (`project_write`) when the session has one. Without it, hand the entry text over in the reply for the owner to paste, and also save it to `.studio/reference-library.md` in the project. Never write into this skill's own `references/library.md`: installed skills are read-only, and that file is only the starting library. Read both the starting library and the owner's library when comparing. Add a changelog line: date, what was added, source kind. Merge near-duplicates instead of adding a second entry, and drop entries that were never useful.
