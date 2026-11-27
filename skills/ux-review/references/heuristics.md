# Heuristics, principles and cognitive load

Contents: 1 How to use · 2 The ten usability heuristics (H1 to H10) · 3 Design principles (N1 to N6) · 4 Cognitive load checklist · 5 Reporting

## 1. How to use

Walk the main tasks screen by screen. For each screen, ask the question under each heuristic and note only real hits. Tag findings with the code (`H5`) so fixes and waivers can name them. Each entry gives the question, what to look for, and a concrete failure scenario to model your findings on. Several heuristics overlap; tag the one that explains the cause best and mention others only if they change the fix.

## 2. The ten usability heuristics

**H1 Visibility of system status.** Does the product say what is happening and where I am?
Look for: loading and progress states, saved/sent confirmation, current page marked in nav, step indicators, upload progress, disabled-because-busy buttons.
Fails: a person taps "Send" on a slow connection, nothing changes for four seconds, they tap again, and the message goes twice.

**H2 Match with the real world.** Does it speak the person's language, in their order?
Look for: internal jargon, developer error text, labels named after the database, unfamiliar icons with no text, dates and units in the wrong convention for the audience.
Fails: a settings page for a bakery owner offers "Webhook endpoints" and "Sync tokens" and nothing says "Order notifications".

**H3 User control and freedom.** Can I back out, undo, or leave?
Look for: cancel in every multi-step flow, undo after destructive actions, working browser back button, closable dialogs, edit-before-submit, a way out of onboarding.
Fails: a six-step wizard has no Back; a mistake in step 2 means closing the tab and losing steps 3 to 5.

**H4 Consistency and standards.** Do the same things look and act the same, and do they follow conventions people know?
Look for: one word per action across the product, consistent button placement and style, links that look like links, platform conventions (logo goes home, magnifier means search).
Fails: "Remove", "Delete" and "Discard" all mean the same action in three places, and one of them is permanent.

**H5 Error prevention.** Does the design stop the mistake before it happens?
Look for: constraints and input types, sensible defaults, confirmation for destructive or costly actions, double-submit guards, warnings about consequences, unsaved-change prompts.
Fails: a date field accepts free text, so "next tuesday" is saved as an invalid value and the booking silently fails.

**H6 Recognition rather than recall.** Is what I need in front of me, or must I remember it?
Look for: visible options, labels on icons, recent items, autocomplete, context carried between steps, instructions that stay visible while typing.
Fails: a payment step asks for the "plan code" shown two pages earlier and nowhere on this one.

**H7 Flexibility and efficiency of use.** Does it serve both first-timers and repeat users?
Look for: shortcuts, bulk actions, saved defaults, search, remembered preferences, skip-intro paths.
Fails: a power user must open six menus to apply the same label to forty rows, one at a time.

**H8 Aesthetic and minimalist design.** Does every element earn its place on this screen? (Judge clutter and focus here; judge taste in visual-design.)
Look for: competing calls to action, content not tied to the task, long intros before the action, decorative elements that push the task below the fold.
Fails: the signup form sits under a carousel and two banners, so on a phone nothing on the first screen is a form field.

**H9 Help users recognize, diagnose and recover from errors.** Plain words, the cause, and a way forward?
Look for: errors in text near the field, a stated reason, a suggested fix, preserved input, focus moved to the problem, no blame.
Fails: "Something went wrong" after a failed card payment; the form resets and the person re-types everything.

**H10 Help and documentation.** Is help findable at the moment of need, and short?
Look for: contextual hints, searchable help, examples in empty states, support contact in a consistent place.
Fails: the only help is a long PDF linked in the footer; the confusing field has no hint.

## 3. Design principles

These explain why a heuristic failed and guide the fix.

- **N1 Affordances and signifiers.** A thing that can be pressed should look pressable, and a thing that cannot should not. Fails: a flat gray text that is actually a button; a card with a hover lift that does nothing.
- **N2 Mapping.** Controls relate to their effects spatially and in language. Fails: a row of toggles whose labels sit on the far side of the screen; "up/down" arrows that move items sideways.
- **N3 Feedback.** Every action gets an immediate, visible, proportionate reaction. Fails: a save that updates the server but leaves the screen looking unchanged.
- **N4 Constraints.** Make wrong actions hard or impossible: disable, limit, order. Fails: the end date can be earlier than the start date.
- **N5 Conceptual model.** The product shows how it works so people predict what will happen. Fails: "Archive" sometimes deletes and sometimes hides, so nobody trusts it.
- **N6 Discoverability and the two gulfs.** People can find what actions exist (execution) and can tell what state things are in (evaluation). Fails: key actions appear only on hover or in a long-press nobody mentions.

## 4. Cognitive load checklist

Cognitive load is the effort of understanding and operating the screen. Three kinds: unnecessary effort from the design (reduce it), effort inherent to the task (break it up), and effort that builds understanding (protect it). Count failures on each key screen; 0 to 1 is fine, 2 to 3 is worth fixing soon, 4 or more is a Major finding on its own.

1. More than one primary action competing at once.
2. More than about five to seven choices at a single decision point with no grouping.
3. A long form with no sections, no progress indicator and no save.
4. Information needed for a decision is on a different screen from the decision.
5. Memory required across steps (codes, earlier choices).
6. Mixed jargon and plain language in the same sentence.
7. Hidden essentials: key options only on hover, in menus, or in a long scroll.
8. Visual noise: decoration, repeated banners, motion that pulls the eye from the task.
9. No sensible defaults or examples where the person must invent a value.
10. Inconsistent patterns, so each screen must be learned again.
11. Interruptions in the middle of a task (modals, chat prompts, cookie banners returning).
12. An unclear next step after finishing something.

Fixes follow the cause: group and reveal progressively, set defaults, put related information together, cut what does not serve the task, keep the primary action unmistakable.

## 5. Reporting

Findings cite the heuristic code and the scenario, never a score. Do not output a numeric "usability score": numbers invite false precision. Where a heuristic has no issues, say "no issues found on the screens reviewed" once, not per heuristic. Where several screens share a cause, report once with all locations.
