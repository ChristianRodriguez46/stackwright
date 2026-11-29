# Orchestration

Load before launching any sub-agent and during the build phase. It covers when to split work, how cards move, how slices are integrated, and when to stop a loop.

Contents: 1 When parallelism pays · 2 Contracts before concurrency · 3 One owner per file · 4 Mechanics · 5 The card in full · 6 Card states and the merge gate · 7 Agent types · 8 Building (phase 5) · 9 Integration · 10 Stall rules · 11 Honest reporting · 12 No sub-agent tool

## 1. When parallelism pays

Sub-agents start cold: each one re-learns what this context already knows. Splitting pays only when the split is real.

- Run in parallel only work that is independent. A slice that imports another slice's code starts after that slice lands, or the manager writes the shared layer first.
- Good splits: the design lane while architecture is drafted; a core slice and a UI slice that only share the contracts; the verify lanes; several pages audited at once; one investigator per bug hypothesis.
- Bad splits: two agents in one module, anything under three files, anything whose context is already loaded here. Do those inline.
- Send big reads away: many reference URLs, recordings, a large codebase. The agent returns a summary; this context never sees the raw material.

## 2. Contracts before concurrency

Before builders fan out, write the shared interfaces to disk **as code**: types and models, the API contract, the database schema and first migration, constants, design tokens, and stubs that throw "not implemented". Implement the small shared utilities yourself (math, seeded random, formatting, validation helpers) so no builder waits on another.

Skip this step when the work has a single module boundary: one builder, one slice, no shared layer. A contract layer for one consumer is paperwork.

A contract change during the build goes to the contract code first, then to the slices that use it.

## 3. One owner per file

Shared files belong to the manager: manifests, lockfiles, root config, route registries, migration indexes, global styles, the theme, tuning constants, PLAN.md. Builders ask for changes under REQUESTS. Only the manager installs dependencies. No path appears under YOU OWN on two open cards.

## 4. Mechanics

- **Owner's go first.** Start sub-agents only after the owner agrees to the plan that uses them (which agents, how many, what each does), or when their request itself asks for agents. Without it, run the lanes in sequence here.
- **Cap: 4 sub-agents at once.** Launch a lane's agents in one message.
- **Fresh agents for reviewers, never forks,** so they do not grade work whose reasoning they inherited. Reviewers get the SPEC (or a rules summary), the standards digest, the template's known failure modes and the changed files; never the builders' reports.
- **Overlapping slices in a git repo:** worktree isolation, merged during integration.
- **Separate runtimes:** each agent gets its own port (4101, 4102, ...; tests 4110; QA 4120; design review 4130) and a throwaway database (`.studio/tmp/<agent>.db` or a schema per agent). Rust builds get their own `CARGO_TARGET_DIR`.
- **Lean returns:** full reports go to `.studio/reports/<id>.md`; the reply is the RESULT block.
- **Restarts end background agents.** Every card says: first file on disk within the first few tool calls, save often.
- **Do not sit idle and do not poll.** While agents run, integrate a finished slice, update the changelog or answer the owner. Never read agent transcripts.
- **Owner docs:** sub-agents may not see the owner's docs (a claude.ai Project, for example). Put the facts they need in KEY FACTS, or copy the doc (or a one-page digest of it) to `.studio/standards/` and list it under READ ONLY.

## 5. The card in full

```
CARD <id> · SKILL <name> · MODE <mode> · TIER <fast|mid|strong> · EFFORT <medium|high>
GOAL: <one line>
LOAD: the <name> skill (Skill tool), mode <mode>. Owner docs that override it: <paths, if any>
KEY FACTS: <20 to 40 lines: project one-liner, repo path, branch (do not switch), the owner's OS and
           editor, home stack and level, stack and versions, tokens, intensity and weights, the ACs this
           card covers (AC-<n> ...), naming and doc-voice rules, learning mode on or off>
READ ONLY: <exact files and sections>
YOU OWN: <paths or globs>. Everything else is read-only; list needed changes under Requests.
LIMITS: licenses (no react-bits or transitions.dev code in anything we distribute), fake data only,
        no commits or pushes, port <N>, test DB <path>, verify `<cmd>`
DONE WHEN: <verify passes; the named ACs hold; the checks this mode defines>
RETURN: full report to .studio/reports/<id>.md; first file on disk within your first few tool calls;
        reply in 10 lines or fewer in the RESULT format.
```

- A card for engineering work that no specialist owns uses `SKILL dev-studio` and names the role in MODE (`builder`, `code-review`, `security-review`, `privacy-review`, `test-author`, `docs-tutor`, `recon`, `investigator`).
- Ids are short and stable (`ui-settings`, `qa-1`, `review-sec`). The report path and the task-list item use the same id.
- Reviewer cards add: "You are independent. Findings only, no edits. Run the verify command first. Check the known failure modes. Note what passed."
- Docs and tutor cards add: "Write in the owner's doc voice, level <Y>. Explain why, compare with <home stack>, give runnable commands for <OS>. Learning notes read like concise study notes. Do not edit code."

