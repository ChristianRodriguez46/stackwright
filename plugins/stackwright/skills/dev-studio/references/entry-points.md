# Entry points: the step list for each mode

Load for any mode other than `new` (which runs the phase table in SKILL.md). Each mode names the references it needs; load only those. Every mode starts with the six steps in "At the start of every run" and ends with the Next suggestions.

Contents: feature · fix · review · audit · explain · ideas · stack · setup · ship · resume · other requests (decision, library, new template, design-only, research material)

## `feature <what> [path]`

A feature in an existing project, in gated iterations. Do not pass a gate without the owner's go-ahead (fast track excepted). Replaces the old feature-development skill.

1. **Recon** the project (`intake-and-shape.md` §3) and size the feature.
2. **Discover** (`intake-and-shape.md` §8). Gate: enough to prototype.
3. **Prototype:**
   - a summary of 5 to 8 lines;
   - a UI feature: a clickable static HTML mockup labeled "Mockup", with fake data, showing empty, filled, loading, success and error states and each role's view (visual-design `mockup`; plain styling inside the existing tokens, since the mockup is for layout and flow);
   - backend or logic: a flow chart of the request path with error branches;
   - new or changed tables and columns.
4. **Agree:** end with "Is this the idea?", 3 to 5 improvements with trade-offs, then write the agreed scope as a short AC checklist.
5. **Build, review, test, evaluate, repeat** (`engineering-baselines.md`, `review-lanes.md` §6). UI goes to ui-build inside the existing tokens; visual-design only if a new look is needed; logic and backend here. Style only after the functionality passes, and only as much as agreed. XS and S inline; cards from M.
6. **Verify:** browser-qa `ac` or `check` for UI; a fresh code review for anything over three files or touching auth, payments or personal data.
7. **Deliver** by size (`delivery-and-git.md` §3): the changed files, `CHANGELOG.md` entry (date, feature, files added and changed, database changes, deploy steps), `docs/<feature>.md`, `ITERATION_LOG.md`, the tests and a results summary.
8. Learning mode: a short walkthrough of what was added, and an exercise in the owner's format if their profile asks for one.

## `fix <bug>`

1. Restate the symptom and what "fixed" means.
2. Follow the debug steps (`review-lanes.md` §7). UI bugs: browser-qa reproduces and captures console and network. Never reproduce against production data.
3. A stubborn bug: parallel investigators, one per hypothesis, evidence only.
4. Fix the root cause, add a regression test, run the verify command.
5. Deliver by size, with the debug report (symptom, reproduction, root cause, fix, test, what was ruled out) and an `ITERATION_LOG.md` entry.
6. If the fix exposes a wider problem, log it as tech debt or suggest `/dev-studio review <path>`; do not widen the fix silently.

XS: no ceremony. Fix, test, explain in a few lines.

## `review [path]`

Code review of existing files for security, privacy, correctness, performance and quality. Follow `review-lanes.md` §5 exactly: scope, audit, the prioritized report, the owner selects, fix loop, deliver by size, changelog only after they apply it. No code changes before the owner selects. Replaces the old code-refactor-review skill.

Not a design or usability review: for the look suggest `/visual-design critique`, for usability and accessibility `/ux-review audit`, and for everything at once `/dev-studio audit`.

## `audit [url or path]`

The full check, all lanes together, no building.

1. Recon (fast tier) and the verify command. If verify fails, report that first: the other lanes would only rediscover it.
2. Find out what is runnable. A local URL, or a start command from RECON, lets browser-qa run. Source only: the browser lanes become code-read reviews labeled evidence-gap, with the owner's command to start the app listed under REQUESTS.
3. Tell the owner which lanes the audit will run and ask whether to start them as fresh sub-agents (4 at most, in one message). With a yes, launch them; with a no, run the same lanes here one after another:
   - code review (`review-lanes.md` §2; split security out on the strong tier when there is auth, payments or personal data);
   - browser-qa `check` (plus `responsive`; `motion` for design-led sites);
   - visual-design `critique` (waits for browser-qa's screenshots when it can);
   - ux-review `audit` (`quick` for S).
   Projects with no UI run only the code lanes.
4. Merge: remove duplicates, check every Critical and Major yourself, group by lane.
5. Report one page (`review-lanes.md` §4): a verdict per lane, the merged top findings, the tier each check ran at, the tech-debt top items, and one overall verdict: ship, fix then ship, or rework.
6. Ask which findings to fix; then the fix loop.

## `explain <file or folder>`

`docs-and-tutor.md` §7. Changes nothing.

## `ideas`

`learning-and-portfolio.md` §5 and §6. Each idea carries its size and number of chats. Builds nothing.

## `stack`

`intake-and-shape.md` §5 and §6: platform needs first, then the stack menu with a recommendation, a note of which parts would be new to the owner, and the heads-up on what is costly to add later. On a decision, write the stack entry in `docs/decisions.md` if a repo exists, else give the entry in chat.

## `setup`

First, `first-run-setup.md`: git identity, push policy, commit style, AI mentions, and the offer to copy the starter docs into the owner's workspace. Then:

`environment.md`: the check, missing tools with official install and verify commands for the owner's OS, the database choice, then `SETUP.md`. Offer to update the profile's tool table; write only after a yes.

## `ship`

Finish a project that is built.

1. Read PROGRESS.md, SPEC.md and PLAN.md; confirm phase 6 is complete. If reviews have not run, run them first (`review-lanes.md`) or say plainly that shipping without them is the owner's call and record it.
2. Walk the Definition of Done (the owner's doc, else `delivery-and-git.md` §6).
3. Docs and tutor pass (`docs-and-tutor.md`); portfolio pack for new projects or when asked (`learning-and-portfolio.md` §7); browser-qa `shots` for the screenshots.
4. `scripts/studio.py check`, then deliver (`delivery-and-git.md` §4), then the after-delivery steps (§5).
5. The final reply (`delivery-and-git.md` §8).

## `resume`

1. Find PROGRESS.md: the Project's `<name>/working/PROGRESS.md` (Projects tool), else `.studio/PROGRESS.md` or the repo's, else an attached state zip (unzip into its own folder first). Several projects in progress: ask which.
2. Read it, then only the files it names under "read first". Do not re-read the whole project.
3. Restate in three lines: what is done, the next step, open decisions. Ask only the open decisions.
4. Continue from "Next step" in the phase it names. Re-check anything that may have changed since (branch state, the owner's edits) with `git status` and `git log` before editing.
5. No PROGRESS.md anywhere: say so, run recon, and propose where the project stands.

## Other requests

- **Architecture decision** ("should I use X or Y"): one entry in `docs/decisions.md` format (`architecture-and-scaffold.md` §4) plus action items. Build nothing.
- **Library or design system:** the `ui-library` template, planned as milestones (Foundation, Enhancers, Full modules, Release), each released as a version. ui-build writes the components; the owner publishes. Never bundle a library whose license forbids redistribution.
- **New template:** when a project type has none, write one in the template format after that project's phase 3 and refine it at delivery.
- **Design-only requests** (critique, design-system audit, handoff, UX copy, accessibility audit, "make it feel like these"): route to the specialist; do not run them here.
- **Research material** (interviews, survey answers): synthesize into themes with prevalence and quotes, observations apart from interpretations, before discovery questions.
