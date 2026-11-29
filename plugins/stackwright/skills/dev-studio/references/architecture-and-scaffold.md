# Architecture, agreement and scaffold (phases 3 and 4)

Contents: 1 Start from the template · 2 What phase 3 produces · 3 Presenting and freezing · 4 Decisions document · 5 Scaffold · 6 Node scaffolding · 7 Template format · 8 Toolchain detection

## 1. Start from the template

Pick `templates/<type>.md`: the owner's own copy if they keep one, else this skill's `templates/` (`browser-game`, `node-web-app-mvc`; `ui-library` lives in ui-build's `references/ui-library-projects.md`), plus the matching past project from the profile's history if there is one. Copy its layout, pattern, data-flow diagram, slice order and failure-mode list into `.studio/ARCHITECTURE.md`, then change only what this project needs. Reuse proven parts (utilities, test helpers, page shell, docs layout, verify command, CI) and say so. Note every change: those notes refine the template at delivery. No template for this project type: design from the pattern that fits, and write a template after this phase (§7).

## 2. What phase 3 produces

**Design lane (specialists, beside the architecture work):**
- visual-design `direct` for the look: light touch for ordinary app UI, the three-direction comparison for design-led work. `mockup` only when the look or flow is new.
- motion-design `spec` for design-led work.
- reference-study first when the owner shared sites, recordings or screenshots. Never ask the owner to describe what a recording already shows.

**Here (the manager, or one architecture card on the strong tier for M and up):**
- `.studio/ARCHITECTURE.md` within the size budget: components and data flow; one Mermaid diagram of the main flow with its error branches; the data model; risks; the slice plan in dependency order.
- Backend or logic work with no UI: a flow chart of the request path (input, validation, permission check, database, response) with error branches, and a list of new or changed tables and columns.
- The data map and the cookie and storage inventory when personal data or device storage is involved (`references/privacy-and-compliance.md` §4).
- New entries in `docs/decisions.md` for significant choices (§4).
- **Acceptance criteria in `.studio/SPEC.md`, each with its test types** (unit, integration, statistics or simulation, browser smoke).

L size adds separate cards for a test plan (`TEST_PLAN.md` mapping every AC to tests) and for the tutor.

## 3. Presenting and freezing

One message, one question round:
- a summary of 5 to 8 lines: what it does, who uses it, where it lives, the key rules;
- the mockup or diagram, plus data changes;
- key decisions with a recommendation;
- open assumptions with their defaults;
- **3 to 5 possible improvements, one line each with the trade-off;**
- a section titled **"Is this the idea?"** asking whether it matches, and what is missing or wrong.

Iterate until agreed. Then **freeze SPEC.md**: ACs, out of scope, assumptions, the ideas list. Mark it frozen at the top. In learning mode run one quick checkpoint here (a short quiz works well). M size ends the chat here with the handoff checklist.

## 4. Decisions document

`docs/decisions.md`: an index, then one section per decision:
- context;
- options table: `Option | Complexity | Cost | Fit with what I know | Pros | Cons` (never "team familiarity" on a solo project);
- what I chose and why;
- consequences (what gets easier, what gets harder);
- when I would revisit.

Decision sections are titled by subject, not numbered. A standalone "help me decide between X and Y" request produces one such entry plus action items, and builds nothing.

## 5. Scaffold (phase 4)

1. **Toolchain:** copied from the template's reusable files and the matching past project, or the ecosystem's standard generator (Node: §6). Formatter, linter, type checker, and a test runner with one passing test. A CI workflow that runs the tests. The manager installs all expected dependencies. Server projects get the container-ready habits (`references/environment.md` §7).
2. **One verify command** (for example `npm run verify`): tests, type check, lint, and a browser smoke script for UI work. Builders, reviewers and CI all run it. Record it in RECON.md and every card.
3. **Contracts as code** and the small shared utilities (`references/orchestration.md` §2).
4. **Docs skeleton:** `CHANGELOG.md` (Keep a Changelog style), `ITERATION_LOG.md`, `docs/decisions.md`.
5. **`.studio/PLAN.md`:** slices in dependency order, each with its ACs, owned paths, dependencies, port and database, the skill that builds it, and done criteria. Vertical slices for independent features; horizontal slices for one big feature with a clear contract. No path owned twice. In learning mode, pick 1 to 2 exercises in the owner's format.
6. **Learning mode:** show the scaffold as a short annotated tree ("these files matter now; these are generated") and the run and test commands for the owner's machine.

Gate: install, build, lint, type check and the placeholder test all run; contracts compile; PLAN.md gives every slice an owner.

## 6. Node scaffolding

For a Node-based project, the framework's official scaffolder produces a layout that matches what the real tool generates today. How it is used depends on where the session runs (`references/working-environments.md`). `references/playbooks/node-scaffolding.md` holds known frameworks in detail (prompts and answers, Node minimums, ports, first files, doc links).

- **Terminal session with a shell in the owner's project** (Claude Code, with the owner's permission to run commands): run the scaffolder yourself, then continue.
- **Web or app chat** (a cloud workspace, no access to the owner's machine):
  - **The owner asked you to build it:** build the project yourself, starting from the scaffolder when the workspace can run it, or by writing the layout the official scaffolder would produce. Do not ask the owner to run anything first.
  - **At delivery, once:** mention that for the next project they can run the official scaffolder on their machine (the command and prompts from `node-scaffolding.md`) and share the folder as a zip. Building on that layout saves time and usage in the chat.
  - **The owner wants to save usage, or asks how to start:** give the scaffold steps below up front, and work from what they share.

1. **Check the official docs** on the framework's own site (web search), not blogs or memory: the create command, the minimum Node version against the profile, the prompts and recommended answers, the flag that stops the scaffolder from setting up git, the dev command and URL. For a framework already in `node-scaffolding.md`, re-check only if it has had a major release since that entry's changelog date.
2. **When the owner runs it (they asked to, or want to save usage), give them, in one message:**
   - the exact command with their app name (npm needs `--` before flags in `npm create`);
   - the prompts they will see and what to answer;
   - the git command, always: `cd <app> && git init && git add -A && git commit -m "init"`;
   - how to share the result: `git ls-files`, or a zip without `node_modules`;
   - the official doc links: getting started, CLI, project structure, deployment, troubleshooting.
3. **Wait** until the layout exists (or they share it). Meanwhile do only work that does not depend on it: feature questions, the spec, contract drafts.
4. **Work from the actual layout:** annotate the tree, map the template onto it, put the contracts in the real folders.

| Framework | Scaffold command (confirm on the official site before giving it) |
|---|---|
| Vite (React) | `npm create vite@latest <app> -- --template react` (`react-ts` for TypeScript) |
| Vite (Vue) | `npm create vite@latest <app> -- --template vue` (`vue-ts`) |
| Vite (Svelte) | `npm create vite@latest <app> -- --template svelte` (`svelte-ts`) |
| Next.js | `npx create-next-app@latest <app> --disable-git` |
| Nuxt | `npm create nuxt@latest <app> -- --no-gitInit` |
| SvelteKit | `npx sv@latest create <app>` |
| Astro | `npm create astro@latest <app> -- --no-git` |

- The git flags stop the scaffolder from making its own first commit. If git says "nothing to commit", the scaffolder already committed; carry on.
- **No official scaffolder** (a plain Node server or a UI library): `mkdir <app> && cd <app> && npm init -y && printf 'node_modules/\n.env\n' > .gitignore`, then the git command. Build the template's layout on what they share.
- **A framework not listed:** do step 1 in full, give the command and docs, and after the project offer to add it to the owner's copy of `node-scaffolding.md` with a changelog line.
- **Library CLIs that generate files** (shadcn `init` and `add`, for example) follow the same rule and belong to ui-build: run them when the workspace can reach the registry and the owner agrees; otherwise the owner runs them.

## 7. Template format

`templates/<type>.md`:
- when to use it, and the pattern (for example MVC with a service layer; a pure core with a browser shell);
- folder layout with what each part owns;
- a Mermaid data-flow diagram with error branches;
- slice order for building;
- rules that keep it fast and correct;
- the verify command;
- the security or performance baseline;
- known failure modes for the reviewer;
- the README Architecture section;
- reusable files from past projects;
- a changelog.

Write a new template when a project type has none, after phase 3, from that project's architecture. Refine every template at delivery with what the project taught: changed layout parts, new failure modes, reusable files. Save it to the Project with the Projects tool, after telling the owner what changed.

## 8. Toolchain detection

| Manifest | Ecosystem | Test and lint (typical; verify by running) |
|---|---|---|
| `package.json` (lockfile names the package manager) | JS / TS | `node --test`, Vitest or Jest; ESLint with Prettier, or Biome; `tsc --noEmit` or `svelte-check` |
| `pyproject.toml`, `requirements.txt` | Python | pytest, ruff, mypy |
| `composer.json` (`wp-config.php` means WordPress; `artisan` Laravel) | PHP | PHPUnit or Pest, PHPStan, Pint or PHP-CS-Fixer |
| `go.mod` | Go | `go test ./...`, `go vet`, golangci-lint |
| `Cargo.toml` | Rust | `cargo test`, clippy, `cargo fmt` |
| `build.gradle(.kts)`, `pom.xml` | Java / Kotlin | `./gradlew test` or `./mvnw test` |
| `*.csproj`, `*.sln` | C# / .NET | `dotnet test`, `dotnet format` |
| `Gemfile` | Ruby | RSpec or Minitest, RuboCop, Brakeman |
| `Package.swift` | Swift | `swift test` |
| `pubspec.yaml` | Dart / Flutter | `flutter test`, `dart analyze` |
| `project.godot` | Godot | GUT or gdUnit4, headless runs |
| `CMakeLists.txt` | C / C++ | CTest, sanitizers, clang-tidy |
| `mix.exs` | Elixir | `mix test`, Credo |

Also read `Makefile`, `justfile`, `.github/workflows/*`, `.tool-versions`, `mise.toml` and `.nvmrc`: CI files show the real commands, and the project's own scripts win. If a toolchain cannot run in this workspace, build what can be built, give the owner the commands for their machine, and state exactly what was not compiled or tested here.
