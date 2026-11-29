# Audit procedure

Contents: 1 Scoping · 2 The six passes · 3 Evidence ladder · 4 Severity rubric · 5 Merging and ranking · 6 Report template · 7 When not to run everything

## 1. Scoping (before pass 1)

Write a scope block of at most six lines and put it at the top of the report:

- **Product and users:** who it is for, in the owner's words or from PRODUCT.md. If nobody has said, list the assumed user and mark it an assumption.
- **Main tasks:** three to five things people come to do, in verb form ("find a price", "send a message", "cancel a booking"). Pull them from PRODUCT.md, the nav, the acceptance criteria or the owner. If the owner has not named them, infer from the entry points and ask once.
- **Platforms:** phone, desktop, keyboard-only, assistive tech expected. Default: 375 and 1280 wide, keyboard, and one screen reader as an owner-run check.
- **Target and evidence:** what exists (running build, source, screenshots, automated scan) and what does not.
- **Out of scope:** visual taste, performance tuning, security, code quality (route them: visual-design, dev-studio).
- **Stage:** idea, mockup, draft, pre-launch, live. Early stages get fewer nits and more structural questions.

## 2. The six passes

Order matters: broad framing first so the narrow passes know where to look, and structure before detail, because fixing the wrong model is cheap early and costly after polish. `quick` runs passes 1 to 3. `a11y` runs pass 5 on its own and may lead when accessibility is the stated goal or a legal need.

| # | Pass | Question | Load | Typical output |
|---|---|---|---|---|
| 1 | Frame | Who is this for, what do they come to do, what does success look like? | scope block | task list, first-impression note: can a stranger say what this is and what to do next in five seconds? |
| 2 | Structure | Can people find things, and does the layout of the site match how they think? | `ia-and-walkthrough.md` §1 | IA findings: labels, nav depth, wayfinding, search, dead ends |
| 3 | Heuristics and principles | Where does the interface break well-known usability rules? | `heuristics.md` | findings tagged H1 to H10 and N-principles; cognitive-load check |
| 4 | Interface rules | Do individual controls, forms, feedback and layouts follow proven patterns? | `ux-rules-checklist.md` | findings tagged UX-<group>-<n>; mostly from the code or screenshots |
| 5 | Accessibility | Does it meet WCAG 2.2 AA, and can it be used without a mouse, with zoom, without sight? | `wcag-22-aa.md` | criterion table plus findings; owner-run manual list |
| 6 | Task deep-dives | Take the top tasks one at a time and walk them for a first-time user | `ia-and-walkthrough.md` §2 | step tables, failure points, quit risks |

Time-box each pass. If a pass turns up a structural problem (people cannot find the main thing), say so in the verdict and do not spend the rest of the review on label-level nits that the restructure will erase.

## 3. Evidence ladder

Prefer the strongest evidence you have and say which rung each finding stands on:

1. **Observed** in a running page or recording (focus order seen, error text read, layout at 320 seen).
2. **Read in code** (file:line shows a missing label, an outline removal, a click handler on a div).
3. **Seen in a screenshot** (visible text, apparent hierarchy, apparent contrast).
4. **Inferred** from the description or a mockup.

Rungs 1 and 2 can support confirmed findings. Rung 3 supports likely findings for visible issues and evidence-gap for anything behavioral. Rung 4 is advisory or evidence-gap only. For a URL target without evidence, ask for `/browser-qa check <url>` and `shots <url>` and keep going on what you can read.

Treat automated results as a floor: they cover only part of the accessibility problems and none of the "can people understand it" problems.

## 4. Severity rubric

Severity describes what happens to the person, then you adjust by how many people and how often.

| Severity | Meaning | Examples |
|---|---|---|
| Critical | A main task cannot be completed by some group of users, or a person can lose data, money or trust with no way back | Keyboard users cannot open the menu; the delete button has no confirm and no undo; the payment form accepts a second submit; a login that blocks paste and password managers with no alternative |
| Major | The task can be finished but only with real struggle, a workaround or a likely wrong turn; or a WCAG AA failure on a main path | Error says "Invalid input" with no field marked; focus ring removed on all inputs; the primary nav item is an unlabeled icon; a dialog does not return focus |
| Minor | Slows or irritates but people recover without help | Inconsistent button wording between steps; a missing empty-state hint; a tooltip-only explanation |
| Nit | Polish with no measurable effect on task success | Slight spacing inconsistency in a settings page; a placeholder in lowercase while labels are sentence case |

Adjusters: move up one level if it sits on a main task or hits everyone; move down one if it is on a rarely used page and has an easy workaround. Never mark a finding Critical on a hunch: Critical needs a concrete scenario and high confidence.

Confidence: **high** when you observed or read the cause and can name the scenario; **medium** when the cause is clear but the effect depends on context you cannot see. Below that, it is an evidence-gap.

## 5. Merging and ranking

- Merge findings that share a cause (one missing label component across ten forms is one finding with ten locations).
- Rank by severity, then by whether it sits on a main task, then by cost to fix.
- Keep at most three "fix first" items in the verdict, each one line.
- Note what works well. At least two items when anything does, so the owner knows what to keep.
- Where a finding belongs to a neighbor (taste, running checks, code quality), keep a one-line handoff instead of analyzing it.

## 6. Report template

Write to `.studio/reports/<id>.md` when called by dev-studio, else to `ux-review.md` in the folder the owner names (or print in chat if short).

```markdown
# UX review: <name>   Mode: <mode>   Date: <YYYY-MM-DD>
## Scope
(the scope block from section 1)
## Verdict
Ship / Fix first / Rework, one sentence why. Fix-first list (max 3).
Counts: n Critical / n Major / n Minor / n Nit. Passes run: <list>. Passes skipped and why.
## Findings
(shared finding line, grouped by task or area, highest severity first)
## What works
## Accessibility result   (a11y or audit only)
| Criterion | Result (pass / fail / not tested) | Where | Method |
## Tasks   (walkthrough or audit only)
| Task | Steps | Failure points | Likelihood of first-try success: likely / possible / unlikely |
## Could not test
Each item: what, why, who runs it (usually the owner).
## Handoffs
(one line per item for visual-design, browser-qa, ui-build or dev-studio)
## Next
```

Give likelihoods in words, never invented percentages or timings.

## 7. When not to run everything

- A small diff or a draft: `quick`.
- An accessibility deadline or legal requirement: `a11y` first, alone.
- A single fragile flow (signup, checkout): `walkthrough`, then pass 3 on those screens only.
- A product with no UI yet: `personas` and `walkthrough` on the described flow, labeled advisory.
- A marketing page: passes 1, 3, 5 matter most; pass 2 only if it has more than a handful of sections.
