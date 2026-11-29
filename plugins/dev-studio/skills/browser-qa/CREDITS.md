# Credits

Ideas only; every sentence and all code in this skill are written fresh. Nothing was copied from the repos below, and nothing from them was run.

| Source | License | What was adapted |
|---|---|---|
| microsoft/playwright-cli | Apache 2.0 (ideas adapted and rewritten; no upstream text or code included) | The command set as a QA vocabulary; file-based, token-lean snapshots and `find` instead of printing pages; sessions; reduced-motion, color-scheme and mobile emulation; `route` to fake a broken resource; `run-code` as the escape hatch; the layout of a short SKILL.md plus on-demand references; the tool ladder idea (CLI, then a plain script, then a manual checklist) |
| Leonxlnx/taste-skill | MIT | Checker rules as a list: equal side edges, tap size, collisions; one PASS/FAIL line; capped rounds with recorded waivers |
| affaan-m/everything-claude-code (ECC) | MIT | Report the mode actually used when a stronger one is not available (degraded-mode reporting); confidence-gated findings |
| design-extract (designlang) | MIT | Checking a build against DESIGN.md by measuring computed styles and flagging drift from tokens |
| facebook/astryx | MIT | Accessibility treated as contracts the page must meet, written as checkable rules |
| The original guides (DEFINITION_OF_DONE.md, dev-studio Phase 6) | Original work, released with this plugin | The fixture that fails on console, page, request, status and off-origin events; viewport set; axe tags and allowlist with owner approval; keyboard, focus and skip-link checks; "prove the check can fail"; the list of what cannot be tested here |

Third-party software the scripts use (not bundled): Playwright (Apache 2.0), axe-core if the project being tested has it (MPL 2.0), ffmpeg for tiling (LGPL/GPL, used as a separate program).
