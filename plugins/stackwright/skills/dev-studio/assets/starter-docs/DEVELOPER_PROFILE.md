# Developer profile

> **What this is:** dev-studio's memory of you. Copy this file to your docs folder (for example a claude.ai Project folder `dev-studio/`, `~/.dev-studio/`, or your repo's `docs/standards/`) and fill in what you like; everything is optional. dev-studio reads it at the start of a project and only asks about what is missing.
> - **Home stack** is offered as the familiar option, with links to your past projects.
> - **Learning goals** decide which stretch options it suggests and how much it explains.
> - **Machine, server and tools** decide what is realistic: database, Docker, hosting, installs.
> - **Working preferences** decide how docs, commits, branches and delivery are handled, so they are never asked again. They override the skill defaults.
>
> After a project dev-studio can offer to update this file; it asks before writing.

**Last updated:** YYYY-MM-DD

## Machines and environment

| | Primary machine | Secondary (optional) |
|---|---|---|
| Type | Laptop / desktop | |
| OS and version | | |
| Chip and RAM | | |
| Admin rights to install software? | | |

- **Windows only, WSL2?** yes / no. (Projects inside the Linux file system are much faster than under `/mnt/c/`.)
- **Editor or IDE:**
- **Browser for testing:**
- **Terminal comfort:** new / comfortable / strong
- **Git and hosting accounts:** GitHub / GitLab / other

## Servers, hosting and domains

- **Own server or VPS?**
- **Shared hosting?**
- **Domains:**
- **Cloud and hosting accounts:**
- **Monthly hosting budget:**
- **Store or developer accounts:**
- **Design tools:** Figma account to connect? yes, connected / yes, exports only / no account. Plan (if it caps MCP calls):

## Installed tools

Run the check when a project needs more than the basics:

**macOS / Linux / WSL:**
```bash
for c in "git --version" "node -v" "npm -v" "pnpm -v" "python3 --version" "uv --version" "php -v" "composer -V" "java -version" "dotnet --version" "go version" "rustc --version" "ruby -v" "flutter --version" "docker --version" "psql --version" "mysql --version" "sqlite3 --version"; do echo "== $c"; $c 2>&1 | head -1; done
```

**Windows (PowerShell):**
```powershell
"git --version","node -v","npm -v","pnpm -v","python --version","uv --version","php -v","composer -V","java -version","dotnet --version","go version","rustc --version","ruby -v","flutter --version","docker --version","psql --version","mysql --version","sqlite3 --version" | ForEach-Object { "== $_"; try { (Invoke-Expression $_ 2>&1 | Select-Object -First 1) } catch { "not found" } }
```

| Tool | Installed version | How it was installed |
|---|---|---|
| Git | | |
| Node.js / npm | | |
| Python | | |
| Docker | | |
| Databases | | |

## Experience

### Home stack(s)

| Stack | Projects built with it (links) | Comfort 1 to 5 |
|---|---|---|
| | | |

### Languages, tools and concepts

Levels: none · tried · small · comfortable · strong

| Language, tool or concept | Level | Notes |
|---|---|---|
| | | |

## Learning goals

- **Languages or frameworks to try next:**
- **Concepts to get better at:**
- **Skills to show employers or clients:**
- **Explanation while building:** Light (default) / Medium / Full
- **Exercises:** none (default) / snippet explain-back / "your turn" tasks
- **Stretch appetite:** how much new ground per project feels right

## Portfolio

- **Portfolio site:**
- **Code profile:**
- **Target roles:**

## Working preferences

Delete any line you do not care about; the skill default applies.

**Communication**
- Level of detail in updates:
- Ask first, or decide and flag assumptions:

**Docs**
- Voice: neutral / first person ("I built")
- Decisions: one `docs/decisions.md` / ADR folder
- Required files (README, CHANGELOG, SETUP, others):

**Git** (dev-studio asks these on first use; your answers go here)
- Author identity: `git config user.name` = __, `git config user.email` = __
- Push policy: ask before each push (default) / push or open PRs when I ask / never push, give me the commands
- Commit message style: "Added ..." and "Revised ...", no prefixes (default) / Conventional Commits / the repo's style
- AI mentions in commits, docs and code: none, no co-author trailers / host default trailers only / no preference
- Branch naming:

**Delivery**
- Branch or pull request / zip with `.git` / changed files only

**House style (optional; enforced by `studio.py check --house-style`)**
- [ ] No emojis in docs or UI
- [ ] No numbers in Markdown file names or headings

**Icons and assets**
- Icon library: Lucide / Heroicons / Tabler / other

**Accessibility**
- Target: WCAG 2.2 AA (default) / other

**Licensing**
- Project use: personal / commercial / both
- Licenses to avoid:

**Effort and budget**
- Base effort: medium (default) / high
- Sub-agent cap and model tiers:
- Budget: normal / tight (short iterations, frequent checkpoints)

## Project history

| Date | Project | Platform | Stack | New things learned | Repo or demo |
|---|---|---|---|---|---|
