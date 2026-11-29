# stackwright

A software studio for Claude in seven skills. `dev-studio` manages a job from idea to delivered code and does the engineering itself. Six specialist skills own the look, references, motion, UI code, UX review and browser testing. Each skill also works on its own.

It works in Claude Code and anywhere Claude loads plugins or skills, for any language or stack.

## Install

In Claude Code:

```
/plugin marketplace add ChristianRodriguez46/stackwright
/plugin install stackwright@stackwright
```

Or clone the repository and point your client at `plugins/stackwright/` (a standard plugin: `.claude-plugin/plugin.json`, `skills/`, `agents/`, `commands/`). To use a single skill without the plugin, copy its folder from `skills/` into your skills directory.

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

## Skills

| Skill | Job | Modes |
|---|---|---|
| `dev-studio` | The manager: shape, size, stack, architecture, backend and logic, code review, debugging, teaching, docs, delivery. Routes everything else | `new` · `feature` · `fix` · `review` · `audit` · `explain` · `ideas` · `stack` · `setup` · `ship` · `resume` |
| `visual-design` | The look: direction, color, type, layout, copy voice, tokens, mockups, quick builders, critique, polish, redesign | `direct` · `builder` · `critique` · `polish` · `redesign` · `tokens` · `copy` · `mockup` |
| `reference-study` | Learning from sites, recordings and screenshots as principles and measured values | `study` · `measure` · `board` |
| `motion-design` | Motion and effects at three weights, with designed reduced-motion versions | `spec` · `add` · `review` · `calm` · `3d` |
| `ui-build` | UI code: pages, components, forms, themes; libraries first | `page` · `component` · `form` · `theme` · `setup` · `check` |
| `ux-review` | Usability, WCAG 2.2 AA, information architecture, task and persona walkthroughs | `audit` · `quick` · `a11y` · `walkthrough` · `personas` |
| `browser-qa` | Running the site in a real browser: pass or fail with evidence | `check` · `responsive` · `ac` · `motion` · `shots` · `compare` |

## Usage

Call any skill by name with a mode and a target: a file, a folder, a URL, an attached screenshot, or nothing for the current project.

```
/dev-studio new shift-swap board for a cafe
/dev-studio feature "settings page" app/settings
/dev-studio review src/api
/dev-studio audit .
/visual-design builder low-sun
/visual-design critique http://localhost:3000/pricing
/motion-design add hero medium
/browser-qa responsive http://localhost:3000
```

Call a skill with no mode (or with `menu`) to get its modes as clickable choices. Every result ends with one to three suggested next commands.

### Shortcut commands

| Command | Same as |
|---|---|
| `/critique [target]` | `/visual-design critique <target>` |
| `/polish [target]` | `/visual-design polish <target>` |
| `/qa [url]` | `/browser-qa check <url>` |
| `/explain [target]` | `/dev-studio explain <target>` |

In some apps they appear with the plugin prefix (`/stackwright:critique`).

## What is inside

**Personas.** `skills/dev-studio/references/personas/index.md` is a catalog of 36 focused responsibilities (requirements analyst, system architect, backend and API engineer, debugging investigator, security and privacy reviewer, concept tutor, technical writer, migration engineer and more), with selection rules and example routing. The manager picks one lead and up to two supports per phase. Personas are perspectives, not extra agents or permissions.

**Sub-agents.** When work runs in parallel, `dev-studio` uses these. Each takes a work card and returns a short RESULT block.

| Agent | Use |
|---|---|
| `builder` | One build slice, inside the paths its card gives it |
| `fresh-reviewer` | Any review of produced work, by an agent that did not build it. Findings only |
| `persona-walker` | One invented persona in a `ux-review personas` run. Hypotheses, never evidence |

The agents carry no tool restrictions, so a reviewer can load a specialist skill and run its scripts. "Findings only, edit nothing" is an instruction in the agent, not a technical lock.

**Templates and playbooks** (in `skills/dev-studio/`):
- `templates/browser-game.md`, `templates/node-web-app-mvc.md`, and ui-build's `references/ui-library-projects.md`: architecture templates with layouts, data flow, slice order and known failure modes.
- `references/playbooks/tech-stack-playbook.md`: platforms, a project-type catalog, a language learning map and per-language commands.
- `references/playbooks/node-scaffolding.md`: official scaffold commands for Vite, Next.js, Nuxt, SvelteKit and Astro.
- `references/playbooks/project-spec-template.md`: a spec to fill in before `/dev-studio new`.
- `assets/starter-docs/`: starter copies of the owner docs (developer profile, engineering standards, Definition of Done, environment setup, privacy and compliance, learning and portfolio) to keep and edit in your own workspace.

