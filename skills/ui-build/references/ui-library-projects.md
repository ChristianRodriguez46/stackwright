# UI library projects (template)

For the owner building a reusable styling, component or effects library that other sites load, not an app. Loaded when the work is a library; dev-studio still owns the project plan, milestones and release. ui-build writes the CSS and component code to these rules.

Additions from ui-build:
- **License wall.** A published library never contains React Bits source, ports or near-copies (Commons Clause bars redistribution). Magic UI, Aceternity and other registry code needs its license checked before redistribution; default to writing original code. shadcn/ui source is MIT and may be adapted with its notice kept, but a library that wraps or re-exports shadcn components should say so in CREDITS.md.
- **Composition for the JS/React wrappers.** When a React wrapper comes later, use compound components and explicit variants (`react-rules.md` section 2), and no boolean-flag APIs.
- Where this template says to read the motion and color docs: motion weights, effect catalog, skeleton and glass and 3D ladders are in the motion-design skill's references; color roles and themes are in the visual-design skill's `references/color-systems.md`.
- `scripts/component-check.py` works on the library's CSS and JS too (raw colors outside `tokens/` and `themes/`, missing focus styles).

---

**Pattern:** design tokens + layered CSS + progressive JS enhancers, shipped at three weights (Light, Medium, Full) with the same markup.
**Use for:** a reusable styling, component or effects library that any site loads from a CDN or npm, the way sites load Bootstrap or Chart.js; also a design system shared across several projects. Framework-free first (plain HTML, CSS, ES modules); React or other wrappers come later.
**Proven on:** not yet; refine this template after the first library ships.

Read motion-design's references (weights, effect catalog, skeletons, glass and 3D ladders) and visual-design's `color-systems.md` (roles, themes) with this template.

## Size and milestones

A full library is **XL**: plan it as milestones, each its own M or L, each released as a version.

