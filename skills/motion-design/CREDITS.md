# Credits

Everything in this skill is written in our own words. No sentence from a source repository survives intact, and no third-party code, recipe values or component source is bundled. Sources and what each one contributed:

## Original material (the backbone)
| Source | What it gave |
|---|---|
| `MOTION_AND_EFFECTS.md` (original guide) | Intensity and weight dials, the rules for weights, motion tokens, choreography rules, the motion spec table, the effect catalog, skeletons and loading states, the glass ladder, the depth and 3D ladder with Blender `bpy` rules, assets, libraries for plain HTML, platform support and motion QA. Kept close to the owner's wording in `references/weights-and-tokens.md`, `effect-catalog.md`, `loading-and-skeletons.md`, `glass-and-3d.md`, `view-transitions-and-scroll.md` (platform table), `libraries.md` and `motion-qa.md`. Spelling and gender references normalized. |

## Third-party repositories
| Repository | License | Ideas adapted |
|---|---|---|
| emilkowalski/skills | MIT, copyright 2026 Emil Kowalski | The frequency gate and the "remove it" gate tree; easing and duration guidance and the stronger curve set; physicality (no scale from zero, origin-aware popovers, press scale); interruption (transitions over keyframes, springs); gesture rules (1:1 tracking, velocity dismissal, rubber-banding, pointer capture); choreography (casting lead, support, decoration, static; one entrance per container; stagger sizes; exits; sync to the right event); performance rules; reduced motion as "gentler, not zero"; the before / after / why review table; the subtract-only `calm` rules and removal hazards; small-UI element values; masking a crossfade with a small blur. All rewritten and merged with the owner's rules in `choreography-and-product-ui.md`, `effect-catalog.md` and `motion-review.md`. His blog posts and animations.dev are separate works and are not used. |
| greensock/gsap-skills | MIT, copyright 2026 GreenSock | `matchMedia` for reduced motion, `useGSAP` and `ctx.revert()` cleanup, `contextSafe`, SSR cautions, framework cleanup patterns, ScrollTrigger and SplitText pitfalls, Flip use. Rewritten in `full-weight-gsap.md`. The repo's "recommend GSAP by default" steer is dropped; GSAP stays a Full-weight option. The skill tells the owner to re-check the GSAP license page on gsap.com and never to bundle GSAP in a distributed library. GSAP itself is not bundled. |
| vercel-labs/agent-skills (react-view-transitions) | Declared MIT; no LICENSE file or copyright holder in the repo | Ideas only, reworded: animate only what communicates something, the priority order of patterns, directional slides only for hierarchical or ordered navigation, `default="none"`, the placement rule, shared-element pitfalls, transition types and the back-button caveat, reduced-motion block. No sentence or code copied. In `view-transitions-and-scroll.md`. |
| meta/astryx | MIT, copyright 2026 Meta Platforms, Inc. | Motion design principles (meaning over decoration, reduced motion keeps meaning), and the hover-to-display delay and exit guard idea, in `choreography-and-product-ui.md` section 8. No endorsement implied. |
| transitions.dev | Custom license (use allowed; redistributing a substantial part as a library or kit is not) | **Ideas only; nothing copied, no values, no recipes, no paraphrased text.** General doctrine that closing is quicker than opening, usage-named tokens, a review-only verb and a numeric score inspired the `calm` and `review` design and our own motion score (our own formula). The skill points the owner to the official site, transitions.dev, for example ideas, free tier only. |
| DavidHDev/react-bits | MIT + Commons Clause | Component names and install commands only (`references/libraries.md`), plus the offscreen-pause, live reduced-motion and resource-cleanup checks to run after installing. No component source is included, and the skill warns that the components may not be redistributed in a kit or library. |

## Standards
- WCAG 2.2 success criteria 2.2.2 (pause, stop, hide), 2.3.1 (three flashes), 2.5.7 (dragging movements), W3C.
- CSS Animations, View Transitions, Scroll-driven Animations and `@starting-style` specifications (W3C CSSWG); support notes should be re-checked on MDN or caniuse.

## Not bundled
No fonts, images, models, HDRIs, textures or third-party code ship with this skill. Poly Haven and Kenney (CC0) are recommended sources; each project records the assets it uses in its own `CREDITS.md`.
