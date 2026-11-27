# Choreography and product-UI motion rules

Load for `spec`, `add` (any element), `review` and `calm`. Two sources merged: the owner's choreography rules, and the judgment layer from Emil Kowalski's skills (MIT, rewritten here), which supplies the numbers for product UI.

## Contents
1. Should it move at all? The frequency gate
2. Easing and duration
3. Physicality
4. Choreography (owner rules + stagger and cast)
5. Interruption and springs
6. Gestures
7. Performance
8. Reduced motion and input
9. Tuning and debugging

## 1. Should it move at all? The frequency gate

Ask this before choosing any effect. How often will one person meet this motion?

| Frequency | Decision |
|---|---|
| Hundreds of times a day, or triggered by the keyboard (shortcuts, command palette, arrow-key navigation, focus jumps) | No animation. Any duration reads as delay |
| Dozens of times a day (hover effects, list rows, tab switches, in-app route changes) | Remove, or cut to a near-invisible color or opacity change |
| Occasional (modals, drawers, toasts, expanding sections) | Standard motion |
| Rare or first-run (onboarding, success moments, a hero) | Where the delight budget lives |

Every moving thing must also name a purpose: feedback, spatial continuity, state change, preventing a jarring jump, explanation, or (rare tier only) delight. "It looks cool" on something seen all day is not a purpose. Functional data (tables, charts the user reads, numbers) does not re-animate on every mount or refresh; animate a number only when it shows a real change on a user action.

Marketing pages get more latitude: a hero entrance and an explanatory sequence can stay. Repeated scroll reveals on every section still fail, because the visitor sees the same trick on each block and fast scrollers wait for content.

## 2. Easing and duration

Pick by what the element does:
- Entering or leaving: ease-out (starts fast, feels responsive). Default when unsure.
- Moving or morphing on screen: ease-in-out.
- Hover or color change: plain `ease`.
- Constant motion (marquee, progress, a hold-to-confirm fill): `linear`.
- Never ease-in on UI that answers an action: it is slowest at the exact moment the user is watching. The owner's `--ease-in` token is for exits of larger surfaces only, and exits should be fast.

| Element | Duration |
|---|---|
| Press feedback | 100 to 160 ms |
| Tooltip, small popover | 125 to 200 ms |
| Dropdown, select | 150 to 250 ms |
| Modal, drawer | 200 to 500 ms |
| Section entrance (Expressive) | up to the `--dur-slow` token |
| Hero moment | `--dur-hero`, once per view |

Product UI stays under about 300 ms; a 180 ms dropdown feels more responsive than a 400 ms one. Closing is quicker and quieter than opening, and a close is never delayed. Overshoot belongs on entrances and moves only. Delay exists only to filter accidental triggers (a hover-to-open delay); trim duration before adding delay.

## 3. Physicality

- Never start from `scale(0)`; start from 0.9 to 0.97 with opacity 0. Nothing in the real world appears from nothing.
- Popovers and menus grow from their trigger (set `transform-origin` there); modals are not anchored to anything and stay centered.
- Press feedback is `scale(0.95 to 0.98)` on `:active`.
- Direction follows the user's mental model: forward moves content left (new content arrives from the right), back moves it right. Exits mirror their entry direction. Directional slides belong to hierarchical or ordered navigation, never to tab-to-tab switching, which has no depth to show.
- Asymmetry: slow where the user is deciding, fast where the system responds.

## 4. Choreography

House rules:
- **One signature moment per view.** Everything else supports it or stays still.
- **Order:** the background settles first, then the headline, then supporting text and media, then the call to action. Siblings stagger by `--stagger`; a whole sequence finishes within about 1.2 s.
- **Entrances are slower than exits:** enter with `--dur-slow` and `--ease-out`, leave with `--dur-fast` and `--ease-in`.
- **Reveal once,** as content enters the viewport. Do not replay on scroll-up unless the motion is tied to scroll position.
- **Never hold the main content back.** The largest element on first load (LCP) appears in its final place immediately. Animate around it, or use an effect that starts from visible, such as a highlight sweep.
- **Vary motion by content type:** headlines reveal by line or word, images by mask or a scale that settles, numbers count, lists stagger, backgrounds drift.
- **Animate cheap properties** (section 7). **Pointer effects only for fine pointers:** `@media (hover: hover) and (pointer: fine)`; touch gets a pressed state.

