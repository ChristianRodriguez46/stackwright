# Credits

Ideas only. Every sentence and all code in this skill were written fresh; nothing was copied from the repos below, and nothing from them was run or installed.

| Source | License | What was adapted |
|---|---|---|
| Earlier versions of the dev-studio, feature-development and code-refactor-review skills and their guides | Original work, released with this plugin | The whole engineering process: the three promises, token discipline, sizing, phases and gates, parallel rules, Node scaffolding, baselines, review lanes, the refactor-review report and priorities, learning mode, docs, portfolio pack, delivery and git rules, the Definition of Done |
| affaan-m/ECC (everything-claude-code) | MIT | The work card with a per-card merge gate and a named handoff file; card states with exit conditions; reviewers who report only what they can cite and are confident of; two independent reviewers for work about to ship; stall rules for retry loops; reporting the weaker mode when a check falls back; stating the facts about a file before the first edit; a contract layer skipped for single-module work; a one-line reason for each model-tier choice; "skills are canonical, commands are shims" |
| vercel-labs/agent-skills | Declared MIT in its README, with no LICENSE file; reworded only, no text or code taken | One rule per row with an impact level, what to look for and the fix; the React and Next.js performance topics in `references/react-review-rules.md` (waterfalls, server boundaries, bundle size, re-renders, rendering); running cheap deterministic checks before spending sub-agents; listing what was not investigated and why |
| facebook/astryx | MIT | A manager skill that stays a thin pointer and lets references and tools answer the details; asking the owner only for undecided direction, one round at a time; a fixed prompt set for evaluating the rebuilt skills |
| pbakaus/impeccable | Apache 2.0 (ideas adapted and rewritten; no upstream text included; name not used) | A skill called with no mode shows a menu and runs nothing |

Third-party software the script uses (not bundled): git, as a separate program, for the `changed` command and the commit checks.

The sibling skills (visual-design, reference-study, motion-design, ui-build, ux-review, browser-qa) carry their own CREDITS files.
