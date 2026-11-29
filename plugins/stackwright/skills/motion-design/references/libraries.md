# Libraries

Load before adding any library, and for `add` when the stack is React. CSS first: add a library only when the platform cannot do the job. Before adding one, state its license on the official site and its restrictions; if the license is unclear or might not allow commercial use, stop and ask. Record it in `docs/decisions.md` and `CREDITS.md`. ui-build owns general component libraries; this file covers motion and effects.

## Contents
1. Plain HTML and CDN use
2. React projects
3. React Bits pick-list (install commands only)
4. Motion's MotionConfig and reduced motion
5. transitions.dev (ideas only)

## 1. Plain HTML and CDN use

| Library | Use it for | Notes |
|---|---|---|
| None (CSS) | Reveals, hover, glass, glow, gradients, marquees, skeletons, view transitions | Most Light and Medium effects need no library |
| Motion (vanilla JS) | `animate`, `scroll`, `inView`, springs | Open source (MIT) |
| GSAP | Complex timelines, ScrollTrigger, SplitText, MorphSVG | Free for commercial sites, plugins included, under its own "no charge" license (not open source). Rules out tools that let people build visual animations without code. Re-check gsap.com. Do not bundle GSAP inside a library you distribute; let the site load it (full-weight-gsap.md) |
| Lenis | Smooth scrolling on storytelling pages | Off for reduced motion |
| Three.js | Real-time 3D scenes and glTF models | Large; load with `import()` |
| OGL | Minimal WebGL for shader backgrounds | Much smaller than Three.js |
| `<model-viewer>` | One 3D product viewer with a poster, controls and AR | A web component |
| Lottie (lottie-web or dotLottie) | Vector animations exported from After Effects | Each animation file has its own license |
| anime.js | Small timelines, staggers, property tweens on DOM and plain objects (the quick builders' sun and letter jolts) | MIT. Load it pinned from its official source (npm `animejs`, or jsDelivr `https://cdn.jsdelivr.net/npm/animejs@<version>/`); v3 and v4 APIs differ, so check the docs for the version you pin. Never copy its source into the repo |
| Canvas 2D (no library) | Scenes, physics heroes, point clouds | The quick builders' snippets (visual-design `references/quick-builder-code.md`) show the pause, still and DPR handling |

Libraries are referenced, never vendored: the project installs them or loads them pinned with Subresource Integrity, and lists them in `CREDITS.md`.

## 2. React projects
Check what is installed first (`package.json`, existing animation code) and extend it; do not add a second animation library next to one that works. Defaults: CSS transitions and `@starting-style` for state changes, Motion (React) for layout, presence and gestures, React's `ViewTransition` for navigation (view-transitions-and-scroll.md), GSAP only at Full weight. Lazy-load anything heavy.

## 3. React Bits pick-list (install commands only)
React Bits is a catalogue of animated React components installed as source into the project. License: MIT with the Commons Clause. The owner may use the components inside their own apps and client work, keeping the copyright notice. Nobody may sell, sublicense or redistribute the components themselves, alone, in a bundle or as a port. So: never copy their source into a skill, a kit or any library the owner publishes; if the project is itself a distributed library, write original effects instead. List each component used in `CREDITS.md`.

Install through the shadcn CLI, using the registry name pattern `Component-{JS|TS}-{CSS|TW}` (TS with Tailwind is the usual pick):

```
npx shadcn@latest add @react-bits/SplitText-TS-TW
```

If the `@react-bits` registry is not yet in `components.json`, follow the setup on the React Bits site first (ui-build can do this). Each component brings its own dependencies (GSAP, Motion, OGL, three), so check what an install adds before accepting it.

| Need | Components | Weight notes |
|---|---|---|
| Text effects | `SplitText` (GSAP), `BlurText`, `DecryptedText`, `ScrollReveal`, `CountUp` | SplitText is Full (needs GSAP); others Medium |
| Backgrounds | `Aurora` (raw WebGL, no library), `Silk`, `Particles`, `DotGrid`, `LiquidEther` | Full; always give a Light poster; pause offscreen |
| Pointer and interaction | `ClickSpark`, `Magnet`, `GlareHover`, `SpotlightCard`, `Dock`, `CardSwap` | Medium; fine pointers only |
| Micro-interactions | `HoldButton`, `SpringCheck`, `SquishSwitch`, `SwipeToast` | Medium |

After installing, treat the component as the owner's code to audit: it must pause when offscreen and in hidden tabs, honor `prefers-reduced-motion` live (not only at load), keep text real for screen readers when it splits characters, and release canvas or WebGL resources on unmount. Many showcase effects are the "template tells" visual-design bans (fade-up on everything, neon glows); use one, not five. Other catalogues (Magic UI, Aceternity) are ui-build's to pick from; check each one's license the same way.

## 4. Motion's MotionConfig and reduced motion
In a React app using Motion, wrap the tree once in `MotionConfig` with `reducedMotion="user"`. Transform and layout animations are then skipped when the visitor prefers reduced motion, while opacity and color still animate, which matches the "gentler, not zero" rule. Use the reduced-motion hook for the cases where you design a specific alternative (a different initial position, no loop). Use shared variants and the project's duration and easing tokens rather than numbers in each component. Layout animations run on the main thread, so keep them for small areas; recheck the installed version's notes on hardware-accelerated shorthand properties.

## 5. transitions.dev (ideas only)
transitions.dev is a third-party site of hand-tuned micro-interactions with its own license: use of its transitions is allowed in a product, but redistributing a substantial part of it as a library, kit or pack is not, and there is no exception for skills. Nothing from it is bundled, copied or paraphrased here. For example ideas (modals, dropdowns, toasts, tabs, number swaps, skeletons, AI thinking states) point the owner to the official site, transitions.dev, and let them decide what to install themselves under its terms. This skill's own recipes come from public platform techniques and the owner's rules.
