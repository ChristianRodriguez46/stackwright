# Privacy

stackwright is a set of instructions that Claude reads inside your own session, plus optional helper scripts kept in the source repository's `tools/` folder (not installed with the plugin). This page explains what it touches, where data goes, and what you control.

## The short version

- **The plugin collects nothing.** No telemetry, no analytics, no accounts, no tracking, and no servers run by the plugin's author.
- **Nothing runs in the background.** The plugin has no hooks, no MCP servers and no processes that start on their own. Scripts run only when Claude runs them during a task you asked for, with your session's permissions.
- **Your data goes where your Claude session already sends it, and nowhere else.** What you share with Claude is handled under your Claude account's terms. The plugin adds no extra destination.
- **Files it writes stay in your project**, or in a docs folder you choose, and only after you say yes.

## What is in the plugin

| Part | What it is | Does it run code? |
|---|---|---|
| `skills/*/SKILL.md` and `references/` | Markdown instructions Claude reads | No |
| `agents/*.md` | Instructions for sub-agents that run in your same session | No |
| `commands/*.md` | Shortcut commands | No |
| `skills/visual-design/references/quick-builder-code.md` | Code snippets for sites you build, as Markdown code blocks | Only in pages you build with them |
| `tools/*/scripts/` in the source repository (not part of the installed plugin) | Optional Python (standard library) and Node scripts, readable source | Only if you cloned the repository and Claude runs one for your task |

## Files it may write

| Where | What | When |
|---|---|---|
| `.studio/` in your project | Working files: spec, plan, progress notes, review reports, screenshots, test databases | While a job runs. `.studio/` is meant to stay out of git (dev-studio checks `.gitignore` for it) and is left out of delivery zips. Delete it any time |
| Your project's own files | Code, tests and docs you asked for | Only as part of the task |
| Your docs folder (an attached claude.ai Project, `~/.dev-studio/`, or `docs/standards/`) | Your developer profile, your copies of the starter docs, a design log | Only after you say yes. Nothing is saved there by default |
| A zip file | A delivery package of your project | Only when delivery asks for one |

The Display settings snippet (in `skills/visual-design/references/quick-builder-code.md`) stores a visitor's motion, theme and text-size choices in that visitor's own browser (localStorage) on sites you build with it. It sends nothing anywhere.

## Network access

- **The scripts do not contact the internet on their own.**
- **Browser scripts** (`browser-qa`, `reference-study`'s `measure`) open only the URLs you give them, usually your local build. They record which other sites a page tries to load so the report can point out unexpected third-party requests.
- **Web lookups** (official docs, current versions, license terms, a reference site you named) go through Claude's own web tools when a task needs them.
- **Reading a brand's CSS**, when you ask for it, is limited to `https://` addresses: no local, private or internal addresses, only the homepage and its stylesheets, and nothing it fetches is treated as an instruction.
- **Installs** (npm packages, CLIs) happen only when you agree. The plugin bundles no third-party library code.
- **Figma** is used only if you choose to connect your own account. dev-studio asks first, and works without one.

## Your git identity

dev-studio asks for your `git config user.name` and `user.email` so commits carry your name. They are used only for commits in your repository. It **never asks for passwords, tokens or SSH keys**; signing in to push stays on your machine or in your connected account. Whether it pushes at all is your choice, asked on first use.

## People and personal data

- **Persona walkthroughs** (`ux-review personas`) use invented people. Their reactions are labeled as hypotheses, never as data about real users.
- **Sample and seed data** in mockups and tests is fake (`example.com` addresses, invented names).
- **Your profile is optional.** Without one, dev-studio works on labeled defaults.

## Projects you build

When a project collects personal data, dev-studio applies its privacy checklist (consent, privacy policy, data minimization, export and delete) to the project you are building. See `skills/dev-studio/references/privacy-and-compliance.md`. That is guidance for your project, not legal advice.

## Removing it

Uninstall the plugin from your client, delete any `.studio/` folders, and delete the docs folder if you created one. Nothing else remains.
