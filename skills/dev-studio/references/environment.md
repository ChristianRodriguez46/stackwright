# Environment: machine, tools, database, hosting

Load for `setup`, the phase 1 environment check, and whenever a project needs a tool the owner may not have. An owner's own `ENVIRONMENT_SETUP.md` has the full install table and wins where it differs; this file is the working summary. Fees, free tiers and license terms change: check the provider's own site before quoting one.

Contents: 1 The check · 2 Install rules · 3 OS notes · 4 Database by environment · 5 Hosting and domains · 6 Now or later · 7 Container-ready habits · 8 SETUP.md

## 1. The check

Read the profile first and ask only what is missing: OS and chip; admin rights; editor; laptop only, VPS or shared hosting; domain and budget; installed runtimes; experience with Docker, cloud, Linux servers and git.

When the session is linked to the owner's computer, run the version checks yourself. Otherwise ask them to paste the output.

macOS, Linux or WSL:
```bash
for c in "git --version" "node -v" "npm -v" "pnpm -v" "python3 --version" "uv --version" "php -v" "composer -V" "java -version" "dotnet --version" "go version" "rustc --version" "ruby -v" "flutter --version" "docker --version" "psql --version" "mysql --version" "sqlite3 --version"; do echo "== $c"; $c 2>&1 | head -1; done
```
Windows PowerShell:
```powershell
"git --version","node -v","npm -v","pnpm -v","python --version","uv --version","php -v","composer -V","java -version","dotnet --version","go version","rustc --version","ruby -v","flutter --version","docker --version","psql --version","mysql --version","sqlite3 --version" | ForEach-Object { "== $_"; try { (Invoke-Expression $_ 2>&1 | Select-Object -First 1) } catch { "not found" } }
```

Why each answer matters: install commands differ by OS and chip; Windows web back ends work best in WSL2; iOS builds need a Mac; locked-down laptops need user-level installs; hosting decides the database and whether a server project can go live at all.

## 2. Install rules

1. Install only from the official site, the OS package manager (Homebrew, winget, apt) or an official version manager. Never from a download mirror. Confirm the command on the tool's own site (web search) instead of from memory.
2. Prefer a version manager when versions will differ across projects (mise, nvm or fnm, rustup, SDKMAN, uv).
3. Use LTS versions unless the project needs newer.
4. Pin the version in the project (`.nvmrc`, `.tool-versions` or `mise.toml`, `requires-python`, `go.mod`, `global.json`).
5. After installing: close and reopen the terminal, then run the verify command.

Give each missing tool as one row: tool, official source, the command for the owner's OS, the verify command.

## 3. OS notes

- **macOS:** `xcode-select --install` gives git and compilers. Homebrew from its own site. iOS and macOS apps need Xcode.
- **Windows:** use WSL2 for web back ends, PHP, Python, Ruby, Docker and most open-source tooling (`wsl --install` in an admin PowerShell, then restart). Keep projects inside the Linux file system, not under `/mnt/c/`: it is much faster and file watching works. VS Code opens WSL folders through its WSL extension. Native Windows is fine for .NET, Unity, Godot, Unreal, Flutter and plain front-end work. Set `git config --global core.autocrlf input` in WSL and add a `.gitattributes`.
- **Linux:** the distro package manager plus build tools; vendor repositories or version managers for fast-moving tools, because distro packages can be old.

## 4. Database by environment

| Environment | SQLite | PostgreSQL | MySQL / MariaDB |
|---|---|---|---|
| Laptop only, no installs wanted | Best: a file in the project | Needs an install | Needs an install |
| Laptop with Docker | Fine | A container; easy reset | Same |
| Shared PHP hosting | Sometimes allowed | Rarely offered | The standard there |
| A VPS | Fine for low traffic | Install and back up yourself | Same |
| PaaS or serverless | Needs a persistent disk or a hosted service | Managed Postgres | Managed options exist |

