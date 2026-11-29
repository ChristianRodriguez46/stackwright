# stackwright

A Claude plugin for software development: a manager skill plus six specialists for visual design, references, motion, UI code, UX and accessibility review, and browser testing. It works in Claude Code and anywhere Claude loads plugins or skills, for any language or stack.

**Full documentation:** [plugins/stackwright/README.md](plugins/stackwright/README.md)

## Install

In Claude Code:

```
/plugin marketplace add ChristianRodriguez46/stackwright
/plugin install stackwright@stackwright
```

## Use the skills in other agents

The seven skills follow the open [Agent Skills](https://agentskills.io) standard: each is a folder with a `SKILL.md`. Agents that support the standard can load them, including OpenAI Codex, GitHub Copilot and Gemini CLI. What carries over and what doesn't:

- **Works:** all seven skills, their references, personas, templates and playbooks. Copy the skill folders together, because `dev-studio` hands work to the other six by name.
- **Claude only:** the shortcut commands (`/critique`, `/polish`, `/qa`, `/explain`) and the three sub-agents. In other agents the skills do the same work in one conversation instead of in parallel.
- **Not tested by the author** outside Claude. Instructions that mention Claude's own tools (for example a multiple-choice question tool) fall back to plain questions in text.

Get the files first:

```bash
git clone https://github.com/ChristianRodriguez46/stackwright.git
```

**One copy for Codex, Copilot and Gemini CLI.** All three also read personal skills from `~/.agents/skills/`:

```bash
mkdir -p ~/.agents/skills
cp -r stackwright/plugins/stackwright/skills/* ~/.agents/skills/
```

On Windows PowerShell:

```powershell
New-Item -ItemType Directory -Force "$HOME\.agents\skills"
Copy-Item -Recurse stackwright\plugins\stackwright\skills\* "$HOME\.agents\skills\"
```

Each tool's own folders, if you prefer them:

| Agent | Personal skills (all projects) | Project skills (one repository) |
|---|---|---|
| OpenAI Codex (CLI, IDE extension, app) | `~/.agents/skills/` | `.agents/skills/` |
| GitHub Copilot (CLI, VS Code agent mode, cloud agent) | `~/.copilot/skills/` or `~/.agents/skills/` | `.github/skills/` |
| Gemini CLI | `~/.gemini/skills/` or `~/.agents/skills/` | `.gemini/skills/` |

- **Gemini CLI** can also install from a local clone: `gemini skills install ./stackwright/plugins/stackwright/skills` (add `--scope workspace` for one project). Older versions may need Agent Skills turned on in settings first.
- **ChatGPT:** skills you add yourself work in the ChatGPT desktop app and Codex, not in ChatGPT on the web or mobile.
- Restart the agent, or reload its skills, after copying. Check each tool's own documentation for the current folders, since they change.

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