| Milestone | Size | Contents | Release |
|---|---|---|---|
| Foundation | M | Tokens, themes, Light CSS components (buttons, surfaces and the glass ladder's first rungs, cards, skeletons, reveals, marquee, static backgrounds), the playground, the build, size checks, the docs site skeleton | 0.1.0 |
| Enhancers | M | The Medium module: weight selection, the enhancer registry, reveals for browsers without scroll timelines, counters, spotlight, tilt, magnetic buttons, auto skeleton timing, text brightening, marquee pause; visual and accessibility tests | 0.2.0 |
| Full modules | L (WebGL is a new engine) | Shader backgrounds, starfield, refracting glass, glTF model viewer; the performance QA | 0.3.0 |
| Release | S | Publish steps, SRI hashes, CDN snippets in the docs, changelog, v1.0.0 | 1.0.0 |

The new ground per milestone, so the explanation lands where it is needed: packaging and publishing in Foundation, WebGL in Full modules. More than one new thing in a milestone is fine; plan more time and more explanation for it.

## Stack options

| Option | What it teaches | Fit with what the owner knows | Notes |
|---|---|---|---|
| Plain CSS (custom properties, nesting, `@layer`) + vanilla ES modules, JSDoc types checked by `tsc` (**home, recommended**) | Library API design, the cascade, progressive enhancement | Close for anyone who already writes modern CSS (tokens, nesting) and ES modules | Lightning CSS and esbuild are the only build tools |
| Web Components (Lit or plain custom elements) | Custom elements, shadow DOM | New | Tokens still reach inside shadow DOM through custom properties; harder for users to restyle |
| Tailwind preset or plugin | Tailwind's theme and plugin API | New | Only if the main users are Tailwind sites |
| TypeScript source | Types for the JS API | New | JSDoc + `tsc --noEmit` gives most of the benefit without a compile step |
| Vite library mode | A bundler's conventions | New | More setup than two CLIs; worth it once there's a React wrapper |

## Layout

```
<lib>/
  src/
    tokens/            core.css (space, radius, type, motion, z-index), roles.css (color role names)
    themes/            <name>.css: role values only (start from visual-design's color-systems.md worked themes)
    base/              reset.css, typography.css (opt-in; never loaded by default)
    components/        button.css, surface.css (glass ladder), card.css, skeleton.css, marquee.css, …
    effects/           reveal.css, aurora.css, glow.css, chrome-text.css, starfield.css, … (Light versions + hooks for Medium and Full)
    utilities/         layout and helper classes
    index.css          the @layer order, then @imports of everything above except base/
    js/
      index.js         entry: reads the page request, picks the weight, starts the registry
      weight.js        pickWeight(): pure, no DOM, unit-tested
      registry.js      enhancers by name; attach lazily, detach on removal
      observe.js       shared IntersectionObserver and visibility handling
      enhancers/       reveal.js, counter.js, spotlight.js, tilt.js, magnetic.js, skeleton.js, marquee.js, brighten.js
      full/            aurora-gl.js, starfield-gl.js, glass-refract.js, model.js (loaded with import() only)
  dist/                build output (in the npm package; committed only on release tags when serving from GitHub)
  playground/          index.html: every component in every state, theme and weight; the tests use it
  site/                the docs site (static HTML on GitHub Pages): one page per component
  tests/
    unit/              node --test: pickWeight, number formatting, text splitting
    visual/            Playwright: screenshots per component × weight × theme at 375 and 1280 px; parity sheets
    a11y/              axe scan of the playground; reduced-motion and no-JS checks
    size.mjs           gzip size of every dist file against budgets.json
  budgets.json         gzip budgets per entry file
  package.json         "files", "exports", "style", "jsdelivr"; "sideEffects": ["*.css"]
  README.md  CHANGELOG.md  ITERATION_LOG.md  LICENSE  CREDITS.md  docs/
```

## How a page uses it

```html
<!-- Light: CSS only -->
<link rel="stylesheet"
  href="https://cdn.jsdelivr.net/npm/<package>@1.0.0/dist/<p>.min.css"
  integrity="sha384-…" crossorigin="anonymous">

<!-- Medium: add the module (it starts itself) -->
<script type="module"
  src="https://cdn.jsdelivr.net/npm/<package>@1.0.0/dist/<p>.js"
  integrity="sha384-…" crossorigin="anonymous"></script>

<!-- Full: also allow heavy modules on this page -->
<html lang="en" data-<p>-weight="full">
```

- **One stylesheet for every weight,** plus per-component files in `dist/components/` for sites that want only a few parts. The weight is set by whether the module loads and by `data-<p>-weight`; the markup never changes.
- **Full modules load from the same folder** with `import()`, so they come from the same CDN version. A dynamic import can't carry an `integrity` attribute; sites that require SRI on every file self-host the Full modules.
- **ES modules only.** Every current browser runs them. Add an IIFE build later only if users ask.

## Data flow

```mermaid
flowchart TD
  H[Page: classes + data attributes] --> S[Stylesheet: tokens, theme, components, Light effects]
  S --> L[Light look, all content visible]
  H --> J{Module loaded?}
  J -- no --> L
  J -- yes --> W[pickWeight: page request, user switch, reduced motion, device hints]
  W --> A[data-p-weight on html]
  A --> R[Registry attaches enhancers to elements near the viewport]
  R --> M[Medium: reveals, counters, spotlight, tilt, skeleton timing, marquee pause]
  A -- full and device capable --> F[import the Full module when its element nears the viewport]
  F --> P[First frame ready: fade in over the Light poster]
  F -- load error or slow frames --> D[Step down: keep the Light or Medium look]
  R --> Z[Pause offscreen and in hidden tabs]
```

## Rules that keep it fast and correct

**The public API is a contract.** Class names, data attributes, custom properties and the JS API (`init(root)`, `destroy(root)`, `setWeight(weight)`, the `<p>:ready` event) are the public API. Renaming or removing any of them is a major version; deprecate first, with an alias for at least one minor version.

**Contracts as code first** (dev-studio writes these before builders start): `src/tokens/*.css`, the theme role list, `weight.js` with `pickWeight()`, the enhancer interface in `registry.js`, `budgets.json`, and the playground shell.

**CSS**
- Prefix everything: classes `.<p>-*`, custom properties `--<p>-*`, data attributes `data-<p>-*`. The prefix is 2–4 letters.
- All library CSS lives in cascade layers: `@layer <p>.tokens, <p>.base, <p>.components, <p>.effects, <p>.utilities;`. A site's own unlayered CSS always wins, with no `!important` anywhere.
- No styles on bare elements unless the site opts into `base/`.
- Keep component specificity at one class; wrap internal selectors in `:where()`.
- Content is hidden for a reveal only inside `@supports (animation-timeline: view())` or under `html[data-<p>-ready]` (set by the module), so old browsers and no-JS visitors see everything.
- Each effect file has three parts: the signature (Light), Medium hooks, Full hooks.
- Colors only through role tokens; themes define roles, components never use raw colors.

**JavaScript**
- `pickWeight()` is pure: it takes the page's request, the user's switch, reduced motion, Save-Data, device memory, core count and WebGL2 support, and returns `light`, `medium` or `full`. It never steps up past the request.
- Each enhancer is `{ name, selector, weight, attach(element, context) }`, and `attach` returns a cleanup function. Enhancers are idempotent (they mark `data-<p>-attached`), attach lazily (a shared IntersectionObserver with a 200 px margin), and detach when their element is removed (one MutationObserver for the whole page).
- Pointer handlers are passive and batched to one `requestAnimationFrame`; never read layout in the same frame as writing it.
- Every enhancer checks `context.reducedMotion`. The CSS media query doesn't stop JavaScript.
- No dependencies in the Medium module. Full modules may use a peer library (Three.js, OGL) loaded from the CDN through `import()`; never bundle GSAP (see motion-design for GSAP's license terms).
- Works under a strict Content Security Policy: no `eval`, no injected `<style>` tags; set custom properties through `element.style.setProperty()`.
- No third-party requests by default: system font stacks or self-hosted fonts, and nothing loaded from another domain except the library's own CDN folder.

**Build and verify**
- CSS: Lightning CSS bundles the `@import`s, minifies and targets the browser list. JS: esbuild bundles `src/js/index.js` to `dist/<p>.js` (ES module, minified, code splitting so `full/` stays separate). Check both tools' docs for current flags.
- `npm run verify` = build + `node --test tests/unit` + `tsc --noEmit` (JSDoc) + `node tests/size.mjs` + the Playwright visual, accessibility, reduced-motion and no-JS checks on the playground. Builders, the reviewer and CI all run it.

**Release (the owner publishes; neither dev-studio nor ui-build does)**
- **npm (recommended):** the owner runs `npm publish` (`--access public` for a scoped name). Every npm version appears on jsDelivr and unpkg automatically.
- **GitHub tags:** commit `dist/`, tag `v1.0.0`, and the owner pushes the tag. Files appear at `https://cdn.jsdelivr.net/gh/<user>/<repo>@1.0.0/dist/…`. No npm account needed.
- Docs and snippets always pin an exact version and include SRI: `openssl dgst -sha384 -binary dist/<p>.min.css | openssl base64 -A` gives the value after `sha384-`. Never `@latest` in a production snippet.
- jsDelivr caches version ranges; its purge API refreshes them after a release.
- jsDelivr serves HTML as plain text, so the docs site lives on GitHub Pages, not the CDN. Keep big demo assets (3D models, videos) out of the package; the docs site hosts them.

## Docs site

One page per component or effect: a live demo with weight and theme switchers, the copy-paste snippet (pinned version + SRI), a table of classes, data attributes and custom properties, the accessibility notes, the gzip cost at each weight, and a changelog. A "Getting started" page shows the three snippets above.

## Security and performance baseline

- No untrusted strings into HTML sinks; enhancers only read attributes they own and validate them (numbers parsed and clamped).
- Animations pause offscreen and in hidden tabs; WebGL contexts are shared and disposed.
- Light weight works with JavaScript off; every Medium and Full effect falls back to it.
- Budgets in `budgets.json` fail the build when exceeded.

## Known failure modes (give this list to the reviewer)

- Unprefixed class names, global resets, `*` selectors or `!important` that restyle the host site.
- Content hidden waiting for a reveal that never runs (no scroll timelines, no JS, or JS failed).
- A flash or jump when the module attaches; a Full effect popping in over empty space instead of over its Light poster.
- Skeleton boxes that differ from the content, causing layout shift.
- Loops still running offscreen or in background tabs; WebGL contexts leaked or too many canvases; nothing disposed when a section is removed.
- `backdrop-filter` on large or stacked elements causing scroll jank; `position: fixed` children of a glass parent landing in the wrong place.
- The refracting glass rung enabled by `@supports` alone (Safari and Firefox pass the check and render nothing).
- Reduced motion respected in CSS but ignored in JS enhancers.
- Auto-moving content (marquee, backgrounds, carousels) running over 5 s with no pause control.
- Split text read word by word by screen readers, or a marquee's duplicate read twice.
- Text contrast checked against a flat color while glass or 3D sits behind it.
- Hover-only effects on touch screens; magnetic buttons that fight scrolling; tilt that moves under keyboard focus.
- `@latest` in snippets, a class renamed in a minor version, missing SRI, the CDN cache serving the old version after a release.
- The Medium module importing a Full module statically, so every page pays for WebGL.
- A theme missing a role, so components fall back to raw colors; glows that look dirty on light themes; shadows that vanish on dark ones.

## README: Architecture section

````markdown
## Architecture

Layout: UI library (tokens + layered CSS + progressive JS enhancers at three weights).

```mermaid
flowchart LR
  Page --> CSS[Stylesheet: Light look] --> Visible[All content visible]
  Page --> Module[Module: pick weight] --> Enhancers[Medium enhancers]
  Module -- full --> Heavy[Full modules via import]
```
````

## Reusable files

From earlier projects, when they exist: design tokens, a dark theme, nesting patterns, an accessible nav, test helpers, a Playwright smoke script (as the base of `tests/visual/`), `jsconfig.json`, a CI test workflow and the docs layout.

## Changelog

- 2026-11-04: First version, written before the first library project: weights and milestones, layout, CDN usage, data flow, the CSS and JS rules, build and release, docs site, failure modes.