Added from Emil Kowalski's choreography rules:
- **Cast the elements before timing anything.** Lead (the one thing the user must notice: moves first, travels most), Support (follows with shorter, smaller motion), Decoration (fades in place or does nothing), Static (everything else, including containers whose content animates). Two leads is a hierarchy problem that motion cannot fix; say so.
- **One entrance per container.** If the panel slides in, its contents are already there. Animating a parent and then staggering its children makes the user wait through two entrances.
- **Relationships between pairs:** together (same object or moment), sequence (only when showing both at once would look broken, with the second starting just before the first ends), overlap (a stagger), or carry (animate the parent and let the children come along).
- **Stagger sizes:** product UI 30 to 80 ms between items with the total under about 300 ms, only the first few items of a long list; marketing and first-run moments 100 to 150 ms steps on 0.5 to 0.6 s entrances. No stagger on high-frequency or keyboard-opened UI. Do not make the stagger uniform: vary delay and distance by importance (the lead travels farthest, decoration fades in place).
- **Choreography never blocks interaction:** whatever is visible is clickable.
- **Exits are simultaneous and simpler;** do not reverse-stagger. An item that leaves stops taking space at once, so siblings close the gap while it fades.
- **Sub-animations of one component share a timing family,** so the component reads as one object (a drawer that opens in 500 ms and resizes in 200 ms looks like two).
- **Sync secondary motion to the event it belongs to** (the click, not the earlier hover), and let a repeat action skip the buildup.
- **Scale the duration by the size of the change** when a container resizes; a small jump with a long fade looks like a flicker.
- **Attention loops** (an idle wiggle that invites a tap) wait a few seconds before the first run, repeat rarely, and stop while the user interacts.

## 5. Interruption and springs

- CSS transitions retarget mid-flight; keyframe animations restart from zero. For anything triggered rapidly (toasts, toggles, hover in and out) or touched by a gesture, use transitions, WAAPI or springs, not keyframes. Animate from the current on-screen value, not from the target.
- Test sequences by triggering them again mid-flight: hover out halfway, press Next twice, switch menus while one is opening. Each run stops in-flight work before starting new work; nothing stacks. Rapid view switching must not leave two children mounted.
- Springs suit drag with momentum, alive elements and gestures a user may reverse. Keep bounce subtle (0.1 to 0.3; a duration-and-bounce form such as 0.5 s and 0.2 is a good start). Bounce at drag release only, none for a button-closed panel. Hand the release velocity to the spring. For decorative pointer-following, interpolate with a spring rather than tying a value straight to the pointer.
- For plain CSS, `--ease-spring` (a `linear()` curve) gives a settle with a small overshoot.

## 6. Gestures

- Track the finger or pointer 1:1 with no easing while dragging; release into a spring.
- Dismiss on distance (roughly 40 to 50 percent of the size) or on velocity (a flick faster than about 0.11 px per ms), whichever comes first.
- Rubber-band at edges: past a natural limit, move less the further the drag goes (friction, not a wall).
- Capture the pointer once the drag starts; ignore extra touches during a drag; set `touch-action`; hit targets at least 44 px; derive overlay opacity from drag progress.
- Provide non-drag alternatives (buttons) for anything draggable (WCAG 2.5.7).
- Set the transform on the dragged element itself, not through a CSS variable on its parent, which restyles every child.
- Verify on a real device; gestures cannot be judged from code.

## 7. Performance

- Animate `transform`, `opacity`, `clip-path`, and `filter` on small areas. Never loop `width`, `height`, `top`, `left`, `margin` or `padding`. Swap tiers: width to scale, top to translate, box-shadow growth to a pseudo-element opacity.
- Frame budget 16.7 ms (8 ms at 120 Hz). Never `transition: all`; list the properties. Keep animated blur under 20 px. No per-frame React state. `will-change` only after you have seen a problem, and only on elements that are about to animate.
- Motion that runs while the page is busy goes to CSS or WAAPI, which run off the main thread.
- Name the cause before fixing a slow animation (layout, paint, main-thread contention), then fix that.
- Accordion-style height animation is the accepted exception: short, and measured.

## 8. Reduced motion and input

- Reduced motion means gentler, not zero: keep opacity and color changes that aid comprehension, drop travel, parallax, loops, autoplay and smooth scroll. Every animated transition has a designed reduced form that communicates the same state change. Collapse a choreography (drop delays and movement, appear together) rather than shortening it. A sequence that is itself the explanation jumps between its frames.
- Also respect `prefers-reduced-transparency` (opaque glass) and `prefers-contrast`.
- Gate hover motion with `(hover: hover) and (pointer: fine)`; touch fires false hovers.
- Hover-to-display surfaces (tooltips, hover cards, hover menus) wait a short delay before showing so a pointer brushing past does not trigger them, and keep content a short moment after the pointer leaves so it does not flicker. Keyboard focus reveals at once with no delay; touch is never delayed. Within a group, moving to the next trigger shows it immediately. (Idea adapted from Astryx, MIT.)
- Motion carries meaning: loading and status stay understandable without animation. Settle without residual decorative activity.

## 9. Tuning and debugging

Run the motion at 2 to 5 times its duration, or step through it frame by frame in the browser's animation panel: check that colors crossfade cleanly, easing does not stop abruptly, `transform-origin` is right and coordinated properties stay in sync. Match personality to product: a dashboard should be crisp and fast, a playful consumer app can bounce more. Look again the next day; flaws invisible during work show up with fresh eyes. When feel cannot be judged from code, say so and name what to check on a device.
