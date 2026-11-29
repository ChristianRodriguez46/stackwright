# WCAG 2.2 AA review

Contents: 1 Procedure · 2 What automation catches and what it does not · 3 Criteria by what you check · 4 The 2.2 additions · 5 Keyboard, focus and skip-link patterns · 6 Cannot test here · 7 Report format

WCAG 2.2 AA includes all of 2.1 AA and 2.0 AA. Conformance applies to whole pages; components support it. Do not quote legal conclusions: the standard that law cites varies by place and changes, so say "building to 2.2 AA covers the common benchmarks" and tell the owner to re-check legal wording for their market. The owner's `DESIGN_STANDARDS.md` §7 is the house version of this list and wins on conflicts (for example its 44x44 target for primary controls, which is stricter than WCAG's 24x24).

## 1. Procedure

1. **Automated baseline.** Use the axe results from browser-qa (tags wcag2a, wcag2aa, wcag21a, wcag21aa, wcag22aa, best-practice; both color schemes; 375 and 1280; dialogs scanned while open). If none exist, request `/browser-qa check <url>`. Serious or critical issues fail unless in an allowlist entry that has `rule`, `selector`, `reason` and `approvedByOwner: true`. Moderate and minor are reported, not failed.
2. **Keyboard pass** (section 5).
3. **Structure and names:** headings, landmarks, labels, accessible names for custom controls, language, page titles.
4. **Contrast and non-text:** measure text, UI parts and focus rings (a script or the browser-qa scan; do not eyeball borderline pairs).
5. **Reflow, zoom, spacing:** 320 px wide, 200 percent zoom, wider text spacing.
6. **Forms and errors:** labels, error text and linkage, status announcements, no re-entry, accessible authentication.
7. **Motion and time:** reduced motion, pause for moving content, no flashing, session timeouts.
8. **Manual list** for what cannot run here (section 6).

Record each criterion as pass, fail, or not tested, with the page or file:line and the method (code read, scan, observed).

## 2. What automation catches and what it does not

Automated scans can usually detect: missing alt attributes, missing form labels, empty buttons and links, some contrast failures (not over images or gradients), duplicate ids, missing document language, missing page title, invalid ARIA attributes, missing landmarks. They usually cannot judge:

- whether alt text is accurate, or whether a decorative image is correctly hidden
- logical focus order, keyboard traps, focus hidden under sticky bars
- whether link and button text makes sense out of context
- whether an error message helps, or is announced
- reading order versus visual order, meaningful sequence
- target size in context and spacing exceptions
- drag-only interactions, timeouts, motion safety, flashing
- screen reader experience: names, roles, states and announcements in practice

Treat a clean scan as "nothing found by the tool", never as "accessible".

## 3. Criteria by what you check

Level A and AA items that come up in ordinary web apps. Tag: [A] automatable in part, [H] needs a human.

**Text alternatives and media**
- 1.1.1 Images: meaningful ones have a text alternative; decorative ones have empty alt. [A+H]
- 1.2.x Video and audio: captions for prerecorded video, text or audio description where meaning is visual. [H]

**Structure**
- 1.3.1 Headings in order and used for structure; lists, tables with headers; labels tied to inputs; landmarks. [A+H]
- 1.3.2 Reading order in the source matches the meaning. [H]
- 1.3.4 Not locked to one orientation. [H]
- 1.3.5 Autocomplete tokens on personal-data fields. [A]

**Seeing and hearing**
- 1.4.1 Color is not the only signal. [H]
- 1.4.2 Audio that plays on its own for more than three seconds can be stopped. [H]
- 1.4.3 Text contrast 4.5:1 (3:1 for large text: 24 px, or 18.66 px bold). Over images, glass or video, measure against the worst region behind the text. [A in part]
- 1.4.4 Text resizes to 200 percent without loss. [H]
- 1.4.5 Real text, not images of text. [H]
- 1.4.10 Reflow at 320 CSS px wide with no two-direction scrolling (except data tables, maps, toolbars that truly need it). [H]
- 1.4.11 Non-text contrast 3:1 for input borders, icons that carry meaning, focus rings, chart marks. [H]
- 1.4.12 Text spacing overrides (line height 1.5, paragraph spacing 2x, letter spacing 0.12em, word spacing 0.16em) cause no clipping or overlap. [H]
- 1.4.13 Hover/focus popups: dismissible, hoverable, persistent. [H]

**Keyboard and focus**
- 2.1.1 Everything works by keyboard. 2.1.2 No keyboard trap. 2.1.4 Single-key shortcuts can be turned off or remapped. [H]
- 2.4.1 A way to skip repeated blocks (skip link or landmarks). [A+H]
- 2.4.3 Focus order is meaningful. [H]
- 2.4.7 Focus is visible. [A+H]
- 2.4.11 Focus not obscured (AA, new in 2.2). [H]

**Navigation and orientation**
- 2.4.2 Page titles unique and descriptive. [A+H]
- 2.4.4 Link purpose clear from text or context. [H]
- 2.4.5 More than one way to find pages in a multi-page site. [H]
- 2.4.6 Headings and labels describe their topic or purpose. [H]

