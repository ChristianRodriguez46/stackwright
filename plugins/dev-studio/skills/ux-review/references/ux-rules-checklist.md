# UX rules checklist

Contents: 1 How to use · 2 Navigation (NAV) · 3 Interaction and controls (INT) · 4 Forms (FRM) · 5 Feedback and states (FBK) · 6 Layout and responsive (LAY) · 7 Touch (TCH) · 8 Type and content (TYP) · 9 Motion (MOT) · 10 Accessibility extras (ACC) · 11 Search, onboarding, data, AI (MSC) · 12 Output in the file:line style

## 1. How to use

This is pass 4 of an audit and the checklist for any code read. Each row is a rule, the failure to look for, and a default weight: **H** (usually Major), **M** (usually Minor), **L** (usually Nit). Raise a weight when the flaw sits on a main task or hits everyone; lower it on rarely visited pages with an easy workaround. Skip groups that do not apply (no forms, no search). Report only rules actually broken, as one finding line per cause with all locations. Rules with a WCAG twin say so; check the WCAG reference for the exact criterion and do not double count.

A rule is a prompt to look, not a law: if the product has a good reason, note `WAIVED <ID>: <reason>`.

## 2. Navigation (NAV)

| ID | Rule | Look for | Wt |
|---|---|---|---|
| NAV-01 | The current location is marked | Active nav item has no distinct style; breadcrumb missing on deep pages | M |
| NAV-02 | The browser back button works | Back leaves the app, skips a step, or breaks after a modal or filter change | H |
| NAV-03 | State is in the URL | Filters, tabs, search or steps cannot be bookmarked or shared; refresh resets | M |
| NAV-04 | Fixed bars do not cover content | First section hidden under a sticky header; anchor jumps land under it | M |
| NAV-05 | Anchors scroll to the right place | In-page links jump with no offset or lose the person's place | L |
| NAV-06 | Breadcrumbs only where depth justifies them | Breadcrumbs on a flat site, or missing at three levels or deeper | L |
| NAV-07 | Primary destinations are visible on mobile | Key pages only in an unlabeled hamburger; a bottom bar with more than five items | M |
| NAV-08 | Links go where their text says, and external links say so | "Learn more" with no context; surprise new tabs | M |
| NAV-09 | No dead ends | Error and empty pages with no way forward; a confirmation with no next step | H |

## 3. Interaction and controls (INT)

| ID | Rule | Look for | Wt |
|---|---|---|---|
| INT-01 | Every interactive element shows hover, focus, pressed and disabled states | Clickable items with no visible change; disabled looks like enabled | M |
| INT-02 | Focus is visible on every control, including inside dialogs | Outline removed with no replacement | H |
| INT-03 | Primary actions never depend on hover | Actions that appear only on mouse-over, unreachable on touch | H |
| INT-04 | Clickable things are real buttons or links | A div with a click handler; no keyboard activation | H |
| INT-05 | Submitting disables the control and shows progress | Double submit possible; no busy state | H |
| INT-06 | Destructive or irreversible actions are confirmed or undoable | Delete with no prompt and no undo | H |
| INT-07 | Confirmation text names the action and consequence; buttons are labeled with the action | "Are you sure? OK / Cancel" | M |
| INT-08 | Cursor and affordance match behavior | Pointer cursor on non-interactive items, or none on buttons | L |
| INT-09 | Disabled controls explain why | A grayed-out submit with no hint about what is missing | M |
| INT-10 | Modals are closable (Esc, close button, outside click where safe) and do not stack | A dialog that cannot be dismissed; dialog opened from a dialog | H |
| INT-11 | Toggles, tabs and switches show current state in more than color | Selected state differs only by hue | M |
| INT-12 | One clear primary action per view | Several equally loud buttons | M |
| INT-13 | Related controls are grouped and ordered by task | Settings scattered by implementation rather than purpose | M |

## 4. Forms (FRM)

| ID | Rule | Look for | Wt |
|---|---|---|---|
| FRM-01 | Every field has a visible label | Placeholder as the only label (vanishes on typing) | H |
| FRM-02 | Errors appear next to the field in text, specific, and linked to it | One top banner "form invalid"; red border only | H |
| FRM-03 | After a failed submit, focus goes to the error summary or first bad field | Focus stays on the button; screen reader hears nothing | H |
| FRM-04 | Validate when leaving a field, not on every keystroke and not only at submit | Errors shown while the person is still typing; or nothing until the end | M |
| FRM-05 | Right input type, keyboard and autocomplete | Text input for email, phone or numbers; autofill blocked | M |
| FRM-06 | Required and optional fields are marked | Mystery fields; "required" indicated by color alone | M |
| FRM-07 | Input is preserved after an error | The form clears on failure | H |
| FRM-08 | Do not ask twice for what you know | Address retyped for billing; email asked again after login | M |
| FRM-09 | Allow paste and password managers; offer show/hide for passwords | Paste blocked; no visibility toggle | H |
| FRM-10 | Ask only what the task needs | Fields with no clear use; phone number required for a newsletter | M |
| FRM-11 | Long forms are sectioned, show progress, and can be saved | One endless page; a timeout that discards entries | M |
| FRM-12 | Format hints are shown before the person guesses | Rules revealed only by rejection ("must contain...") | M |
| FRM-13 | Inputs look like inputs | Borderless fields that read as plain text | M |
| FRM-14 | Submit result is confirmed | Silent success; no message, no next step | H |
| FRM-15 | Text input respects composition and Enter semantics for languages with input editors | Enter sends a half-composed word | M |

