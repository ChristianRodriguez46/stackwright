# dev-studio

A Claude plugin for software development: a manager skill plus six specialists for visual design, references, motion, UI code, UX and accessibility review, and browser testing. It works in Claude Code and anywhere Claude loads plugins or skills, for any language or stack.

**Full documentation:** [plugins/dev-studio/README.md](plugins/dev-studio/README.md)

## Install

In Claude Code:

```
/plugin marketplace add ChristianRodriguez46/dev-studio
/plugin install dev-studio@dev-studio
```

## What is in this repository

| Folder | What it holds |
|---|---|
| `plugins/dev-studio/` | The plugin: seven skills, three agents, four shortcut commands, the personas catalog, templates, playbooks and quick builders. Markdown, JSON and an icon only |
| `tools/` | Optional helper scripts for the skills (Python and Node), with their self-tests. Not installed with the plugin; clone this repository to use them. See [tools/README.md](tools/README.md) |
| `.claude-plugin/marketplace.json` | Lets Claude Code add this repository as a plugin marketplace |

## Privacy, security and scope

- [Privacy](plugins/dev-studio/PRIVACY.md): the plugin collects nothing, runs nothing in the background, and writes only to your project or a folder you choose.
- [Security](SECURITY.md): the safety rules built into the skills, what each helper script does, and how to report a vulnerability.
- [Scope and limits](plugins/dev-studio/SCOPE.md): what the plugin does, what it leaves to you, and where its results stop.

dev-studio is a personal project shared for anyone to use, provided as is under the [MIT License](LICENSE).
