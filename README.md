# stackwright

A Claude plugin for software development: a manager skill plus six specialists for visual design, references, motion, UI code, UX and accessibility review, and browser testing. It works in Claude Code and anywhere Claude loads plugins or skills, for any language or stack.

**Full documentation:** [plugins/stackwright/README.md](plugins/stackwright/README.md)

## Install

In Claude Code:

```
/plugin marketplace add ChristianRodriguez46/stackwright
/plugin install stackwright@stackwright
```

The skills also work in other agents that support the open Agent Skills standard, such as OpenAI Codex, GitHub Copilot and Gemini CLI: see [Use the skills in other agents](plugins/stackwright/README.md#use-the-skills-in-other-agents).

## What is in this repository

| Folder | What it holds |
|---|---|
| `plugins/stackwright/` | The plugin: seven skills, three agents, four shortcut commands, the personas catalog, templates, playbooks and quick builders. Markdown, JSON and an icon only |
| `tools/` | Optional helper scripts for the skills (Python and Node), with their self-tests. Not installed with the plugin; clone this repository to use them. See [tools/README.md](tools/README.md) |
| `.claude-plugin/marketplace.json` | Lets Claude Code add this repository as a plugin marketplace |

## Privacy, security and scope

- [Privacy](plugins/stackwright/PRIVACY.md): the plugin collects nothing, runs nothing in the background, and writes only to your project or a folder you choose.
- [Security](SECURITY.md): the safety rules built into the skills, what each helper script does, and how to report a vulnerability.
- [Scope and limits](plugins/stackwright/SCOPE.md): what the plugin does, what it leaves to you, and where its results stop.

stackwright is a personal project shared for anyone to use, provided as is under the [MIT License](LICENSE).
