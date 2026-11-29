# First-run setup

Load at the start of a run when this chat or workspace has no saved answers for these choices: no `DEVELOPER_PROFILE.md` with Working preferences, and nothing earlier in the conversation. Ask once, before the first commit, push or design call that depends on the answer, then remember the answers for the rest of the chat and offer to save them. Never ask again in the same chat; never block read-only work (`explain`, `review`, `ideas`, `stack`) on them: ask when the first commit or design step comes up.

Use the multiple-choice question tool when the session has one (up to 4 questions per call, recommended option first, "Other" always available); otherwise a short numbered list in text. A working-unattended session takes the defaults marked below, states them at the top of its work, and does not push.

## Batch 1: git and attribution (before the first commit)

1. **Git identity.** "Commits should carry your name and email. Paste the output of `git config user.name` and `git config user.email`, or type the name and email to use."
   - When the session can reach the owner's machine or repo, read the existing config first and confirm it instead of asking.
   - Set it for this repo only: `git config user.name "<name>"` and `git config user.email "<email>"`. Never change global config without asking.
   - Suggest the host's private no-reply address (for GitHub, `<id>+<username>@users.noreply.github.com` from the account's email settings) when the owner wants to keep their email private.
   - **Never ask for passwords, tokens or SSH keys in chat.** Push authentication stays on the owner's machine (`gh auth login`, an SSH key, a credential manager) or in the host's connected account.
2. **Push policy.** "Should I push to GitHub (or your remote) for you?"
   - Ask before each push (recommended)
   - Push when I ask; open pull requests when I ask
   - Never push: commit locally and give me the commands *(default when unattended)*
3. **Commit message style.** "How should commit messages read?"
   - Plain statements of what was done: "Added ..." for new work, "Revised ..." for changes; no prefixes, no "wip" (recommended default)
   - Conventional Commits (`feat:`, `fix:`)
   - Follow this repo's existing style
4. **AI mentions and attribution.** "Should commits, docs and code mention AI tools?"
   - No AI mentions and no co-author or session trailers anywhere
   - Keep the host's default attribution trailers in commits, nothing in docs or code
   - No preference

The answer to question 4 decides the delivery check: "No AI mentions" runs `scripts/studio.py check <repo> --no-ai-mentions`; the other answers run it without the flag.

## Batch 2: your docs (offer once, at the first `new` or `setup`)

"dev-studio ships with starter docs you can keep and edit in your own workspace, so your rules override the defaults in every project. Want copies?"
- Copy all of them to my workspace (recommended)
- Pick which ones
- Not now: use the built-in defaults

**Where they go:** an attached claude.ai Project folder `dev-studio/` (with the Projects tool), `~/.dev-studio/` when the session can reach the owner's machine, or the repo's `docs/standards/` when the owner wants them versioned with the code. Ask which when more than one is possible. Write only after a yes.

**What can be copied:**

| File | From |
|---|---|
| `DEVELOPER_PROFILE.md` | `assets/starter-docs/DEVELOPER_PROFILE.md` (fill in with the profile interview, `intake-and-shape.md` §1) |
| `ENGINEERING_STANDARDS.md` | `assets/starter-docs/ENGINEERING_STANDARDS.md` |
| `DEFINITION_OF_DONE.md` | `assets/starter-docs/DEFINITION_OF_DONE.md` |
| `ENVIRONMENT_SETUP.md` | `assets/starter-docs/ENVIRONMENT_SETUP.md` |
| `PRIVACY_AND_COMPLIANCE.md` | `assets/starter-docs/PRIVACY_AND_COMPLIANCE.md` |
| `LEARNING_AND_PORTFOLIO.md` | `assets/starter-docs/LEARNING_AND_PORTFOLIO.md` |
| `TECH_STACK_PLAYBOOK.md` | `references/playbooks/tech-stack-playbook.md` |
| `node-scaffolding.md` | `references/playbooks/node-scaffolding.md` |
| `PROJECT_SPEC_TEMPLATE.md` | `references/playbooks/project-spec-template.md` |
| `templates/<type>.md` | `templates/browser-game.md`, `templates/node-web-app-mvc.md`, ui-build's `references/ui-library-projects.md` |

Write the batch-1 answers into the copied profile's Working preferences (Git section). When the owner says "Not now", keep the answers for this chat only and mention once that `/dev-studio setup` can save them later.

## Design tools (asked by visual-design, not here)

Figma is asked about by visual-design when a design job first needs it: see `visual-design/references/tools-and-assets.md` §2.

## Re-running

`/dev-studio setup` re-asks both batches. "Change my push policy" (or any one choice) re-asks only that question and offers to update the profile.
