# View transitions, @starting-style and scroll-driven motion

Load for `add page transition`, `add scroll`, route or tab changes, or when `review` meets `startViewTransition` or `animation-timeline`. React view-transition guidance is reworded from Vercel's react-view-transitions skill (no license file in that repo, so ideas only, no copied text).

## Contents
1. Platform support (re-check before relying)
2. Same-document view transitions
3. Cross-document view transitions
4. React and Next.js view transitions
5. @starting-style and discrete transitions
6. Scroll-driven animation
7. Fallbacks and reduced motion

## 1. Platform support (re-check MDN or caniuse; these move quickly)

| Feature | Support | How to use it |
|---|---|---|
| Scroll-driven animations (`animation-timeline`) | Chrome and Edge 115, Safari 26, Firefox 159 (October 2026) | Inside `@supports (animation-timeline: view())`; older browsers show the end state |
| Same-document view transitions | All major browsers | Progressive: skip when unsupported |
| Cross-document view transitions (`@view-transition`) | Chrome and Edge 126, Safari 18.2; not yet in Firefox | Progressive enhancement only |
| `backdrop-filter` | All major browsers (keep `-webkit-backdrop-filter` for Safari) | Small areas |
| `backdrop-filter: url()` (refraction) | Chromium only | Gate with JS (glass-and-3d.md) |
| `@property`, `@starting-style`, `linear()` easing, `oklch()`, `color-mix()`, container queries, `inert` | All major browsers | Use freely |
| `prefers-reduced-transparency` | Not in every browser | A bonus, not the only control |
| Save-Data, device memory, core count | Chromium only | Hints for stepping down; when missing, change nothing |

## 2. Same-document view transitions
Wrap a DOM update in `document.startViewTransition(() => update())` after checking the function exists. Good for tabs, galleries, filters, theme swaps and list-to-detail in a single-page app. Give elements that persist a `view-transition-name` (unique per page at one time) so they morph instead of cross-fading. Tune the pseudo-elements `::view-transition-old(name)` and `::view-transition-new(name)` with the project's duration and easing tokens; keep the whole thing under 400 ms. Close faster than open.

## 3. Cross-document view transitions
Opt in on both pages with `@view-transition { navigation: auto; }`. Use shared names for the elements that should carry across pages. It is enhancement only: if the browser lacks it, navigation is simply instant. Do not hide content behind the transition; the next page must be readable without it.

## 4. React and Next.js
- Animate only if you can say what the transition communicates. Priority order when several fit: shared element ("same thing, going deeper"), Suspense reveal ("data loaded"), list identity ("same items, new arrangement"), enter and exit ("something appeared"), route change ("a new place").
- Directional slides are for hierarchical navigation (list to detail) and ordered sequences (previous and next). Tab-to-tab and other lateral moves get a plain fade or nothing; a slide there falsely implies depth.
- Use React's `ViewTransition` component rather than calling the browser API yourself. It only runs for updates started inside a transition (`startTransition`, `useDeferredValue`, or a Suspense reveal); a plain state set does not animate. It needs stable React 19.3 or newer, or the framework's bundled canary (Next.js App Router includes it; do not install a canary separately). Re-check the version.
- Placement matters: put `ViewTransition` above any DOM node in the component, or enter and exit are suppressed.
- Set `default="none"` on named and type-keyed boundaries so background revalidations and Suspense resolves do not each trigger a cross-fade. Remember that this also turns off shared and update animations unless you list them. Keyed list items and displaced siblings want the update animation.
- Shared elements: the same `name` on one unmounting and one mounting boundary, unique per item (`photo-<id>`). A named boundary inside a component rendered in two places at once (a modal and a page) breaks the pairing. Never use a fade-out exit on pages with shared morphs.
- Direction: tag the navigation with a transition type (forward or back) and map types to classes. Browser back and `router.back()` carry no type, so directional animations fall to their default; use an explicit push for typed navigation if the back direction matters.
- Suspense reveals use simple enter and exit props (they run in a later transition with no type).
- Always add a global reduced-motion block that turns the view-transition animations off or to a short fade.

## 5. @starting-style and discrete transitions
`@starting-style` gives an element a "from" state when it first renders or changes from `display: none`, so entrance transitions need no JS. Pair it with `transition-behavior: allow-discrete` to animate `display` and `overlay` for popovers and dialogs on exit. Use transitions (not keyframes) so rapid toggling retargets mid-flight. For browsers without it, an `is-in` class set one frame later does the same job.

## 6. Scroll-driven animation
- Light: `animation-timeline: view()` (element enters the viewport) or `scroll()` (page progress) with `animation-range`, inside `@supports (animation-timeline: view())`. Without support, content is simply visible, so never start an element hidden unless the reveal is certain to run.
- Medium: IntersectionObserver adds a class once with a stagger; covers browsers without scroll timelines. Reveal once.
- Full: pinned sequences with a timeline library (full-weight-gsap.md).
- Sticky sections (`position: sticky`) carry scroll storytelling at Light.
- Never take over the scroll bar or the keyboard. Smooth scrolling libraries are off under reduced motion.
- Scroll-linked work runs on the compositor when it uses transform and opacity; do not read layout in scroll handlers.

## 7. Fallbacks and reduced motion
Each of the above has a documented no-support path (content visible, instant change) and a reduced-motion path (fade or instant). The spec table records both. Test with the feature unavailable, not just with it on.
