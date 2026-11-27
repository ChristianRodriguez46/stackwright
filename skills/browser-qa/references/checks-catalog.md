# Checks catalog (what each line in the report means)

Load this to interpret or extend a `check` or `responsive` report, to write findings, or to explain a FAIL to the owner. Contents: statuses, the check table, keyboard rules, what cannot be tested here, finding examples, capped rounds.

## Statuses

- PASS: measured, within the rule.
- FAIL: measured, breaks a rule the owner's Definition of Done lists. Blocks the gate.
- WARN: a signal worth a look, not a rule break (small-but-allowed targets, rAF activity, estimates).
- SKIP: not run, with the reason on the line (axe missing, no trigger selector, headless limit).
The last line is one verdict: `RESULT: PASS|FAIL (...) · TIER-RAN ...`.

## Check table (qa-pass.mjs)

| Check | Rule | FAIL when |
|---|---|---|
| console | Auto-fixture: no console error or warning on load | any error or warning message |
| pageerror | no uncaught exception | any |
| request-failed | every request completes | any `requestfailed` (blocked off-origin calls are counted under off-origin, not twice) |
| http-status | no 4xx/5xx for any resource, including favicon | any status 400 or more |
| off-origin | only the page's own origin (plus `--allow-origin`) is contacted; others are aborted so nothing leaves the machine | any other origin requested |
| overflow-x | no sideways scroll at 320, 375, 1280 | content reaches past the viewport width |
| tap-size | controls at least 24x24 CSS px (WCAG 2.5.8 AA); links inside sentences are exempt | any under 24 |
| tap-44 | primary targets 44x44 (mobile only) | WARN only; the script cannot tell which are primary |
| collision | two controls should not overlap | WARN only (can be intentional stacking) |
| equal-edges | non-full-width blocks have equal left and right gaps on phones | WARN only |
| img-alt | every `img` has an `alt` attribute (empty is fine for decoration) | missing attribute |
| input-label | every field has a label, `aria-label` or `aria-labelledby`; a placeholder is not a label | any without |
| doc-basics | `lang` and a non-empty `title` | either missing |
| focus-visible | after each Tab (first N stops) the focused element has a non-`none` outline or box-shadow | any stop without |
| skip-link | first Tab stop is an in-page link | WARN if not (some pages do not need one) |
| axe | tags wcag2a, wcag2aa, wcag21a, wcag21aa, wcag22aa, best-practice; fail on serious or critical not on an owner-approved allowlist | any unexplained; SKIP when axe-core does not resolve |
| reduced-motion | two shots 1 s apart are identical under `prefers-reduced-motion: reduce` | they differ |

Allowlist entry (file passed with `--allowlist`): `{ "rule": "color-contrast", "selector": "#hero .badge", "reason": "decorative, text duplicated below", "approvedByOwner": true }`. An entry without `approvedByOwner: true` or a reason is ignored. Record each as `WAIVED <rule>: <reason>` in the report.

## Beyond the script (do these by hand with rung 1 or 3, or list as evidence-gap)

- Keyboard order: Tab through and compare with the visual order; Shift+Tab reverses; no trap; Enter or Space activates each control; Escape closes dialogs and focus returns to the opener, never to `body`.
- Focus contrast: the ring has at least 3:1 against what it sits on, and the focused element is not hidden under a sticky header (2.4.11). The script checks that a ring exists, not its contrast.
- Zoom: 200% browser zoom and text-only scaling. Reflow at 320 is covered; true zoom needs a person.
- Dark and forced-colors: run `--schemes light,dark` for the first; `set-forced-colors active` in playwright-cli for the second.
- Privacy (browser-observable): with a fresh profile, nothing non-essential loads before consent; Reject is as easy as Accept; a cookie settings link exists; fonts are self-hosted; embeds are click-to-load; CDN scripts carry SRI. Read `requests-<viewport>.json` for this.
- Storage edge cases: clear storage, reload mid-flow, corrupt a stored value (`localstorage-set`), block an image with `route`.

## Cannot be tested here (say so in every report, as owner-run checks)

Real screen readers (NVDA, VoiceOver, TalkBack); Safari and Firefox engines; real frame rates and touch feel on a device; true browser zoom and OS text scaling; color perception and contrast of images or gradients; the live deployment; game feel. Hidden-tab pausing is also not testable headless.

## Finding lines

Use the shared line: `[Severity · confidence · type] location — what fails, in a concrete scenario → suggested fix`. Evidence is the report line plus a screenshot path.
- `[Major · high · confirmed] /pricing @375 — the comparison table runs 265px past the viewport, so a phone user must scroll sideways to read the third plan → wrap the table in an overflow-x container or stack rows below 480px`
- `[Major · high · confirmed] /contact @1280 — "Email" input has only a placeholder; a screen reader announces an unnamed field → add <label for="email">`
- `[Minor · medium · likely] /home @375 — the icon buttons measure 32x32 (above the 24 minimum, under the 44 preferred for primary actions) → raise to 44 if these are primary`
Severity guide: Critical = the flow cannot be completed or data is lost; Major = a gate rule fails (Definition of Done) or a main flow is degraded; Minor = a rule is bent with a workaround; Nit = polish. Usability and WCAG judgment beyond these automated facts goes to ux-review with this report as evidence; taste goes to visual-design.

## Capped rounds

A check-and-fix loop runs at most 3 rounds on the same issue. After round 3 with the issue still open, stop and report it as unresolved with the three attempts listed. Never loosen a check to make it pass; waive on the record or fix the page.
