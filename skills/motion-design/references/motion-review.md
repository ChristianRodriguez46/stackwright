# Motion review: `review` and `calm`

Load for `review <target>` and `calm <target>`. `review` reports and edits nothing. `calm` edits, but only to subtract or soften. Judgment adapted from Emil Kowalski's review and remove-animations skills (MIT), with the finding line and a scoring idea of our own.

## Contents
1. Reading the target
2. Sweep: where motion hides
3. The gate tree
4. Review table and findings
5. Motion score
6. calm: the subtract rules
7. Removal hazards
8. Report shape

## 1. Reading the target
Read the project's DESIGN.md intensity per area, the motion spec and tokens, and the stack. Build a frequency map of the animated surfaces first (how often does one person meet each?). A file target reviews that file; a folder, its animated files; a URL or recording needs the source for file:line evidence, otherwise label claims evidence-gap and ask browser-qa for the recording. `scripts/motion-scan.py <path>` gives candidate lines to confirm by reading; it finds patterns, not taste.

## 2. Sweep: where motion hides
Search for `transition`, `animation`, `@keyframes`, `transition: all`, `will-change`, `infinite`, `animate-` utilities, `IntersectionObserver`, `startViewTransition`, `animation-timeline`, and in JS libraries `motion.`, `animate(`, `whileInView`, `whileHover`, `AnimatePresence`, `gsap.`, `ScrollTrigger`. Typical culprits: fade-up on every section, hover scale on non-primary cards, looping pulses and glowing borders that are not loading indicators, charts that redraw from zero on each mount, numbers that count up on every page load, table rows that animate in, spinners and skeletons for work that finishes in under 300 ms.

## 3. The gate tree
Walk each animation through it and record the deciding branch.
1. Triggered by the keyboard, or seen hundreds of times a day? Remove.
2. On functional data the user reads or acts on? Remove, unless it shows a real change in value after a user action.
3. Can you name its purpose (feedback, spatial continuity, state change, preventing a jarring jump, explanation)? If not: rare or first-run moment, keep (delight budget); otherwise remove.
4. Seen dozens of times a day? Reduce to the near-invisible version.
5. Over budget (product UI above about 300 ms, or a slide or scale where a fade carries the same meaning)? Reduce.
6. Otherwise keep.

Also check the project's own intensity: motion above the area's intensity (a signature effect in a Quiet dashboard) is a finding even when it passes the tree.

## 4. Review table and findings
Group by element, ordered by how often users meet it. Each row:

| Location | Before | After | Why |
|---|---|---|---|
| `file:line` | what it does now (values) | the change, with values | the rule and the scenario |

Then each problem as the shared finding line:
`[Severity · confidence · type] location — what fails, in a concrete scenario → suggested fix`

Severity guide for motion:
- **Critical:** content invisible without JS or after a failed animation; autoplay motion over 5 s with no pause; flashing over 3 times a second; motion with no reduced-motion path on a vestibular trigger (parallax, large travel, zoom, spin); focus lost or blocked during an animation.
- **Major:** `transition: all`; animating layout properties in a loop; the LCP element held back by an entrance; animation on keyboard-triggered or high-frequency actions; no cleanup for a library animation (leaks on unmount); effect still running offscreen or in a hidden tab; keyframes on an interruptible element.
- **Minor:** wrong easing for the job (ease-in on an entrance), wrong origin, uniform stagger, durations outside the token set, missing `hover: hover` gate.
- **Nit:** token naming, unused keyframes.

Include a "Kept, and why" list of two to five animations that pass, so a review is never only a hit list. Things that cannot be seen from code (feel, real-device gestures, perceived speed) are listed as evidence-gap with what to check and where. Finish with `GATE: PASS`, `GATE: FIX <n> (round <k> of 3)` or `GATE: OPEN <n>`; stop after three rounds on one issue.

## 5. Motion score
Our own simple score, useful as a trend and a CI line, never as a verdict. Start at 100 and subtract: 15 per Critical, 8 per Major, 3 per Minor, 1 per Nit, floor 0. Report the number with the count of each severity and the date. Do not compare scores across projects; compare one project over time. A perfect score only means the checks found nothing, not that the motion is good.

## 6. calm: the subtract rules
Edit only to delete, reduce or remove orphaned code; never add motion, change a curve or retune a spring (list badly built keepers for `review`). Ask before removing a dependency, and respect a documented decision that explains why an animation exists. Reduce means a smaller version of the same motion:

| Today | Reduced to |
|---|---|
| Hover with scale, lift or shadow growth | Color or opacity change, 150 ms or less, plain ease |
| Slide or scale entrance on a frequent surface | Opacity only, about 150 ms |
| UI animation over 300 ms | 200 to 250 ms, same curve |
| Stagger over 80 ms per item or 300 ms total | Cap at about 30 ms per item, or fade the group as one |
| Infinite loop on a persistent element | Run once, or keep the static end state |

If reducing would leave motion too small to carry its purpose, delete it. Marketing pages keep one hero entrance and explanatory sequences. Do not delete the motion that bridges a jarring change (a toast that would teleport in, a panel that must show where it came from); removing it trades a slow interface for a disorienting one. When the owner says "too much" without a target, start with the sweep and propose the list before editing.

## 7. Removal hazards
Check before every deletion:
- **Hidden start states:** a reveal class at `opacity: 0`, `initial` props, or `animation-fill-mode: forwards` from 0. Delete the start state with the animation or the element stays invisible.
- **Code that waits for the animation:** `animationend` or `transitionend` listeners, exit-complete callbacks, timeouts sized to a duration. Remove the wait too.
- **Exit animations that delay unmount:** after the exit is gone the component unmounts at once; move whatever ran on exit-complete.
- **Layout animations hiding a jump:** removing them may expose a layout shift; keep the animation and report the shift.
- **Focus moved after motion:** move it immediately once the animation is gone.
- **Tests and selectors** that wait for animation classes.
After removals, delete the orphans (unused keyframes, empty wrappers, unused imports, token entries with zero references), then grep for every removed name.

## 8. Report shape
Write long reviews to `.studio/reports/<id>.md` or `motion-review.md` in the project's report folder; chat gets 5 to 10 lines. Include: scope, the frequency map, the review table, findings, kept list, score, evidence-gaps, GATE line, and next commands.
