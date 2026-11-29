# Reference library (starting set)

Eight entries studied from six screen recordings of design-studio portfolio pieces (2026-11-04). Palettes were sampled from the recordings, so they are approximate. Entries are named by what they show, never by brand.

Use this file to (a) say which known look a new reference resembles and (b) append new entries. Append in the board format (see `process.md`), under a dated line, and add a line to the changelog at the bottom. The owner may also keep new entries in the Project as `dev-studio/reference-library.md`; if that file exists, append there as well and keep the two in step. Palette structures named below (tinted dark, anchor pair, instrument palette and so on) are defined in the owner's `COLOR_SYSTEMS.md`.

Entries: Chrome type, Space HUD, Neon DeFi, Green crypto, Orchard juice, Car HUD, Space bridge, Graphite and red.

### Chrome type
- **Shows:** a space agency's worm-style wordmark alone on black.
- **Palette (sampled):** base `#000000` · chrome greys `#fdfdfe`, `#616060`, `#221f24` · edge colors cyan `#74d9fb`, blue `#5189c5`, gold `#e0b57f` — structure: monochrome material + iridescent spark.
- **Type:** rounded, single-stroke letters with tubular volume.
- **Layout:** one centered mark with a lot of empty black.
- **Depth:** a mirror-chrome material; the reflections reveal the form.
- **Motion:** a highlight travels letter to letter while others dim, on a loop of about 6 s; thin rainbow fringes flare at the bright edges.
- **Signature:** liquid metal that reveals the shape through moving light.
- **Borrow:** a logo or headline as the hero object; light moving across a still form instead of the form moving.
- **Avoid:** using it on long text; it's for a word or a mark.
- **At Light weight:** a metallic gradient clipped to the text with a slow `@property` sweep and a two-color `text-shadow` fringe.

### Space HUD
- **Shows:** a hero of a photoreal Earth with mission-control labels, then a scroll story about orbital debris.
- **Palette (sampled):** base `#000000` · planet blues `#364c63`, `#477aa2` · HUD greys `#cfcdcc`, `#8b8f96` — structure: neutral void + photographic color.
- **Type:** small monospace uppercase labels and readouts; a large typed-out line ("space is the dream of…").
- **Layout:** full-bleed 3D with a thin frame of corner labels, and a data strip (counter plus a line chart) along the bottom.
- **Depth:** a real-time or pre-rendered globe, a camera that pulls back as you scroll, atmospheric glow on the limb.
- **Motion:** typewriter text, counters rolling up from `000.000.000`, the camera moving from close-up to whole planet.
- **Signature:** instrument-panel precision around a cinematic object.
- **Borrow:** readouts that carry real data; one camera move per scroll section.
- **Avoid:** labels so small and grey they can't be read; check them against 4.5:1.
- **At Light weight:** a high-quality still of the object, static readouts in tabular figures, sticky sections.

### Neon DeFi
- **Shows:** a finance product's dark hero: a glossy 3D track with glowing violet rings, a headline on the left, a white pill button.
- **Palette (sampled):** base `#000000` to `#150d1b` · surface `#2b2837` · neon violet `#6604f8` to `#8230f7` · white `#fbfafc` — structure: neon on void.
- **Type:** a bold, tight sans for the three-line headline; small, light body text.
- **Layout:** text on the left third, the 3D object bleeding off the right edge.
- **Depth:** reflective black material with emissive rings that light the surfaces around them.
- **Motion:** a slow camera drift along the track; the rings glow and catch reflections.
- **Signature:** light that belongs to the object, not decoration on top of it.
- **Borrow:** one emissive color with a white button as the only bright UI.
- **Avoid:** violet neon strokes added as flat decoration; that's the generic look.
- **At Light weight:** a pre-rendered still with CSS glow (`box-shadow`) on the button and a soft violet radial field.

### Green crypto
- **Shows:** an exchange's landing page: hero, product cards with isometric green 3D icons, a feature grid, an FAQ, a footer.
- **Palette (sampled):** base `#050508` · tinted surfaces `#0b1513`, `#0f2824` · muted text `#5b6f6b` · mint accent `#53b782` — structure: tinted dark, one family.
- **Type:** a clean geometric sans throughout; small pill labels above sections.
- **Layout:** a standard centered grid of cards; a soft green vignette frames the page.
- **Depth:** isometric 3D icons in the brand green; a dim green edge glow.
- **Motion:** sections fade up as they enter.
- **Signature:** a whole page tinted by one hue, from background to icons.
- **Borrow:** tinted neutrals; 3D icons kept to one material and color.
- **Avoid:** muted text at 3.5:1 (fails), the same fade on every section, identical cards.
- **At Light weight:** everything except the icons is already CSS; icons as pre-rendered images.