**Quick builders** (in `skills/visual-design/`): six named visual starting points (Low sun, Field notes, Playfield, Lab map, Redline, Compile) as recipes in `references/quick-builders.md`, plus working code in `assets/quick-builders/`: a Display settings panel (motion, theme, text size, link underlines) and two signature canvas snippets. `references/creative-direction-and-templates.md` covers interpreting a brief, branching and merging concepts, originality checks and saving reusable templates and patterns.

**Libraries are referenced, not bundled.** The skills know which libraries to reach for (shadcn/ui, Tailwind, Base UI, Radix, Motion, GSAP, anime.js, Three.js, OGL, Lottie, Playwright, axe-core and more) and where their official sources are, in `skills/ui-build/references/libraries.md` and `skills/motion-design/references/libraries.md`. Your project installs what it uses and lists it in `CREDITS.md`.

## First run

The first time you use `dev-studio` in a new chat or workspace, it asks a few questions before it commits anything, and offers to save the answers:

- **Git identity:** the output of `git config user.name` and `git config user.email` (or the name and email to use), so commits carry your credentials. It never asks for passwords, tokens or keys; push authentication stays on your machine or in your connected account.
- **Push policy:** ask before each push, push or open pull requests when you ask, or never push (it gives you the commands).
- **Commit style:** by default plain statements of what was done ("Added ...", "Revised ..."), or Conventional Commits, or the repo's existing style.
- **AI mentions:** whether commits, docs and code may mention AI tools or carry co-author trailers.

It also offers once to copy the starter docs, playbooks and templates into your workspace, so your own versions override the defaults. The first time a design job could use Figma, `visual-design` asks whether you have a Figma account to connect; without one, it designs in code.

`/dev-studio setup` asks again at any time.

## Make it yours

Everything works with no setup. To customize, keep your own docs in one folder (a claude.ai Project folder `dev-studio/`, `~/.dev-studio/`, or your repo's `docs/standards/`):

- `DEVELOPER_PROFILE.md`: your machine, home stack, learning level and **Working preferences** (the first-run answers live here).
- Your own copies of any starter doc, playbook or template (`ENGINEERING_STANDARDS.md`, `DEFINITION_OF_DONE.md`, `TECH_STACK_PLAYBOOK.md`, `templates/<type>.md` and so on). A copy you keep wins over the bundled one.

The order is: your words in the chat, then your Working preferences, then the repo's own guidance (`CLAUDE.md`, `AGENTS.md`), then your docs, then the skills' defaults.

The delivery check follows your answers: `--no-ai-mentions` when you chose no AI mentions, and `--house-style` for the optional no-emoji, no-numbered-file-name style (see Optional helper scripts).

## Optional helper scripts

The plugin itself is instructions only: Markdown, JSON and an icon. Nothing to configure: no hooks, no MCP servers, no environment variables, and nothing runs on its own.

The skills can also use a set of helper scripts (contrast checks, design-tell and motion scanners, a component checker, browser QA, reference measuring, and the delivery check). They are **not installed with the plugin**; they live in the source repository's `tools/` folder. Clone the repository to use them. Without them, each skill uses a lighter manual method and says which one ran.

What the scripts need (each states it with `--help`):

- Python 3.8 or later, standard library only: `dev-studio`, `visual-design`, `motion-design`, `ui-build`, and `reference-study`'s color helper. Its palette sampler also needs Pillow.
- Node (18 or 20 and later, per script) with Playwright and a Chromium-based browser: `browser-qa` and `reference-study`'s measuring script.
- ffmpeg: `reference-study` recordings and palettes; the `browser-qa` motion contact sheet.
- git: `dev-studio`'s `changed` zip and commit checks.

Self-tests, from the repository root:

```
python3 -I tools/dev-studio/scripts/test/run_tests.py
python3 -I tools/visual-design/scripts/test/run_tests.py
python3 -I tools/motion-design/scripts/test/run_tests.py
python3 -I tools/ui-build/scripts/test/run_tests.py
node tools/browser-qa/scripts/self-test.mjs
```

## Privacy, security and scope

- [PRIVACY.md](PRIVACY.md): what the plugin touches, where data goes, and what you control. In short: it collects nothing, runs nothing in the background, and writes only to your project or a folder you choose.
- [SECURITY.md](https://github.com/ChristianRodriguez46/stackwright/blob/main/SECURITY.md): the safety rules built into the skills, what each optional helper script reads, writes and runs, and how to report a vulnerability.
- [SCOPE.md](SCOPE.md): what dev-studio does, what it leaves to you, and where its results stop.

## Contributing

Persona additions follow the contributor format at the end of `skills/dev-studio/references/personas/index.md`. New quick builders follow "Adding a builder" in `skills/visual-design/references/quick-builders.md`. Keep contributions generic: no personal data, and no third-party library source code.

## Credits and license

Each skill folder has a `CREDITS.md` listing the open-source projects whose ideas were adapted and their licenses. All text and code were written fresh; no third-party source is bundled.

Released under the MIT License (see `LICENSE`).
