# Full weight with GSAP

Load only when an effect is rated Full and the stack is (or the owner chooses) GSAP: pinned scroll sequences, SplitText line reveals, Flip layout moves, complex timelines. Do not reach for GSAP by default: Light and Medium effects need no library (libraries.md). Mechanics adapted from the official greensock gsap-skills (MIT), rewritten.

## License (re-check before relying on it)
The GSAP repo's skill text says GSAP and all its plugins, SplitText and MorphSVG included, are free for commercial use and install from the public `gsap` npm package with no token. It does not quote the terms. **Ask the owner to re-check the license page on gsap.com** before the project depends on it, and record the check in `docs/decisions.md` and CREDITS.md. GSAP's own license is not an open-source license and restricts building tools that let people make animations visually without code. Never bundle GSAP inside a library, kit or template distributed to others; the consuming site loads it.

## Reduced motion first: gsap.matchMedia()
Run animation setup inside `gsap.matchMedia()` with named conditions, for example `reduce: "(prefers-reduced-motion: reduce)"` and `fine: "(hover: hover) and (pointer: fine)"`. Everything created in a handler reverts by itself when its query stops matching, so a visitor who flips the setting mid-session gets the designed reduced form. Do not wrap `gsap.context()` inside it; call `mm.revert()` on teardown. Under `reduce`, give the designed alternative from the spec (fade or instant state), not `duration: 0` everywhere: scrubbed and pinned sequences need an explicit reduced version (static layout, content visible, no pin).

## Cleanup
- **React / Next.js:** use `useGSAP` from `@gsap/react` with a `scope` ref; it reverts animations and ScrollTriggers on unmount. Wrap handlers that create tweens later (clicks, pointer moves) in `contextSafe`. Without the hook, create `gsap.context(fn, scopeRef)` in an effect and return `() => ctx.revert()`. Never run GSAP or ScrollTrigger during server rendering; in Next.js mark the component as a client component.
- **Vue:** create the context in `onMounted`, revert in `onUnmounted`. **Svelte:** return the revert from `onMount`. In Nuxt, a composable that lazy-loads each plugin keeps the bundle small.
- Register each plugin once. Never ship GSDevTools or `markers: true`.
- Kill only what you created (`ctx.revert()`, or the specific trigger), never every ScrollTrigger on the page.
- Pause or kill animations that are offscreen or inactive; pair with IntersectionObserver and `visibilitychange` like any other effect.

## Tween habits
- Use transform aliases (`x`, `y`, `xPercent`, `scale`, `rotation`) and `autoAlpha` (opacity plus `visibility: hidden` at 0, so an invisible element never blocks clicks). `clearProps` hands control back to CSS.
- Stacked `from()` tweens on one property: set `immediateRender: false` on the later ones.
- Mouse followers use `quickTo()`. Do not apply `force3D` everywhere. `will-change` only on elements that animate.

## ScrollTrigger
- Put the ScrollTrigger on the top-level timeline, not on child tweens.
- Prefer `scrub` to `toggleActions` for position-tied motion; reveal-once effects can use `once: true`.
- Call `ScrollTrigger.refresh()` after fonts, images or content change layout. Use `refreshPriority` when triggers are created out of page order.
- `ScrollTrigger.batch()` is an alternative to a hand-written IntersectionObserver for lists.
- A fake horizontal scroll uses `containerAnimation` with `ease: "none"`.
- Do not take over the scroll bar or keyboard; smooth scroll (Lenis or ScrollSmoother) is off under reduced motion.

## SplitText
- Split only what animates. Wait for fonts to load before splitting, and re-split on resize through the `autoSplit` and `onSplit` options (return the tween from `onSplit` so it is replaced cleanly).
- Keep the text accessible: use the plugin's `aria: "auto"` behavior so the sentence reads once, not letter by letter.
- Use `mask` for line reveals. Check kerning after splitting into characters.

## Flip
Capture state, change the DOM or classes, then animate from the captured state. Good for layout moves between list and grid, filters and expanding cards. The reduced form is an instant change.

## Weight discipline
GSAP sits at Full only. If the same effect exists at Light (CSS) and Medium (small module), those stay the default and GSAP renders on top once loaded, after the Light poster. Load GSAP and its plugins by dynamic `import()` when the section nears the viewport.