## 5. Feedback and states (FBK)

| ID | Rule | Look for | Wt |
|---|---|---|---|
| FBK-01 | Slow work shows a loading state that holds the layout steady | Frozen UI; spinner that shifts everything when content arrives | H |
| FBK-02 | Long operations set expectations | "Loading..." for a minute with no estimate or cancel | M |
| FBK-03 | Empty states say what the area is, why it is empty and what to do | Blank panel; "No data" | M |
| FBK-04 | Errors give the cause and a way forward | "Error 500"; "Something went wrong" | H |
| FBK-05 | Success is confirmed briefly where the action happened | Nothing changes after save | M |
| FBK-06 | Transient messages (toasts) last long enough to read and do not hold the only copy of important information | Two-second toast with a critical error; toast that never leaves | M |
| FBK-07 | Multi-step flows show where you are and how many remain | No step indicator; surprise extra steps | M |
| FBK-08 | No-result searches suggest something | "0 results" and a blank page | M |
| FBK-09 | Network failure and offline are handled | App spins forever when the request fails | H |
| FBK-10 | Status updates reach assistive tech | Counts, saves and errors update visually only | H |
| FBK-11 | Content does not jump after load | Late images, ads or banners push the thing the person was about to tap | H |

## 6. Layout and responsive (LAY)

| ID | Rule | Look for | Wt |
|---|---|---|---|
| LAY-01 | Viewport meta is set correctly | Missing or zoom-disabling viewport | H |
| LAY-02 | No horizontal scroll at 320 px | Page wider than the viewport; fixed-width images; long unbroken strings (urls, ids) overflowing | H |
| LAY-03 | Full-height mobile sections account for browser bars | `100vh` hides the bottom button under the toolbar | M |
| LAY-04 | Fixed elements respect safe areas and do not stack up | Two sticky bars eating a third of a phone screen | M |
| LAY-05 | Text measure is bounded (about 65 to 75 characters) | Paragraphs spanning a wide desktop screen | M |
| LAY-06 | Tables adapt (scroll region or stacked cards) | Wide table breaks the page | M |
| LAY-07 | Overflow hidden is intentional | Clipped content, cut-off focus rings, hidden dropdowns | M |
| LAY-08 | Layering is controlled | Arbitrary huge z-index values; menus behind content | M |
| LAY-09 | Test at the common widths | Reviewed only on the developer's own screen (check 320, 375, 768, 1024, 1440) | M |
| LAY-10 | Collections of chips or tags wrap or disclose overflow | A single clipped row that hides values | M |
| LAY-11 | Layout survives long, short and missing content | Names, translations or empty values breaking cards | M |
| LAY-12 | Images scale with their container | Fixed pixel sizes overflowing small screens | M |

## 7. Touch (TCH)

| ID | Rule | Look for | Wt |
|---|---|---|---|
| TCH-01 | Targets are large enough: WCAG minimum 24x24 CSS px, house standard 44x44 for primary controls | Tiny icon buttons, small close boxes, dense link lists | H |
| TCH-02 | Targets have breathing room (about 8 px between) | Adjacent tiny links causing mis-taps | M |
| TCH-03 | Gestures have visible alternatives and do not fight system gestures | Swipe-only actions; edge swipes that trigger back | M |
| TCH-04 | Pull-to-refresh and similar only where useful | Accidental refresh while scrolling | L |
| TCH-05 | Touch feedback appears at once | No pressed state; a laggy tap | M |
| TCH-06 | Body text readable on phones (about 16 px) | Small gray text | H |
| TCH-07 | Reach: primary actions are reachable one-handed on large phones | Key button at the far top corner | L |

## 8. Type and content (TYP)

