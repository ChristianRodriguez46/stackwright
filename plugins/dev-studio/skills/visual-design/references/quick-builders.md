# Quick builders

Named starting points for a look and its motion. Each builder is a recipe (feel, signature, palette, type, layout, motion at each weight, what it fits) plus, for some, working code in `references/quick-builder-code.md`. Load this file in `builder` mode, and in `direct` when the owner names a builder or asks to "start from" or "mix" one. Read `creative-direction-and-templates.md` §3 to §6 alongside it: a builder is a tested branch, never a reason to skip grounding in the new subject.

## What ships with the plugin

| Where | What it is |
|---|---|
| `references/quick-builder-code.md`, Display panel | `prefs.js` + `prefs.css`: a Display settings dialog (motion Full / Medium / Light / Still, theme, text size, link underlines), saved in localStorage, applied before first paint. Pages read `<html data-motion>` and listen for `prefschange` |
| `references/quick-builder-code.md`, Horizon scene | The Low sun and Field notes signature: a canvas valley with ridges, haze, dust and a low sun |
| `references/quick-builder-code.md`, Bounce hero | The Playfield signature: a ball on a perspective floor that bounces off the heading's letters and the buttons |

No library source is bundled. Where a recipe uses a library (anime.js, Three.js, GSAP), it names the library and its official source; the project installs it or loads it pinned from a CDN, and lists it in `CREDITS.md`. See `motion-design/references/libraries.md` and `ui-build/references/libraries.md` for the full lists.

## How to use a builder

1. **Pick:** the owner names one ("use Field notes", "Playfield for the hero"), or in `direct` offer the builders that fit the subject as a fourth choice beside the three new directions.
2. **Copy, never link:** copy the code blocks the builder needs (as files with the names shown) into the project's `.studio/design/` and work on the copy. Keep the structure, motion weights, reduced-motion still and checks; replace all content with the project's real material.
3. **Adapt:** re-derive the palette from the new subject (run `contrast-check.py`), keep the type and signature only when they still fit, and run the mirror test (`direction.md`). Record "started from the <name> builder" in DESIGN.md and the design-log row.
4. **Mix:** take named parts ("Low sun's scenery with Playfield's game"), translate them into one shared language (`creative-direction-and-templates.md` §4), and say where each part came from.
5. **Credits:** list fonts, icons and any library used in the project's `CREDITS.md` with their licenses. IBM Plex is OFL with the Reserved Font Name "Plex": ship it unmodified, or rename the family if you subset it.

## Rules every builder follows

- Text, links and controls are HTML; the canvas draws only pictures, never text.
- Reduced motion gets a designed still; canvases pause off screen and in hidden tabs; the page reads with JavaScript off; no layout shift.
- CSS first for effects CSS can do; JavaScript for physics, canvas and data.
- Short hero heading at a moderate size; details in a smaller block below it.
- Long names wrap or truncate with the full name available; they never overlap.
- Units by job (`type-and-layout.md`, Units), px where px is natural.
- Light and dark themes, every text pair checked to WCAG 2.2 AA.
- A 60 / 30 / 10 color balance (ground, surfaces and text, accent) as a guideline.

## The builders

### Low sun
- **Feel:** warm and personal; late afternoon over a valley.
- **Signature:** a deep canvas valley: five ridges in atmospheric perspective, haze at three depths, a low sun with a bloom, fine grain. Medium: dust drifts and ridges parallax on scroll. Full: pointer tilt, dust parts around the pointer, and the sun sinks a little further each time the visitor returns to the top. Code: `snippets/horizon-scene.js`.
- **Color (starting point):** light ground #f2efe8, surface #fbfaf6, text #1f1d17, muted #57524a, accent olive #3f5a24, spark gold #d9962a, glow #efc77a, focus #2d5fa8. Dark ground #17150f, text #f1ece2, accent #b4cc8a, spark #f0b450, focus #9ec1ff. Five ridge tones from pale to deep.
- **Type:** a warm text serif (Newsreader, OFL) for display and body; a mono only for real code.
- **Layout:** the scene takes most of the first screen; a short heading below with a facts row; a reading-width body.
- **Fits:** personal sites, research, writing, anything tied to a place.