**Pointer, motion and time**
- 2.2.1 Time limits can be extended or turned off. 2.2.2 Moving or auto-updating content that lasts over five seconds can be paused. [H]
- 2.3.1 No more than three flashes in any second. [H]
- 2.5.1 Path-based gestures (swipe, pinch) have a single-pointer alternative. 2.5.2 Pointer cancellation: actions fire on release, can be aborted. 2.5.3 Visible label text is part of the accessible name. 2.5.4 Motion-triggered actions have an alternative. [H]
- 2.5.7 Dragging alternative (new in 2.2). 2.5.8 Target size (new in 2.2). [H]

**Understanding**
- 3.1.1 Page language set. 3.1.2 Language of parts when it changes. [A+H]
- 3.2.1 Focus does not trigger a context change. 3.2.2 Input does not trigger a context change without warning. [H]
- 3.2.3 Consistent navigation. 3.2.4 Consistent identification. [H]
- 3.2.6 Consistent help (new in 2.2). [H]
- 3.3.1 Errors identified in text. 3.3.2 Labels or instructions. 3.3.3 Error suggestion. 3.3.4 Error prevention for legal, financial and data actions: reversible, checked or confirmed. [H]
- 3.3.7 Redundant entry (new in 2.2). 3.3.8 Accessible authentication, minimum (new in 2.2). [H]

**Robust**
- 4.1.2 Name, role, value for every control. Use native elements first. [A+H]
- 4.1.3 Status messages announced without moving focus (saved, count of results, errors). [H]

## 4. The 2.2 additions at AA

How to check each, and a typical failure:

| Criterion | Check | Typical failure |
|---|---|---|
| 2.4.11 Focus not obscured (minimum) | Tab through the page with a sticky header, cookie bar or chat widget present; the focused item must not be fully hidden | Tabbing down a long form slides the focused field under a fixed header. Fix with scroll padding equal to the header height and by moving or dismissing persistent overlays |
| 2.5.7 Dragging movements | Every drag has a click, button or menu alternative | A kanban board only reorders by drag; add "Move to..." controls |
| 2.5.8 Target size (minimum) | Pointer targets at least 24x24 CSS px, or enough space around smaller ones (a 24 px circle centered on it touches no other target), or inline in text, or essential | Icon buttons packed 16 px apart in a toolbar. The house standard for primary touch controls is 44x44 |
| 3.2.6 Consistent help | Help or contact links appear in the same relative place on every page where they appear | Contact link in the footer on some pages and the header on others |
| 3.3.7 Redundant entry | Information already entered in the same flow is prefilled or selectable | Shipping address typed again for billing with no "same as shipping" |
| 3.3.8 Accessible authentication (minimum) | Login does not depend on remembering, transcribing or solving a puzzle, unless an alternative exists; paste and password managers allowed | Password field blocks paste; a code must be retyped from another screen with no copy option |

Removed in 2.2: 4.1.1 Parsing is obsolete, do not report it. Focus appearance (2.4.13) and enhanced focus-not-obscured (2.4.12) are AAA; apply them as advice, not as AA failures, unless the owner's house standard demands them.

## 5. Keyboard, focus and skip-link patterns

Run or request these; check the expected results.

- **Tab order:** Tab moves through controls in visual order by accessible name; Shift+Tab reverses; Enter or Space activates every control; no dead stops and no trap. Custom widgets use arrow keys inside and Tab to leave.
- **Visible focus:** after each Tab the focus indicator is visible, not removed (`outline: none` without a replacement is a fail) and has at least 3:1 contrast against what is next to it.
- **Not obscured:** the focused element is not hidden by a sticky header or footer (2.4.11).
- **Skip link:** the first Tab stop on pages with repeated navigation, visible when focused, and moves focus to the main region.
- **Dialogs:** focus moves into the dialog on open, stays inside, Esc closes, and focus returns to the control that opened it. After a flow step or a closed dialog, focus never lands on `body`.
- **Route changes** in single-page apps: the new view's heading or main region receives focus or is announced, and the page title updates.
- **Menus, tabs, accordions:** states exposed (expanded, selected), arrow-key behavior consistent with the pattern.
- **Errors:** after a failed submit, focus goes to an error summary or the first invalid field, and each error is linked to its field.

## 6. Cannot test here

State these in every a11y report as owner-run manual checks, never as passes:

- real screen readers (NVDA with a browser on Windows; VoiceOver on macOS and iOS; TalkBack on Android) on the main flow and each custom widget, with a short checklist of keys to press and what should be announced
- Safari and Firefox engines if the report ran in one browser
- true browser zoom and OS text scaling, high-contrast and forced-colors modes
- real touch feel, switch or voice control
- the live deployment if only a local build was reviewed
- color perception and cognitive judgment beyond what the checks cover

## 7. Report format

```markdown
## Accessibility audit: <name>   Standard: WCAG 2.2 AA   Date: <date>
Issues: X (Critical X · Major X · Minor X)   Evidence: <scan, code read, observed>
| # | Issue | Criterion | Severity | Fix |
### Contrast   | Element | Foreground | Background | Ratio | Required | Pass |
### Keyboard   | Element | Tab order | Enter/Space | Esc | Arrows |
### Criteria   | Criterion | Result | Where | Method |   (pass / fail / not tested)
### Screen reader (owner-run)   | Element | Expected announcement | Result |
### Priority fixes   1. 2. 3.
### Not tested
```
Severity guide for a11y: Critical when a main task is impossible for a group (keyboard trap, unlabeled primary control, auth that blocks paste with no alternative); Major for an AA failure on a main path; Minor for AA failures on rare paths with workarounds; Nit for best-practice advice.
