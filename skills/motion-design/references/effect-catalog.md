# Effect catalog

Load for `add <effect>` and for `spec` when picking effects. Each row gives the effect at each weight. "Seen in" names entries from the owner's reference library (reference-study keeps it). Before building, run the frequency gate (choreography-and-product-ui.md section 1): an effect on a surface people see dozens of times a day does not belong in the table.

| Effect | Seen in | Signature | Light (CSS only) | Medium (+ small JS) | Full (+ heavy module) | Watch out |
|---|---|---|---|---|---|---|
| Scroll reveal | Most references | Content arrives in reading order | `animation-timeline: view()` inside `@supports`; without support, content is simply visible | IntersectionObserver adds `.is-in` with a stagger (covers browsers without scroll timelines) | Pinned sequences with a timeline library | Hide content only when the reveal is certain to run |
| Words brighten as you read | Space bridge, Graphite and red | Text goes from dim to full, line by line | Gradient text (`background-clip: text`) moved by a view timeline | Words wrapped in spans, progress from scroll | Masked line reveals with a split-text utility | Text stays real and selectable; screen readers read the sentence once |
| Count-up numbers and readouts | Space HUD, Graphite and red | Figures feel live | Final number with `font-variant-numeric: tabular-nums` | Counts up once on view | Digits scramble before settling | Announce only the final value; no `aria-live` while counting |
| Marquee | Orchard juice | A continuous band of names | Keyframes on a duplicated track (the duplicate is `aria-hidden`) | Pauses on hover and focus; speed set from its width | Speed follows scroll velocity | Needs a pause control if it runs over 5 s (WCAG 2.2.2); stops for reduced motion |
| Chrome or liquid-metal type | Chrome type | Mirror letters, a moving highlight, rainbow edges | Static metallic gradient clipped to the text, thin multicolor edge from layered `text-shadow` | The highlight sweeps on a slow loop through an `@property` angle | Extruded text or logo in WebGL with a metal, clearcoat and iridescent material and an environment map | Real text stays underneath; logos as SVG |
| Neon and emissive light | Neon DeFi | Objects that give off light | Layered `box-shadow` glow plus a radial gradient | The glow breathes (opacity only); a highlight follows the pointer | Bloom in the 3D scene, or a pre-rendered loop | Glow is light, never a text color |
| Atmospheric background (aurora, nebula, blurred blobs) | Orchard juice, Space bridge | Soft fields of color behind content | Stacked `radial-gradient`s, or one small AVIF | Blobs drift with transform keyframes over `--dur-ambient`; hue shifts with `@property` | Noise-based fragment shader on one shared canvas | Add grain against banding; keep a calm area under text |
| Starfield and particles | Space bridge | Depth from tiny points of light | Repeating radial-gradient dots, or a static SVG | Canvas 2D twinkle, a few hundred points at most | WebGL points with pointer or scroll parallax | Stop the loop offscreen; fewer points on phones |
| 3D hero object | Orchard juice (bottle), Space bridge (logo), Space HUD (Earth) | A product or symbol with real volume and light | Pre-rendered still (AVIF or WebP) with a gentle CSS float | Pre-rendered video loop or image sequence; pointer tilt | Real-time glTF model: drag to rotate, color options, scroll-linked camera | Pre-rendered usually looks the same at a fraction of the cost; go real-time only when the visitor interacts (glass-and-3d.md) |
| Depth layering (object between lines of type) | Orchard juice | The object sits in front of some words and behind others | Two stacked copies of the headline with the object between them, or a mask; costs nothing | Same | Same | The second copy is `aria-hidden` |
| Product-led theming | Orchard juice | The whole hero takes on the product's color | Each slide sets `--hero-hue` and its own text color | Hue animates between slides (`@property`); same-document view transition | The 3D material's color follows | Text color per hue for contrast (visual-design `contrast-check.py`) |
| Glass surfaces | Car HUD, Graphite and red | Panels you see through, with a bright edge | Frosted (glass ladder) | Lit: specular edge that follows the pointer, plus grain | Refracting: SVG displacement with chromatic edges, Chromium only, enabled by JS | Needs something behind it; opaque under `prefers-reduced-transparency` |
| Spotlight and glow borders | none | Light follows the pointer across a card or its border | Static gradient border | Pointer position goes into `--mx` and `--my`; a radial gradient follows | Same | Fine pointers only |
| Tilt card and magnetic button | none | Physical response to the pointer | Small hover lift | Tilt with `perspective()` up to about 8 degrees; the button drifts toward a nearby pointer | Glare layer and parallax children (`translateZ`) | Fine pointers only; nothing moves under a keyboard user |
| Card fan and stack | Graphite and red | Cards overlap like a hand of cards | Static overlap with small rotations | Fans out on view or hover | Drag with spring physics | Keyboard order matches visual order |
| Section and page transitions | none | Continuity between states | `@starting-style` for elements that appear | Same-document view transitions for tabs, galleries and theme swaps | Cross-document view transitions with shared elements, as progressive enhancement | Under 400 ms; off for reduced motion (view-transitions-and-scroll.md) |
| Scroll storytelling | Space HUD | A scene that advances as you scroll | Native scroll with `position: sticky` sections | Scroll timelines drive the pinned progress | Smooth-scroll and timeline libraries for complex scenes | Never take over the keyboard or the scroll bar; smooth scroll off for reduced motion |
| HUD micro-type and readouts | Space HUD, Car HUD | Instrument-panel precision | Monospace tabular figures, hairline rules, real coordinates or stats | Live values | none | Labels must carry real data, or they are template chrome |
| Grain and noise | Graphite and red | Film-like texture, no banding | A tiny tiled noise image at 3 to 6 percent opacity | Same | Animated grain inside the shader | Keep it faint over text |
| Intro loader | Chrome type, Graphite and red | A brand moment while assets load | None, or a static logo | Logo animation only while something really loads; skippable; skipped on repeat visits | Synced to the scene's loading | At most about 1.5 s; never on cached loads |

## Product-UI elements (Quiet areas)

For small components, use these values (adapted from Emil Kowalski's skills, MIT). All use the strong curves in weights-and-tokens.md section 5 unless noted, and all collapse to a fade under reduced motion.

| Element | Recipe in words |
|---|---|
| Button press | `scale(0.97)` on `:active`, 100 to 160 ms; scaling carries the label and icon along, which is what reads as a physical press |
| Popover, dropdown, menu | Start at 0.95 scale and 0 opacity; `transform-origin` at the trigger; 150 to 250 ms |
| Tooltip | Same, 125 to 200 ms; after one tooltip is open, neighbors open with no delay and no animation |
| Modal | Stays centered (`transform-origin: center`); scale from 0.96, 200 to 250 ms; the backdrop fades alongside |
| Drawer or sheet | Translate by 100 percent of its own height on the drawer curve, about 500 ms; with drag, see the gestures section |
| Toast | Enter with `@starting-style` from below; transitions (not keyframes) so rapid toasts retarget smoothly |
| Accordion | About 200 ms; one of the few motions that costs layout every frame, so keep it short; measure the content height rather than animating to `auto` (or use the grid-row technique) |
| Tab indicator with color change | Duplicate the tab row, style the copy as active, clip it to the active tab and animate the `clip-path`; text and fill change in perfect sync |
| Hold to confirm | Press fills an overlay slowly and linearly (about 2 s); release retreats in about 200 ms; slow where the user decides, fast where the system answers |
| Masking a crossfade that will not settle | A brief `blur(2px)` during the swap blends two overlapping states into one change; keep blur under 20 px |
