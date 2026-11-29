# Glass and the depth/3D ladder (including Blender)

Load for `add glass`, `3d`, any hero object or scene, and when `review` meets glass, blur or WebGL. Source: the plugin's house rules.

## Contents
1. The glass ladder
2. The depth and 3D ladder
3. Blender scripts
4. Assets
5. Performance
6. Accessibility

## 1. The glass ladder

Glass is a ladder: each browser climbs as far as it can. Keep the blur radius the same on every rung, so the design does not jump between browsers.

| Rung | Weight | Technique | Runs in |
|---|---|---|---|
| Opaque | Floor | Solid surface color | Everywhere; also used for `prefers-reduced-transparency` |
| Frosted | Light | Translucent fill, 1 px inner highlight, `backdrop-filter: blur(16px) saturate(140%)` (plus `-webkit-backdrop-filter`) on small elements | All current browsers |
| Lit | Medium | Frosted, plus a specular edge gradient that follows the pointer, plus grain | All current browsers |
| Refracting | Full | SVG `feDisplacementMap` through `backdrop-filter: url(#lens)`, with slightly different offsets per color channel for chromatic edges | Chromium only |

Gotchas:
- `@supports (backdrop-filter: url(#x))` passes in Safari and Firefox, but they render nothing. Turn the refracting rung on with an attribute that JS sets after it checks the engine and inserts the SVG filter (for example `html[data-glass="refract"]`). Never reference the filter in CSS unconditionally.
- The cost of `backdrop-filter` grows with area. Use it on navs, cards, pills and panels, not full-screen layers, and do not stack many.
- An element with `backdrop-filter` becomes the containing block for `position: fixed` children.
- Glass needs something behind it: imagery, color fields, 3D. Over a flat color it looks like a gray box.
- Check text contrast against the lightest and darkest things that can sit behind the glass (visual-design `contrast-check.py` takes the worst backdrop) and raise the fill's opacity until both pass.

## 2. The depth and 3D ladder

Use the cheapest technique that gives the look. The `3d` mode walks this table top to bottom and stops at the first row that delivers the owner's look, then states why the rows below were not needed.

| Step | Technique | Cost | Use when |
|---|---|---|---|
| CSS 3D | `perspective`, `transform-style: preserve-3d`, layers on `translateZ` | Free | Tilt cards, layered parallax, flipping panels |
| Pre-rendered | Rendered in Blender (free) as AVIF or WebP stills, a short muted WebM or MP4 loop, or an image sequence scrubbed by scroll | Download size only | Hero objects, product shots, spinning logos: anything that does not react to the visitor |
| Canvas 2D | Particles, simple generative art | Low CPU | Starfields, sparks, small data art |
| Fragment shader | One full-screen quad with a shader, in raw WebGL or a tiny library such as OGL | GPU time, little code | Aurora, noise fields, liquid gradients, grain |
| Real-time scene | Three.js with glTF models, or `<model-viewer>` for a single product viewer | Large download, GPU | The visitor drags, configures or explores |
| React scene | React Three Fiber | The same, plus React | React projects only |

Pre-rendered usually looks the same as real-time at a fraction of the cost. Go real-time only when the visitor interacts.

## 3. Blender scripts

- Models, animations and renders come as runnable Blender Python (`bpy`) scripts, not manual steps.
- Parametric: the values to tweak (sizes, colors, counts, timing, frame range, output folder) sit at the top. Build with geometry, modifiers, drivers and node setups instead of hand-placed keyframes.
- One script makes every weight's asset: the Light poster (PNG or WebP still, converted to AVIF afterwards), the Medium loop (image sequence or FFmpeg video) and the Full model (glTF export).
- Run headless: `blender -b -P <script>.py -- --out <folder>` (arguments after `--` go to the script). If Blender cannot run in the workspace, say so; the owner runs it.
- Minimal inline comments and no explanation unless the owner asks ("explain this", "how does this work?"). In learning mode, the teaching goes in docs.

## 4. Assets

- Model in Blender and export glTF (GLB). Compress geometry (Draco or Meshopt) and textures (WebP or KTX2) with glTF Transform.
- Free assets: Poly Haven (CC0 HDRIs, textures and models) and Kenney (CC0). For Sketchfab and other stores, check each model's license and credit it in `CREDITS.md`.
- Never use a brand's logo, product or character model unless the owner owns it.
- State the license of every asset before using it; if unclear, stop and ask.

## 5. Performance

- Load the 3D library with `import()` when its section nears the viewport, never on first paint. The Light poster shows until the first frame renders.
- Share one WebGL context per page where possible. Browsers drop the oldest contexts when too many are open.
- Cap the pixel ratio at `Math.min(devicePixelRatio, 2)` (1.5 on phones for heavy scenes). Render on demand for still scenes.
- Stop the loop offscreen and in hidden tabs. Dispose of geometries, materials and textures when a section goes away.
- Run the scene under 4x CPU throttling, and on a real mid-range phone when possible, before calling it done (browser-qa `motion`).

## 6. Accessibility

- Decorative canvases get `aria-hidden="true"`. Meaningful scenes get a text equivalent.
- Drag-to-rotate also has buttons (WCAG 2.5.7).
- Scenes that move on their own for more than 5 s get a pause control (WCAG 2.2.2).
- Nothing flashes more than 3 times a second (WCAG 2.3.1).
