# Working environments: terminal and web

Load at the start of a run, after reading the owner's docs. Decide which kind of session this is, then follow its column. Re-check if the session changes (for example, the owner links their computer to a web chat).

## Telling them apart

| Sign | Terminal session | Web or app chat |
|---|---|---|
| Typical client | Claude Code in the owner's terminal or editor | claude.ai or the Claude apps, often with a cloud workspace |
| Where the project lives | The current working directory is the owner's project | Files the owner attached, a repository cloned into the workspace, or nothing yet |
| Commands | Run on the owner's machine, each one with their permission | Run in a cloud workspace; the owner's machine is out of reach unless a bridge to it is connected |
| Network and installs | Whatever the owner's machine allows | Often limited; package installs may be refused |

When unsure, check: is there a shell, and does its working directory contain the owner's project (a `.git` folder, their files)? If still unclear, ask once.

## Terminal session

- **Work in place.** Edit the owner's files directly; there is nothing to upload or zip.
- **Run commands with permission.** Scaffolders, installs, tests, builds, linters and the verify command run directly once the owner allows them. Explain a command before running anything that changes their system (global installs, deleting files, changing git history).
- **Scaffold directly.** Run the framework's official scaffolder yourself (`architecture-and-scaffold.md` §6).
- **Git in place.** Commit with the owner's identity on their branch; push only as their push policy allows (`first-run-setup.md`).
- **Browser checks** use the owner's own Playwright install when they have one (browser-qa).
- **Helper scripts** run from the owner's clone of the plugin's source repository (`tools/`), when they have one.

## Web or app chat

- **Ask for the project once.** For an existing project, ask for a zip (with `.git`), a repository link, or the files that matter. A file list (`git ls-files`) is enough for planning.
- **Build in the workspace.** When the owner asks for something to be built, build it here: scaffold in the workspace when it can run the scaffolder, or write the layout the official tool would produce. Do not make the owner run setup first unless they want to save usage.
- **Mention the faster path at the end, not the start.** At delivery, say once that next time they can run the official scaffolder on their machine (`playbooks/node-scaffolding.md`) and share the folder as a zip. It saves time and usage in the chat.
- **Deliver as files.** A zip with `.git` included, only the changed files, or snippets, by size of change (`delivery-and-git.md`). Give the commands the owner runs in their own terminal: install, run, test, push.
- **Say what could not run here.** A workspace without network, a browser or a package install leaves some checks undone. List them as the owner's to run, with the commands, and never count them as passed.
- **The owner's computer, when linked.** If the session has tools that reach the owner's machine (a desktop app bridge), treat that part of the work like a terminal session: run commands there with permission, and keep results in their folders.

## Both

- The skills, references, personas and first-run questions are the same in both; only where things run and how results are handed over change.
- Never ask for passwords, tokens or keys in either kind of session.