Default advice: learning or prototyping, SQLite; a multi-user app that will be deployed, PostgreSQL; a host that gives MySQL (WordPress, shared hosting), MySQL or MariaDB. Explain the choice. Migrations plus a query builder or ORM from the first day make a later switch a moderate job; note the dialect differences (date functions, auto-increment syntax, case sensitivity).

## 5. Hosting and domains

| Building | Server? | Database host? | Domain? |
|---|---|---|---|
| Static site, portfolio, docs, browser game | No | No | Optional |
| Web app or API with a back end | Yes: PaaS, serverless functions or a VPS | Yes | Recommended; required for real users and for sending email |
| WordPress or WooCommerce | Yes: PHP hosting | Yes: MySQL or MariaDB | Yes for a real site |
| Laravel or plain PHP | Yes | Usually MySQL | Recommended |
| Bot | An always-on process or a webhook endpoint | If it stores data | No |
| Real-time or multiplayer | Yes, with long-lived connections | Usually | Recommended |
| Mobile app | Only for accounts, sync or shared content | If there is a back end | A privacy-policy URL for the stores |
| Desktop app, CLI | No | No | Optional |

Explain when deploying: a domain is bought from a registrar and pointed at the host with DNS records (A or AAAA, CNAME, plus TXT and MX for email); HTTPS is mandatory and most hosts issue certificates automatically; sign-up and reset email needs a transactional service plus SPF, DKIM and DMARC records; free tiers change, some sleep when idle and some want a card, so set spending limits.

Cloud accounts: turn on MFA for the root user and stop using it; create a budget with email alerts; never put access keys in code or git; pick one region and tag everything; delete what was created when practice ends.

## 6. Now or later

| Thing | Add now if | Fine later if | Cost of adding later |
|---|---|---|---|
| Git and a remote | Always | — | Lost history |
| Automated tests | Always, from the first feature | — | High: untested code is hard to test |
| TypeScript | More than a few files | Tiny scripts | Moderate: file by file |
| Accounts and roles | Accounts are in the first version | None planned | High: permissions touch every route |
| Database choice | — | Migrations plus an ORM or query builder | Moderate |
| Docker | Learning it is the goal; several services; a container host | One service on a PaaS or shared hosting; a low-RAM laptop | Low with the habits in §7, high without |
| Cloud | A specific service is needed, or it is the learning goal | A PaaS or static host covers it | Moderate |
| CI | As soon as tests exist | — | Low |
| Accessibility | Always | — | High: often a redesign |
| Privacy and consent | Analytics, ads, embeds or accounts at launch | No tracking and no personal data | Moderate effort; legal risk if skipped |
| i18n | Several languages in the first version | One language | High: every string |
| Real-time or multiplayer | It is ever plausible: pick a stack that supports it | Never planned | High: an architecture change |
| Mobile later | Build the back end API-first | Web only | Moderate |

## 7. Container-ready habits (every server project)

They cost nothing and make Docker, cloud or any host easy later:
1. All configuration from environment variables, with a `.env.example`.
2. Bind to `0.0.0.0` and read the port from `PORT`.
3. Log to stdout and stderr.
4. Do not assume local disk is permanent: uploads go behind a small storage interface.
5. Migrations run as one command; sample data seeds on first run.
6. A `/health` endpoint.
7. Runtime versions pinned in the repo.

## 8. SETUP.md

Written for the owner's OS and editor, from official sources:

```markdown
# Setup: <project>
## Prerequisites (with versions)
| Tool | Version | Install (official source) | Verify |
## Get the code
## Install dependencies
## Configure (.env from .env.example: what each variable means)
## Database (create, migrate, seed with fake data)
## Run it (URL to open, what you should see)
## Run the tests (what passing looks like)
## Open it in your editor (recommended extensions, how to debug)
## Troubleshooting (common errors on <OS> and fixes)
## Deploying (host, domain and DNS, HTTPS, environment variables; only if in scope)
```

`/dev-studio setup` on its own ends here: the profile's tool table updated (after a yes) and a SETUP.md the owner has run successfully.
