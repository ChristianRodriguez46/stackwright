# Scope and limits

What dev-studio is for, what it leaves to you, and where its results stop. None of this is unusual for a development tool; it is here so you know what to expect.

## What it does

- **Builds and maintains software** in any language or stack: shaping an idea, choosing a stack, planning the architecture, writing code and tests, fixing bugs, refactoring, reviewing and documenting.
- **Designs and checks interfaces** through six specialist skills: visual design, reference study, motion, UI code, UX and accessibility review, and real-browser testing.
- **Teaches when you want it to:** explanations at the level you choose, from a line of why to full notes and exercises.
- **Works your way:** your first-run answers, your profile and your own copies of the starter docs override its defaults.

## What it leaves to you

- **Pushing, merging, publishing and deploying.** It follows the push policy you choose and asks until you have chosen. It does not deploy to production on its own.
- **Starting sub-agents.** Before starting any, it says which agents, how many and why, and asks. Without your yes, the work runs in the main conversation.
- **Installing software on your machine.** It gives the commands, or runs them when you agree and the session can.
- **Accounts and credentials.** It never asks for passwords, tokens or keys, and does not create accounts for you.
- **Final decisions.** It recommends one option with the trade-off; the choice is yours.

## Where its results stop

- **Reviews reduce risk; they do not guarantee security.** Code is reviewed against a security baseline by an independent agent, but no review finds every problem. Use your own judgment and testing for anything sensitive.
- **Privacy and legal checklists are not legal advice.** Policy drafts are labeled as drafts. For a real business or sensitive data, check with a qualified lawyer.
- **Accessibility reviews support conformance; they do not certify it.** Automated scans and keyboard checks run where possible. Screen reader passes and real devices are listed for you to run.
- **Persona walkthroughs are rehearsals, not research.** Invented personas produce hypotheses and a test plan for real users, never evidence or scores.
- **It studies sites you like; it does not copy them.** Reference study extracts principles and measured values. Cloning or recreating a brand's site or assets is refused.
- **What it can run depends on your environment.** A cloud session may have no browser, no network access or no package installs. When a tool is missing, the skill uses a lighter method, says which one ran, and lists what it could not check. A missing tool means an unperformed check, never a pass.
- **Current facts are looked up, not remembered.** Versions, prices, free tiers and license terms change; the skills check official sources when the answer depends on them, and tell you to confirm before paying for anything.

## What is not in the plugin

- No third-party library source code: libraries are named with their official sources, and your project installs what it uses.
- No hooks, MCP servers, background processes, telemetry or accounts.
- No personal data about anyone.

## Support and updates

stackwright is a personal project shared for anyone to use, provided as is under the MIT License. Issues and suggestions are welcome, but there is no guaranteed response, fix or update schedule. You are free to fork it and adapt it to your own needs.

## Requirements

The skills themselves need nothing. The optional helper scripts need Python 3.8+ (standard library), and for browser work Node with Playwright and a Chromium-based browser; ffmpeg for recordings; git for delivery checks. See the README for details and self-tests.

See also: [PRIVACY.md](PRIVACY.md) and [SECURITY.md](https://github.com/ChristianRodriguez46/stackwright/blob/main/SECURITY.md).