## 6. Card states and the merge gate

Track each card on the task list. A card moves only when its exit condition holds.

| State | Exit condition |
|---|---|
| Backlog | Its dependencies have landed |
| Ready | The card is written: owned paths, ACs, port and database, DONE WHEN |
| Running | A RESULT block arrives |
| Review | The merge gate passes |
| Blocked | The named blocker is cleared (an owner answer, an install, a contract change) |
| Merged | Changelog entry written; local commit made |

**Merge gate (per card, before its work counts as landed):**
1. The agent stayed inside YOU OWN (check `git status` or the file list).
2. Shared-file requests are applied by the manager.
3. The verify command passes on the integrated tree, not only in the agent's worktree.
4. The main flow still works in a smoke test.
5. The ACs the card names are covered by tests or by a browser-qa line.
6. No new dependency, font, asset or snippet arrived without its license recorded.

A `STATUS partial` or `blocked` RESULT is normal: read REQUESTS and OPEN, clear the blocker, and re-issue the card with what is left. Do not re-run the whole card.

## 7. Agent types

When the session lists these agent types (they ship with the plugin and may carry a plugin prefix), pass the card as the prompt:

| Agent | Use for | Default tier |
|---|---|---|
| `builder` | A build slice from a card: code plus its unit tests, inside YOU OWN | mid |
| `fresh-reviewer` | Any review of produced work: code review lanes, visual-design critique, ux-review, browser-qa | mid |
| `persona-walker` | One persona in a ux-review `personas` run | mid |

Set the model per card when the tier differs from the default (strong for gates and security on auth, payments or personal data; fast for mechanical work). Read-only recon uses the session's explore agent on the fast tier. When none of these types exist, use a general agent; the card already carries the rules.

## 8. Building (phase 5)

- Launch independent slices together; dependent slices start when their dependency is Merged.
- Route by owner: pages, components, forms and themes to ui-build; effects and transitions to motion-design; backend, logic, data and game core to `builder` cards here.
- Builders write unit tests with their code. Add a test-author card only for layers no builder owns (statistics or simulation tests for balance, the integration test).
- Priorities for every builder: working and secure, then clean, then styled as agreed. UI builders use the libraries and areas set in DESIGN.md; custom CSS only where the plan marks it.
- Professional code with normal docstrings. Teaching goes in `docs/learning/`, not in comments.
- Tuning numbers (balance, timing) are manager-owned constants: apply a builder's proposed values once the tests confirm them.
- Learning mode during the build: a few lines in chat on what each slice does. Written walkthroughs and exercises come in one tutor pass at the end unless the owner asks for them per slice.

## 9. Integration

For each slice as it lands: run the merge gate; fix small seams yourself; send larger ones back to the slice owner with a new card; commit locally; add a changelog entry.

**Branching (default; the owner's preferences override):** when the build passes, freeze the build branch and do all verify-phase fixes on `<project>-testing`. Never merge unless the owner says so; give the merge path (order, PR links, commands). Check remote branch names before creating one (a branch named `fix` blocks `fix/...`).

## 10. Stall rules

Stop the loop and tell the owner, with what was tried and what is needed, when any of these holds:
- the same issue survives 3 fix loops;
- the same error or stack trace comes back after a change that was supposed to fix it;
- two checkpoints pass with no card moving state;
- a merge conflict cannot be resolved without choosing between two slices' intent;
- the work is costing far more than its size class predicted (an S that has become an M: re-size it with the owner);
- a required check cannot run here at all.

Never loosen a check to get past it. A waiver is a recorded decision by the owner: `WAIVED <rule>: <reason>`.

## 11. Honest reporting

Each check has tiers (for example a real browser run, a plain script, a manual checklist for the owner). The RESULT's TIER-RAN and the final report name the tier that actually ran and list what was not run and why. A check that fell back to a weaker tier is reported as that weaker tier. A gate that could not be evaluated is listed as "not checked: <reason>", never dropped.

Before spending agents, run the cheap deterministic checks (the verify command, `scripts/studio.py check`, a specialist's scanner script). If they fail, fix that first: reviewers should not be paid to rediscover a failing lint.

Before the first edit to an existing file, be able to state three facts: what imports or calls it, what data shape it reads or writes, and which words of the owner's request this change serves. If one is unknown, read first.

## 12. No sub-agent tool

Run the same lanes yourself in sequence, in this order: design, architecture, build slices in dependency order, then each review lane as a separate pass with only the SPEC and the changed files in view. Write the same reports to `.studio/reports/`. Say in the final report that the reviews were sequential passes by the same context, not independent reviewers, and offer the owner a fresh-chat review for ship-bound work.
