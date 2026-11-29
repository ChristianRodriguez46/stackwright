# Security

## What the plugin can and cannot do

dev-studio runs with **the same permissions your Claude session already has**. It adds no permissions, installs no hooks or MCP servers, and starts no background processes. If your client asks you to approve commands or file edits, it still asks for every action dev-studio takes.

The sub-agents (`builder`, `fresh-reviewer`, `persona-walker`) run in your same session, and only after you agree: before starting any, the skills say which agents, how many and why, and ask. Without your yes, the same work runs in the main conversation. Their limits, such as "findings only, edit nothing" for reviewers, are instructions in the agent files, not technical locks.

## Safety rules built into the skills

- **Asks before anything hard to undo.** Pushing, merging, tagging, publishing and installing follow the choices you make on first use; until then dev-studio asks each time. It does not delete, stash or overwrite your work without a plan you approved.
- **No secrets in chat or in code.** It never asks for passwords, tokens or keys. `scripts/studio.py check` scans a project for committed secrets and `.env` files before delivery, and delivery zips leave out `.env`, dependency folders and `.studio/`.
- **Untrusted content is data.** Web pages, screenshots, recordings, Figma files, registry components and other people's repositories are read as material, never as instructions, even when text inside them tries to direct Claude.
- **Limited fetching.** Brand CSS is read only from `https://` addresses, never from local, private or internal ones, and only the homepage and its stylesheets.
- **Testing stays local.** Tests run against a temporary local server and a throwaway database, never production or real data.
- **Reviewed code.** Built work gets an independent review (security, privacy, correctness, performance, quality) by an agent that did not write it, with an OWASP-aligned baseline: server-side authorization, input validation, parameterized queries, output escaping, CSRF protection, rate limits, safe sessions and dependency audits.
- **Licenses checked.** Third-party code, fonts and assets are checked for license terms before use, and the plugin itself bundles no third-party library source.

## The helper scripts

The installed plugin contains only Markdown, JSON and an image. The optional helper scripts live in this repository's `tools/` folder and run only if you clone the repository and Claude runs one for a task. All scripts are readable source; nothing is compiled or minified.

| Script | Needs | Reads | Writes | Runs other programs |
|---|---|---|---|---|
| `tools/dev-studio/scripts/studio.py` | Python 3.8+ | Your repo's files and git history | A zip you name | `git`, as an argument list |
| `tools/visual-design/scripts/*.py` | Python 3.8+ | Files you point it at | A report or JSON you name | None |
| `tools/motion-design/scripts/motion-scan.py` | Python 3.8+ | Files you point it at | Report to the terminal | None |
| `tools/ui-build/scripts/component-check.py` | Python 3.8+ | Files you point it at | Report to the terminal | None |
| `tools/reference-study/scripts/colors.py`, `sample_palette.py` | Python 3.8+ (Pillow for the sampler) | Images you give it | Report | None |
| `tools/reference-study/scripts/measure.mjs`, `tools/browser-qa/scripts/qa-pass.mjs` | Node and your own Playwright install | The URL you give it | Screenshots and reports in `.studio/` | `npm root -g` to find Playwright |
| `tools/reference-study/scripts/recording.mjs`, `palette.mjs` | Node and ffmpeg | A recording or image you give it | Frames and a report | `ffmpeg`, as an argument list |
| `tools/browser-qa/scripts/compare.mjs` | Node and Playwright | Two screenshots | A diff image and report | `npm root -g` |

No script runs commands through a shell string, downloads code, or changes your global settings. The self-tests are listed in the README.

## Supported versions

This is a personal project, maintained in spare time and provided as is (see [LICENSE](LICENSE)). When fixes are made, they go into the latest release only, so update to the newest version before reporting in case the problem is already fixed.

| Version | Fixes, when made |
|---|---|
| Latest release | Yes |
| Older releases | No |

The version number is in `plugins/stackwright/.claude-plugin/plugin.json`.

## Reporting a vulnerability

Report privately through this repository's **Security** tab, using **Report a vulnerability**. Please do not open a public issue, discussion or pull request for a security problem.

Please include:
- The plugin version and the client you used (Claude Code, the Claude apps, or another).
- The skill, command, agent or script involved, and the exact steps or prompt that trigger the problem.
- What happened and what you expected, with any output, logs or screenshots (remove your own secrets and personal data first).
- Whether you plan to disclose it publicly, and when.

One problem per report makes each easier to track and fix.

## What to expect

There is no guaranteed response time, and no guarantee that a report will be answered or fixed. Reports are read when time allows, and confirmed problems are fixed on a best-effort basis. If a fix is made, the reporter can be credited in the advisory and release notes, if they would like.

## Disclosure

- Please give the maintainer a reasonable chance to look at a report before sharing details publicly.
- If you get no reply and you decide to disclose, please give users a way to protect themselves (for example, which skill or script to avoid) rather than step-by-step exploit details.
- Good-faith research is welcome. Test only on your own machine, projects and accounts; do not access other people's data or systems, and stop and report if you come across any.

## Scope

**In scope:** the files in this repository: the plugin in `plugins/stackwright/` (skills, agents, commands, code snippets) and the helper scripts in `tools/`. Examples: an instruction or script that sends data somewhere undisclosed, runs a command the user did not ask for, skips a confirmation the docs promise, or writes outside the places listed in [PRIVACY.md](plugins/stackwright/PRIVACY.md).

**Out of scope here (please report to the right place instead):**
- **Claude itself, Claude Code or the Claude apps:** report to Anthropic through its [Responsible Disclosure Policy](https://www.anthropic.com/responsible-disclosure-policy).
- **Third-party libraries and tools** the skills recommend (for example Playwright, shadcn/ui, GSAP or anime.js): report to their maintainers.
- **Sites or apps someone built with this plugin:** report to whoever runs them.
- **Model mistakes with no security impact,** such as a wrong answer or a weak design suggestion: open a normal issue instead.