### Field notes
- **Feel:** warm and personal; a notebook open in the valley.
- **Signature:** a shorter canvas horizon band (layered hills, the sun easing down, slow haze; hills parallax on scroll). Same code as Low sun with a lower band and fewer ridges.
- **Color and type:** as Low sun; no rust or terracotta.
- **Layout:** notebook-like sections with dated entries; filterable index of work below.
- **Fits:** journals, research logs, a portfolio told as a story.
- **Watch for:** a heading that packs in too much; keep it short.

### Playfield
- **Feel:** playful but calm.
- **Signature:** a shaded ball with a contact shadow on a faint perspective floor, fixed-step physics at 120 Hz, bouncing off the real letters of the heading (which kick and settle with a CSS spring) and the action buttons (a 1px ring pulse). Medium and Full serve once by themselves; Serve by click, tap, Space or Enter; Full adds a paddle and a hit counter. No library needed. Code: `snippets/bounce-hero.js`.
- **Color:** a calm neutral ground with one saturated spark for the ball; avoid loud two-color schemes.
- **Type:** a sturdy grotesque at a moderate display size, so the game does not depend on a giant name.
- **Fits:** game and interactive portfolios, developer sites, event pages.
- **Watch for:** a thin play area on wide screens and the Serve control falling below the fold on phones.

### Lab map
- **Feel:** the work itself is the picture.
- **Signature:** every item (project, lab, post) as a point in a rotatable 3D cloud on canvas, clustered by area with a seeded layout; it flies into place on load; filters drive the map and the list together; items open by hover, keyboard or click, with a live-region description. Arrow keys rotate; a reduced-motion still shows the settled cloud.
- **Build notes:** project points with a simple perspective divide (no library needed for a few hundred points); keep labels as HTML positioned over the canvas; use a shared IntersectionObserver to pause.
- **Fits:** sites with many items that belong to groups; grows as items are added.

### Redline
- **Feel:** engineered and precise; an engineering drawing under review.
- **Signature:** a schema diagram on canvas (entities and relation lines) that draws itself; pointing at an entity lights its relations in red. Entity labels are HTML links over the canvas.
- **Color:** light ground #f3f4f6, surface #ffffff, text #151a21, muted #4b5563, accent #b3261e, border #7c8593, focus #1b4fd8. Dark ground #10141a, surface #171c24, text #e9edf2, muted #a6b0bd, accent #ff8a73, focus #8fb0ff.
- **Type:** IBM Plex Sans (heavy, slightly condensed display); IBM Plex Mono for real code only.
- **Fits:** sites with many connected parts (services, APIs and clients, a body of related projects). Needs enough content to fill the diagram.

### Compile
- **Feel:** playful and loud; a build that plays back.
- **Signature:** a ball on a physics loop knocking the letters of a very large name, which jolt and settle. An earlier, louder form of Playfield; the letter jolt can use anime.js (MIT, load it pinned from its official source) or the CSS spring in `bounce-hero.js`.
- **Color:** a saturated ground with a dark ink and a coral spark; test it hard against the brief, since strong two-color schemes split audiences.
- **Type:** an expanded, heavy grotesque (Archivo, OFL).
- **Fits:** event pages and bold personal brands.
- **Watch for:** the giant name crowding the first screen; Playfield is the calmer answer.

## Adding a builder

A new builder needs: a name, the recipe fields above, at least one tested page or snippet with no real personal content, light and dark screenshots if you add images, and a changelog line. It must differ from the existing builders on at least three dimensions including one structural one (`creative-direction-and-templates.md` §6). Never commit a third-party library's source; reference it instead.

## Changelog

- Six builders: Low sun, Field notes, Playfield, Lab map, Redline, Compile; the Display panel and two signature snippets.
