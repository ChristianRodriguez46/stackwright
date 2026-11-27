# Sizing the job

Load at intake. This file is the method. The owner's `dev-studio/project-sizes.md` holds their own calibration (how their past projects sized up) and any sizing choice of theirs that differs; read it too when it exists, and let it win where they disagree.

## Size classes

| Size | Signals | Chats | Lanes | Document budget |
|---|---|---|---|---|
| **XS** | One fix or a tiny change | 1 short | None. Fix, test, explain | None |
| **S** | Up to 3 files, one feature | 1 | Inline. Specialists loaded with the Skill tool; at most one fresh reviewer. Phases run with one confirmation. Still test, self-review and explain | SPEC half a page; tests listed inline |
| **M** | Small app or game, one main flow | 3 | Design lane (visual-design, plus motion-design for design-led work) beside architecture; 2 to 3 build slices in dependency order; one combined code reviewer plus browser-qa, and visual-design critique and ux-review when there is UI; one docs and tutor pass | SPEC 2 pages and 20 ACs at most, each with its test types; ARCHITECTURE 3 pages (mostly the template); no separate test plan |
| **L** | Several features; accounts, payments or real personal data | 4 to 6 | Full roster within the cap of 4 at once; split code review lanes; a test-plan card; two independent reviewers at the ship gate | Grow budgets only where the risk is real |
| **XL** | Product-sized | One M or L per milestone | Per milestone | Per milestone |

**Move up one size** when the project uses a language, engine or infrastructure new to the owner (a first Rust game is M on features and L on learning). Move up again when several parts are new at once: that is a reason to plan more chats and more explanation, never a reason to talk the owner out of any of them.

Skip the mockup when a template or a past project already sets the look. Skip the design lane entirely for work with no UI.

## Chats per size

Every message re-sends the whole conversation, so each turn of a long chat costs more than the last. A new chat starts small and reads only PROGRESS.md and the files it names.

| Size | Chat plan |
|---|---|
| XS, S | One chat, start to finish |
| M | Chat 1: shape, discover, design, ending at the frozen spec. Chat 2: scaffold and build, ending when the verify command passes. Chat 3: verify, docs, deliver, ending with the zip |
| L | Like M, with the build split into one chat per group of slices and a separate review chat |
| XL | Each milestone is its own M or L |

## Handoff checklist (end of every chat)

- Local commit made.
- PROGRESS.md says what is done, the next step, open decisions, and the exact files to read first.
- SPEC and PLAN marked frozen or draft.
- PROGRESS.md mirrored to the Project (`<name>/working/PROGRESS.md`) when a Projects tool is present; otherwise hand the owner the file.

A poor handoff makes the next chat re-read and re-ask, which costs more than the split saved.

## Effort and model tier

Medium effort is the base. Higher effort means more thinking per step: slower and more tokens per step, fewer mistakes. It pays only where a mistake would cause rework.

| Work | Tier | Effort |
|---|---|---|
| Mechanical: renames, link checks, screenshots, file moves, formatting, mirroring docs, read-only recon | fastest | medium |
| Builders working from a clear plan, tests, docs, tutor notes, combined review, QA scripts | mid | medium |
| Design and architecture gates, core logic builders, security review of auth, payments or personal data, hard bugs | strongest | high |
| Decisions that are costly to undo (a real app's data model) | strongest | extra, only when the owner chooses it |

Give every routing choice a one-line reason when the owner asks ("mid tier: the plan is frozen and the slice is mechanical"). The owner's profile overrides this table; a tight budget means the lowest tier that does the job well and short iterations.

## Usage awareness

The owner's usage is not visible from here. Say once at the start: "say *save and stop* when you're near your limit." For big multi-file work, stop and hand off before this context is nearly full instead of pushing a long chat to its end; the handoff costs less than a degraded last stretch.
