---
description: "Run the site in a real browser: pass or fail with evidence"
argument-hint: "[local URL]"
---

Load the `browser-qa` skill with the Skill tool and run its `check` mode on this target: $ARGUMENTS

Use only a local URL and throwaway data. With no target, find the project's dev URL or ask for it. If the owner names another browser-qa mode (responsive, ac, motion, shots, compare) as the first word, run that mode instead.

This command is only a shortcut for `/browser-qa check <target>`. All rules, steps and output formats come from the skill; follow it exactly and end with its suggested next commands.