| ID | Rule | Look for | Wt |
|---|---|---|---|
| TYP-01 | Body line height about 1.5 or more | Cramped paragraphs | M |
| TYP-02 | A consistent type scale | Random sizes per screen | L |
| TYP-03 | Headings are clearly different from body text and in sequence | Heading levels skipped for looks; all text one size | M |
| TYP-04 | Text and background do not blend | Gray on gray (measure; WCAG 1.4.3) | H |
| TYP-05 | Font loading does not hide or shift text | Invisible text while loading; layout shift on swap | M |
| TYP-06 | Truncation is deliberate and recoverable | Essential meaning cut off with no way to see the rest | H |
| TYP-07 | Compact labels and badges carry meaning in text, not color alone | Status pill only red or green | M |
| TYP-08 | Dates, numbers and currency follow the person's locale; units explicit | Ambiguous 03/04/25; very long unformatted numbers | M |
| TYP-09 | Realistic content in demos; no placeholder text shipped | Lorem ipsum, "Click here", "Untitled" | M |
| TYP-10 | Wording is plain, specific and consistent (see owner's UX copy rules) | "Submit", "OK", mixed names for one thing | M |
| TYP-11 | Wrap long words in prose and flex children without breaking all text | Overlapping or clipped long strings | M |

## 9. Motion (MOT)

| ID | Rule | Look for | Wt |
|---|---|---|---|
| MOT-01 | Reduced-motion preference is honored in CSS and script | Parallax and scroll effects ignoring it | H |
| MOT-02 | Auto-advancing content has pause, previous and next controls and stops on focus or hover | Carousel that cannot be stopped | H |
| MOT-03 | Motion explains a change; it is not decoration everywhere | Everything animates on every scroll | M |
| MOT-04 | Feedback animations are quick enough to feel responsive; shared timing tokens | Long fades before a response appears | M |
| MOT-05 | Interrupted animations settle in a correct final state | Correctness depends on an animation end event firing | M |
| MOT-06 | Autoplay video is off by default, has controls and captions | Sound or motion on load | M |
| MOT-07 | Continuous animation only for loading | Looping decoration pulling attention from the task | L |
| MOT-08 | Animate cheap properties (transform, opacity) | Layout properties animated causing jank | L |

(Taste in motion belongs to motion-design; here only usability and safety.)

## 10. Accessibility extras (ACC)

These are fast code-read checks; the full criteria are in `wcag-22-aa.md`.

| ID | Rule | Look for | Wt |
|---|---|---|---|
| ACC-01 | Icon-only buttons have an accessible name | `<button><svg/></button>` with no label | H |
| ACC-02 | Native semantics before ARIA | Div soup; `role="button"` on a div with no keys | H |
| ACC-03 | A skip link on navigation-heavy pages | None | M |
| ACC-04 | Error and status messages are announced | Visual-only validation | H |
| ACC-05 | Sticky UI does not hide the focused element | No scroll padding behind a fixed header | H |
| ACC-06 | Drag has an alternative | Reorder by drag only | H |
| ACC-07 | Help is in a consistent place | Contact link moves between pages | M |
| ACC-08 | Sign-in works with password managers and paste | Blocked paste; code retyping | Critical if no alternative |
| ACC-09 | Counters and badges announce a full phrase | Bare number "3" announced; every badge a live region | M |
| ACC-10 | Interactive pills and chips are real buttons with pressed state | Clickable div; action only on hover | H |
| ACC-11 | Text survives larger spacing and zoom | Fixed-height boxes clipping text | H |
| ACC-12 | Language attribute set; titles unique | Missing `lang`; every page "Home" | M |

## 11. Search, onboarding, data, AI (MSC)

| ID | Rule | Look for | Wt |
|---|---|---|---|
| MSC-01 | Search suggests as people type where the corpus is large | Must type everything and press Enter | L |
| MSC-02 | Search keeps the query and filters visible with the results | Query disappears; filters hidden | M |
| MSC-03 | Onboarding can be skipped and revisited | Forced linear tour | M |
| MSC-04 | First run shows value before asking for much | Account wall before any benefit | H |
| MSC-05 | Bulk actions exist where lists are long | Row-by-row only for repeated work | L |
| MSC-06 | Streamed or slow AI output shows progress | A bare spinner for ten seconds | M |
| MSC-07 | AI-generated content is labeled and has a way to correct or retry | Presented as human; no feedback path | H |
| MSC-08 | Consent and cookie controls are as easy to refuse as accept | "Reject" hidden or a dark pattern | H |
| MSC-09 | Third-party embeds and chat widgets do not trap or cover content | Chat bubble over the submit button | M |

## 12. Output in the file:line style

When a source file is available, cite it as `path:line` with the rule ID and a short scenario, one per line, grouped by file. This keeps fixes mechanical for ui-build:

```
src/components/Field.tsx:34 — [Major · high · confirmed] FRM-01 placeholder is the only label; once typing starts the person cannot tell which field this is → add a visible <label>
src/styles/base.css:12 — [Major · high · confirmed] INT-02 `*:focus { outline: none }` removes focus for every control; keyboard users lose their place → use :focus-visible with a 3:1 ring
```

For screenshots, cite screen name and width instead of a line. Never claim a file:line you did not read.