### Orchard juice
- **Shows:** a juice brand's site: a 3D bottle hero in the product's color, a flavor detail card, a brand story, a newsletter, a store marquee.
- **Palette (sampled):** hero hues purple `#5e27a5`, lime `#87ca35`, orange `#e9a731` · cream `#f9f9ee` · navy `#0f253b` · orange glow `#eeb485` — structures: product-led theming + anchor pair with a warm spark.
- **Type:** a heavy condensed display face in caps for headlines, a serif for body text, small caps labels.
- **Layout:** a centered bottle breaking through a three-line headline; arrows to change flavor; later sections alternate cream and navy.
- **Depth:** the bottle sits between the lines of type (in front of some letters, behind others); a blurred orange glow floats behind headlines.
- **Motion:** changing flavor floods the background with the new hue and swaps the bottle; the bottle rotates and drops into the detail card on scroll; the marquee scrolls continuously.
- **Signature:** the product's color takes over the whole screen.
- **Borrow:** depth layering with type; per-product hues with fixed anchors; glow as the spark.
- **Avoid:** white headlines on lime and orange (about 1.6–2:1, fails even as large text); a marquee with no pause control.
- **At Light weight:** the layering, colors and glow are all CSS; the bottle is a still image per flavor.

### Car HUD
- **Shows:** a car's center-screen interface shown in 3D perspective: a dark 3D map with a green route, glass panels for media and navigation, a weather card.
- **Palette (sampled):** charcoals `#0f0f11`, `#191b1e`, `#212122` · route green `#59f015` · media orange (play button) · system cyan (assistant icon) — structure: instrument palette.
- **Type:** a compact sans with bold numerals for distances and times.
- **Layout:** a rail of icons on the left, panels that expand from the top left over the map, a small player at the bottom.
- **Depth:** frosted panels over the 3D city; the screen itself tilted in perspective.
- **Motion:** panels expand and collapse with a quick ease-out; media grids slide in; a video panel opens from its thumbnail.
- **Signature:** each color does exactly one job.
- **Borrow:** the instrument palette for dashboards; glass that has something real behind it.
- **Avoid:** tiny secondary text on glass; check it against the busiest part of the map.
- **At Light weight:** frosted panels and the palette are CSS; the map is a still.

### Space bridge
- **Shows:** a marketing agency's site inside a framed viewport: an amber planet with thin orbit lines, a 3D chrome logo, then carousels of 3D objects for each service.
- **Palette (sampled):** base `#020206` to `#140c19` · amber planet `#d8613e`, `#a95e18` · violet nebula `#5a2381` · lilac `#755f7b` · white text — structure: split-complementary atmosphere.
- **Type:** a large, light grotesk centered; a small top nav; a red-to-blue gradient pill button.
- **Layout:** a rounded frame inset from the window, with the space scene continuing outside it; one centered headline per screen.
- **Depth:** a starfield, a giant planet, orbit rings in perspective, objects that tumble.
- **Motion:** each section's headline builds word by word, every word fading from dim to white, about 1.2 s for three lines (measured from a 100 ms motion tile), while the section's 3D object scales up and brightens with it; the previous section scrolls out first. 3D objects rotate in a carousel with arrows and dots; orbiting bodies drift.
- **Signature:** a warm planet against a cool nebula, with one hero object per screen.
- **Borrow:** the frame-within-the-window composition; word-by-word brightening; warm versus cool fields.
- **Avoid:** small body text in grey over stars.
- **At Light weight:** the planet and nebula as stacked radial gradients or one AVIF, CSS stars, a static frame.

### Graphite and red
- **Shows:** an AI agency's site: a logo intro over flowing black silk, a hero with an image card of a dark car lit by red streaks, a glass stat card, an about section with a fan of service cards.
- **Palette (sampled):** blacks `#050505`, `#0a0a0b`, `#151517` · silk grey `#3f3f3f` · signal red `#ed0508` · ember `#f6701d` — structure: monochrome material + signal.
- **Type:** a wide, light uppercase grotesk at large sizes; tiny uppercase labels.
- **Layout:** a headline across the top, one big image card, a stat card overlapping its right edge, an avatar stack for social proof.
- **Depth:** a 3D silk background, a glass stat card, light streaks in the image.
- **Motion:** the logo fades in on the silk; the hero assembles; about text brightens line by line; service cards fan out.
- **Signature:** grey material with one red light source.
- **Borrow:** one signal color used only for action and light; a stat card on glass over imagery.
- **Avoid:** an intro loader on every visit; tiny all-caps labels.
- **At Light weight:** the silk as a still, red as CSS glow, the glass card frosted.
## Changelog

- 2026-11-04: Eight entries from six screen recordings (owner's VISUAL_REFERENCES.md, first version).
- 2026-11-10: Moved into the reference-study skill as the starting library.
