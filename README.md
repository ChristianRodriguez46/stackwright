# dev-studio

A software studio for Claude in seven skills. `dev-studio` manages a job from idea to delivered code and does the engineering itself. Six specialist skills own the look, references, motion, UI code, UX review and browser testing. Each skill also works on its own.

It works in Claude Code and anywhere Claude loads plugins or skills, for any language or stack.

## Install

In Claude Code:

```
/plugin marketplace add <owner>/dev-studio
/plugin install dev-studio@dev-studio
```

Replace `<owner>/dev-studio` with this repository's path on GitHub (or its full URL).

Or clone the repo and point your client at the folder (it is a standard plugin: `.claude-plugin/plugin.json`, `skills/`, `agents/`, `commands/`). To use a single skill without the plugin, copy its folder from `skills/` into your skills directory.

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

In some apps they appear with the plugin prefix (`/dev-studio:critique`).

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
- `assets/DEVELOPER_PROFILE.template.md`: an optional profile so the skill knows your machine, stack, goals and working preferences.

**Quick builders** (in `skills/visual-design/`): six named visual starting points (Low sun, Field notes, Playfield, Lab map, Redline, Compile) as recipes in `references/quick-builders.md`, plus working code in `assets/quick-builders/`: a Display settings panel (motion, theme, text size, link underlines) and two signature canvas snippets. `references/creative-direction-and-templates.md` covers interpreting a brief, branching and merging concepts, originality checks and saving reusable templates and patterns.

**Libraries are referenced, not bundled.** The skills know which libraries to reach for (shadcn/ui, Tailwind, Base UI, Radix, Motion, GSAP, anime.js, Three.js, OGL, Lottie, Playwright, axe-core and more) and where their official sources are, in `skills/ui-build/references/libraries.md` and `skills/motion-design/references/libraries.md`. Your project installs what it uses and lists it in `CREDITS.md`.

## Make it yours

Everything works with no setup. To customize, keep your own docs in one folder (a claude.ai Project folder `dev-studio/`, `~/.dev-studio/`, or your repo's `docs/standards/`):

- `DEVELOPER_PROFILE.md` (start from the template): your machine, home stack, learning level and **Working preferences**, such as commit style, attribution trailers, whether Claude may push or open pull requests, doc voice and delivery format.
- Your own copies of any playbook or template (`TECH_STACK_PLAYBOOK.md`, `templates/<type>.md`, `DEFINITION_OF_DONE.md`, `ENGINEERING_STANDARDS.md` and so on). A copy you keep wins over the bundled one.

The order is: your words in the chat, then your Working preferences, then the repo's own guidance (`CLAUDE.md`, `AGENTS.md`), then your docs, then the skills' defaults.

An optional house style (no emojis in docs, no numbered Markdown names, no AI mentions or co-author trailers) is off by default. Turn it on in your profile; `python3 skills/dev-studio/scripts/studio.py check <repo> --house-style` enforces it.

## Requirements for the helper scripts

Nothing to configure: no hooks, no MCP servers, no environment variables. The scripts state what they need when run with `--help`:

- Python 3.8 or later, standard library only: `dev-studio`, `visual-design`, `motion-design`, `ui-build`, and `reference-study`'s color helper. Its palette sampler also needs Pillow.
- Node (18 or 20 and later, per script) with Playwright and a Chromium-based browser: `browser-qa` and `reference-study`'s measuring script.
- ffmpeg: `reference-study` recordings and palettes; the `browser-qa` motion contact sheet.
- git: `dev-studio`'s `changed` zip and commit checks.

Where a tool is missing, the skill falls back to a lighter method and says which one ran. `browser-qa`'s motion mode calls scripts in `reference-study` and `motion-design` by relative path, so install the skills together.

Self-tests:

```
python3 -I skills/dev-studio/scripts/test/run_tests.py
python3 -I skills/visual-design/scripts/test/run_tests.py
python3 -I skills/motion-design/scripts/test/run_tests.py
python3 -I skills/ui-build/scripts/test/run_tests.py
node skills/browser-qa/scripts/self-test.mjs
```

## Contributing

Persona additions follow the contributor format at the end of `skills/dev-studio/references/personas/index.md`. New quick builders follow "Adding a builder" in `skills/visual-design/references/quick-builders.md`. Keep contributions generic: no personal data, and no third-party library source code.

## Credits and license

Each skill folder has a `CREDITS.md` listing the open-source projects whose ideas were adapted and their licenses. All text and code were written fresh; no third-party source is bundled.

Released under the MIT License (see `LICENSE`).
