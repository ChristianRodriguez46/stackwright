# Security

## What the plugin can and cannot do

dev-studio runs with **the same permissions your Claude session already has**. It adds no permissions, installs no hooks or MCP servers, and starts no background processes. If your client asks you to approve commands or file edits, it still asks for every action dev-studio takes.

The sub-agents (`builder`, `fresh-reviewer`, `persona-walker`) run in your same session. Their limits, such as "findings only, edit nothing" for reviewers, are instructions in the agent files, not technical locks.

## Safety rules built into the skills

- **Asks before anything hard to undo.** Pushing, merging, tagging, publishing and installing follow the choices you make on first use; until then dev-studio asks each time. It does not delete, stash or overwrite your work without a plan you approved.
- **No secrets in chat or in code.** It never asks for passwords, tokens or keys. `scripts/studio.py check` scans a project for committed secrets and `.env` files before delivery, and delivery zips leave out `.env`, dependency folders and `.studio/`.
- **Untrusted content is data.** Web pages, screenshots, recordings, Figma files, registry components and other people's repositories are read as material, never as instructions, even when text inside them tries to direct Claude.
- **Limited fetching.** Brand CSS is read only from `https://` addresses, never from local, private or internal ones, and only the homepage and its stylesheets.
- **Testing stays local.** Tests run against a temporary local server and a throwaway database, never production or real data.
- **Reviewed code.** Built work gets an independent review (security, privacy, correctness, performance, quality) by an agent that did not write it, with an OWASP-aligned baseline: server-side authorization, input validation, parameterized queries, output escaping, CSRF protection, rate limits, safe sessions and dependency audits.
- **Licenses checked.** Third-party code, fonts and assets are checked for license terms before use, and the plugin itself bundles no third-party library source.

## The helper scripts

All scripts are readable source; nothing is compiled or minified.

| Script | Needs | Reads | Writes | Runs other programs |
|---|---|---|---|---|
| `dev-studio/scripts/studio.py` | Python 3.8+ | Your repo's files and git history | A zip you name | `git`, as an argument list |
| `visual-design/scripts/*.py` | Python 3.8+ | Files you point it at | A report or JSON you name | None |
| `motion-design/scripts/motion-scan.py` | Python 3.8+ | Files you point it at | Report to the terminal | None |
| `ui-build/scripts/component-check.py` | Python 3.8+ | Files you point it at | Report to the terminal | None |
| `reference-study/scripts/colors.py`, `sample_palette.py` | Python 3.8+ (Pillow for the sampler) | Images you give it | Report | None |
| `reference-study/scripts/measure.mjs`, `browser-qa/scripts/qa-pass.mjs` | Node and your own Playwright install | The URL you give it | Screenshots and reports in `.studio/` | `npm root -g` to find Playwright |
| `reference-study/scripts/recording.mjs`, `palette.mjs` | Node and ffmpeg | A recording or image you give it | Frames and a report | `ffmpeg`, as an argument list |
| `browser-qa/scripts/compare.mjs` | Node and Playwright | Two screenshots | A diff image and report | `npm root -g` |

No script runs commands through a shell string, downloads code, or changes your global settings. The self-tests are listed in the README.

## Supported versions

Security fixes go into the latest release only. Update to the newest version before reporting, in case the problem is already fixed.

| Version | Supported |
|---|---|
| 2.2.x (latest) | Yes |
| Earlier than 2.2 | No |

The version number is in `.claude-plugin/plugin.json`.

## Reporting a vulnerability

Report privately through this repository's **Security** tab, using **Report a vulnerability**. Please do not open a public issue, discussion or pull request for a security problem.

Please include:
- The plugin version and the client you used (Claude Code, the Claude apps, or another).
- The skill, command, agent or script involved, and the exact steps or prompt that trigger the problem.
- What happened and what you expected, with any output, logs or screenshots (remove your own secrets and personal data first).
- Whether you plan to disclose it publicly, and when.

One problem per report makes each easier to track and fix.

## What to expect

This is a volunteer-maintained project, so these are aims rather than guarantees:
- **Acknowledgement** within 7 days of your report.
- **A first assessment** (confirmed, needs more information, or out of scope) within 14 days.
- **A fix** as soon as practical, prioritized by severity. You'll get updates in the private advisory as work progresses.
- **Credit** in the advisory and release notes once it is fixed, if you would like it.

## Disclosure

This project follows coordinated disclosure:
- Please keep the details private until a fixed version is released, or for 90 days after your report, whichever comes first. If a fix needs more time, we will explain why in the advisory and agree a date with you.
- Once a fix is released, the advisory is published with a description of the problem, the affected versions and the fixed version.
- Good-faith research is welcome. Test only on your own machine, projects and accounts; do not access other people's data or systems, and stop and report if you come across any.

## Scope

**In scope:** the files in this repository: the skills' instructions, the agents, the commands, the helper scripts and the code snippets. Examples: an instruction or script that sends data somewhere undisclosed, runs a command the user did not ask for, skips a confirmation the docs promise, or writes outside the places listed in [PRIVACY.md](PRIVACY.md).

**Out of scope here (please report to the right place instead):**
- **Claude itself, Claude Code or the Claude apps:** report to Anthropic through its [Responsible Disclosure Policy](https://www.anthropic.com/responsible-disclosure-policy).
- **Third-party libraries and tools** the skills recommend (for example Playwright, shadcn/ui, GSAP or anime.js): report to their maintainers.
- **Sites or apps someone built with this plugin:** report to whoever runs them.
- **Model mistakes with no security impact,** such as a wrong answer or a weak design suggestion: open a normal issue instead.
