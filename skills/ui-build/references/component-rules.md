# Component rules

The floor every component and page meets, whatever library it comes from. visual-design owns how things look; this file is what must exist and work. Accessibility depth (full WCAG audit, screen reader passes) belongs to ux-review; the parts below are what the code must already get right.

## Contents
1. The state table
2. Icons
3. Accessibility floor in code
4. Forms and validation
5. Data regions: loading, empty, error
6. State copy
7. Simple transitions (where ui-build stops)
8. Responsive behavior
9. Component documentation block

## 1. The state table

Every interactive component defines all of these. Missing one is a defect, not a polish item.

| State | Must have |
|---|---|
| Default | -- |
| Hover | Visible change, pointer devices only (`@media (hover: hover)`) |
| Focus-visible | A clear ring from the focus token, at least 3:1 against its surroundings; never removed without a replacement |
| Active / pressed | Visible change |
| Disabled | Clearly inactive; not focusable unless it explains why it is disabled (tooltip or helper text) |
| Loading | A skeleton for content on its way; a spinner only inside a button; double submit prevented |
| Error | Message near the field, linked with `aria-describedby`, plus `aria-invalid` |
| Empty | Empty-state copy plus the next action |

## 2. Icons

- No emojis as icons or decoration.
- One icon library per project (the project's `iconLibrary`; Lucide by default). Never mix sets.
- Size 20 to 24 px in UI, 16 px in dense contexts; color through `currentColor`; one stroke width.
- Primary navigation pairs each icon with a visible label. Icon-only controls get `aria-label`; a `title` alone is not enough, since touch and keyboard users never see it.
- Decorative icons: `aria-hidden="true"`. An icon button is still a target of at least 24 by 24 CSS px (44 by 44 for primary touch targets).
- Licenses: Lucide is ISC (some Feather-derived icons MIT); Heroicons and Tabler are MIT. No UI credit needed; the license text goes in CREDITS.md and any package that bundles the icons.

## 3. Accessibility floor in code

- Structure in markup: headings in order, lists, landmarks (`header`, `nav`, `main`, `footer`), tables with headers. `<html lang>` set; a unique `<title>`.
- Native elements first. A clickable thing is a `button` or `a`, never a `div` with `onClick`. ARIA only when nothing native fits, and then name, role and value are all exposed.
- Every input has a visible `label`; a placeholder is not a label. Personal-data inputs carry the right `autocomplete`.
- Keyboard: everything works by keyboard, no traps. Modals trap focus while open and return it on close. Focus order follows visual order. A focused element is not hidden behind a sticky header.
- Contrast: text 4.5:1 (3:1 large); UI parts and icons that carry meaning 3:1. Color is never the only signal.
- Targets: 24 by 24 px minimum; 44 by 44 for primary touch targets (house standard).
- Status messages (saved, errors, result counts) are announced through `role="status"` or `aria-live`.
- Anything dragged also has a single-pointer alternative. Auto-moving content over 5 seconds can be paused.
- Dialog, Sheet and Drawer have titles. Links have meaningful text ("View invoice", not "Click here").
- Allow paste and password managers in password fields; do not ask users to re-enter data already given in the flow.

## 4. Forms and validation

1. Native `form` element with a real submit button; Enter submits.
2. One `label` per control, tied by `htmlFor`/`id` (or the library's field primitive). Group related radios and checkboxes in a `fieldset` with a `legend`.
3. Mark required fields in the label, in text; say so once at the top if most fields are required.
4. Validate on blur first, then on change once a field has shown an error. Never validate while the user is still typing their first pass.
5. On submit with errors: show an error summary or move focus to the first invalid field, and keep the user's input.
6. Each error: near the field, `aria-describedby` on the control, `aria-invalid="true"`, text that says what is wrong and what is allowed ("Title is too long. Use 120 characters or fewer."). Color is never the only signal.
7. Submit: disable and show pending state; prevent double submit; on success confirm briefly and say what happened; on failure keep the data, show the error from the server, offer retry.
8. Destructive or legal or financial actions: a review or confirm step, or an undo, with action-labeled buttons.
9. In a shadcn project use the field primitives: the field group for layout, `data-invalid` on the field plus `aria-invalid` on the control, `data-disabled` on the field plus `disabled` on the control, input group primitives for adornments, a toggle group for 2 to 7 options instead of looped buttons.
10. The validation library follows the project (React Hook Form with Zod is the common pairing). Server-side validation is dev-studio's; ask for the error shape and render it.

## 5. Data regions: loading, empty, error

Each region that loads data (a table, a list, a card grid, a chart) has all of:
- **Loading:** a skeleton shaped like the content so nothing shifts; a spinner only inside a button. Reserve space.
- **Empty:** says what this is, why it is empty and how to start, with a button for the next action. Distinct from a "no results for this filter" state, which offers to clear the filter.
- **Error:** says what happened, why if known, and how to fix; offers retry; keeps stale data visible when it exists.
- **Partial or slow:** a long import shows what is happening ("Importing 1,200 rows... this can take a minute").
- **Edge data:** very long text (truncate with a tooltip or wrap), 100+ items (paginate or virtualize), missing fields, zero and one item.

## 6. State copy

Write from the user's side, sentence case, active voice, plain verbs. If the project has a voice card (visual-design `copy`), it wins over these patterns.

| Pattern | Formula | Example |
|---|---|---|
| Button | Verb + outcome | "Save changes", "Create account" (not "Submit", "OK") |
| Same verb through a flow | Button and result agree | "Publish" then "Published" |
| Error | What happened, why, how to fix | "Payment declined. Your bank declined the card. Try another card or contact your bank." |
| Field error | What is wrong + what is allowed | "Title is too long. Use 120 characters or fewer." |
| Empty | What this is, why empty, how to start | "No projects yet. Create a project to start tracking work." + [Create project] |
| Confirmation | Name the action and the consequence | "Delete 3 files? This can't be undone." [Delete files] [Keep files] |
| Loading | Set expectations | "Importing 1,200 rows... this can take a minute." |
| Success | Confirm briefly | "Invite sent to the team." |

Tone: success pleased but not over the top; error calm and specific, no apology, never vague; warning clear and actionable. Allow 30 to 40 percent text expansion; no sentences built from concatenated fragments; format dates, numbers and currency by locale. Never write fake testimonials or metrics as content.

## 7. Simple transitions (where ui-build stops)

ui-build may add: color, background, border, opacity and small transform changes on hover, press, focus, expand or collapse, using the project's motion tokens (duration and easing variables). Rules: never `transition: all`; animate only transform and opacity when you can; honor `prefers-reduced-motion` (keep the state change, drop the movement); no motion on high-frequency actions. Anything more (scroll reveals, stagger, page or view transitions, gestures, parallax, 3D, shader backgrounds, an effect-library component) is `/motion-design`: leave a marked slot and hand off.

## 8. Responsive behavior

Mobile-first. Test at 320 or 375 and 1280. No horizontal scroll at 320; text resizes to 200 percent. Tables become cards or scroll inside a labeled region. Sticky headers must not cover focused elements. Use container sizes from tokens rather than ad hoc pixel widths.

## 9. Component documentation block

For design-system and library work, a component carries this (a README section, a story file or a comment block):
- Variants and when to use each; props (type, default, description)
- States (the table above, with the visual and the behavior)
- Accessibility: role, keyboard (Tab, Enter, Space, Esc, arrows), what a screen reader announces
- Do and don't; a code example
- For effect components, the weights it supports (motion-design owns the weights)
