# Environment setup guide

How dev-studio works out what your machine and accounts can realistically run, and how it gets you set up from official sources before writing code, not after something fails. This is a starter copy: edit it to match your machines and tools.

Fees, free tiers and license terms change: confirm on the provider's site before relying on them.

## The environment interview

dev-studio reads `DEVELOPER_PROFILE.md` first and asks only what is missing. Answers are saved back to the profile with your OK.

| Question | Why it matters |
|---|---|
| Mac, Windows or Linux? Which chip? | Install commands differ. Windows web back ends work best in WSL2. iOS builds need a Mac. Some images and tools differ on ARM. |
| Laptop only, or a server, VPS or shared hosting? | Decides which database and hosting are realistic, and whether a server-based platform can be deployed. |
| Admin rights on the machine? | School and work laptops often block installers, so dev-studio prefers user-level installs (version managers, portable tools). |
| Which editor or IDE? | Setup steps, extensions and debugging instructions are written for it. |
| Which tools are installed? | Avoids "command not found". Missing tools get official install steps before coding starts. |
| Git identity? (`git config user.name`, `git config user.email`) | Commits are made with your name and email. |
| A domain? A hosting budget? | Free hosting is fine for practice; real public sites, WordPress and email sending need a domain. |
| Experience with Docker, cloud, Linux servers, Git? | Decides whether to use them now (a learning goal) or design for them and add them later. |

If the session can reach your computer, dev-studio runs the version checks itself. Otherwise it asks you to paste the output of the check in `DEVELOPER_PROFILE.md`.

## Operating-system notes

### macOS
- **Command line tools:** `xcode-select --install` gives `git`, compilers and `make`.
- **Package manager:** Homebrew from [brew.sh](https://brew.sh).
- **Apple Silicon:** almost everything is native; Rosetta 2 installs on first prompt for Intel-only tools. Docker images should be multi-arch (`linux/arm64`).
- **iOS and macOS apps:** Xcode from the Mac App Store.

### Windows
- **For web back ends, PHP, Python, Ruby, Docker and most open-source tooling, use WSL2.** In an admin PowerShell run `wsl --install`, then restart. Guide: [learn.microsoft.com/windows/wsl/install](https://learn.microsoft.com/windows/wsl/install).
  - Keep projects inside the Linux file system (`~/projects`), not under `/mnt/c/`: much faster, and file watching works.
  - VS Code opens WSL folders with the WSL extension (`code .` from the WSL terminal).
- **Native Windows is fine for** .NET, Unity, Godot, Unreal, Flutter, Android Studio and plain front-end work.
- **Package manager:** winget (`winget search <name>`, `winget install <id>`).
- **Line endings:** `git config --global core.autocrlf input` in WSL, plus a `.gitattributes` file.
- **PowerShell scripts** may need `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`.

### Linux
- Use the distro's package manager (`apt`, `dnf`, `pacman`) and build tools (`build-essential` on Debian and Ubuntu).
- Prefer vendor repositories or version managers for fast-moving tools (Node, Go, Rust), because distro packages can be old.

## Editors and IDEs

| Editor / IDE | Good for | Notes |
|---|---|---|
| VS Code ([code.visualstudio.com](https://code.visualstudio.com)) | Almost everything | Free. Add the language extension for your stack plus ESLint/Prettier or Biome, EditorConfig and GitLens. |
| JetBrains IDEs ([jetbrains.com](https://www.jetbrains.com)) | Deep language support | Free for students; several free for non-commercial use. Check current terms. |
| Visual Studio Community | C#/.NET, C++ on Windows | Free for individuals. |
| Xcode | iOS and macOS | Mac only. |
| Android Studio ([developer.android.com/studio](https://developer.android.com/studio)) | Android, Flutter emulators | Windows, macOS, Linux. |
| Godot, Unity, Unreal editors | Games | VS Code or Rider for scripting. |

## Installing runtimes: official sources

**Rules**
1. Install only from the official site, your OS package manager (Homebrew, winget, apt) or an official version manager.
2. Prefer a version manager when you juggle versions: [mise](https://mise.jdx.dev), nvm or fnm (Node), rustup, SDKMAN (Java), uv (Python).
3. Use LTS versions unless the project needs newer.
4. Pin the version in the project (`.nvmrc`, `.tool-versions` or `mise.toml`, `requires-python`, `go.mod`, `global.json`).
5. After installing, reopen the terminal and run the verify command.

| Tool | Official source | macOS | Windows | Linux / WSL | Verify |
|---|---|---|---|---|---|
| Git | [git-scm.com](https://git-scm.com/downloads) | `xcode-select --install` or `brew install git` | `winget install --id Git.Git -e` | `sudo apt install git` | `git --version` |
| Node.js (LTS) | [nodejs.org](https://nodejs.org) | Installer, `brew install node`, nvm or fnm | Installer, `winget install OpenJS.NodeJS.LTS`, or fnm | nvm or fnm | `node -v` |
| pnpm | [pnpm.io/installation](https://pnpm.io/installation) | per site | per site | per site | `pnpm -v` |
| Python | [python.org/downloads](https://www.python.org/downloads/) | `brew install python` or uv | Installer ("Add to PATH") or uv | `sudo apt install python3 python3-venv` or uv | `python3 --version` |
| uv | [docs.astral.sh/uv](https://docs.astral.sh/uv/) | script from site | PowerShell script from site | script from site | `uv --version` |
| PHP + Composer | [php.net](https://www.php.net/downloads), [getcomposer.org](https://getcomposer.org/download/) | `brew install php composer` or Laravel Herd | Laravel Herd, [windows.php.net](https://windows.php.net/download) or XAMPP | `sudo apt install php-cli php-mbstring php-xml php-sqlite3` + Composer | `php -v` |
| WordPress (local) | [localwp.com](https://localwp.com) or wp-env (needs Docker) | LocalWP | LocalWP | LocalWP or wp-env | Opens the local site |
| Java JDK (LTS) | Eclipse Temurin at [adoptium.net](https://adoptium.net) | Installer or SDKMAN | Installer or winget | SDKMAN or apt | `java -version` |
| .NET SDK | [dotnet.microsoft.com/download](https://dotnet.microsoft.com/download) | Installer | Installer or winget | per site | `dotnet --version` |
| Go | [go.dev/dl](https://go.dev/dl/) | Installer or `brew install go` | Installer or `winget install GoLang.Go` | Tarball per site | `go version` |
| Rust | [rustup.rs](https://rustup.rs) | rustup script | `rustup-init.exe` (needs Visual C++ Build Tools) | rustup script | `cargo --version` |
| Ruby | [ruby-lang.org](https://www.ruby-lang.org/en/downloads/) | `brew install ruby`, mise or rbenv | RubyInstaller or WSL | mise or rbenv | `ruby -v` |
| Flutter | [docs.flutter.dev](https://docs.flutter.dev/get-started/install) | per site | per site | per site | `flutter doctor` |
| Docker | [docs.docker.com](https://docs.docker.com/get-started/get-docker/) | Docker Desktop | Docker Desktop (WSL2) | Docker Engine | `docker run hello-world` |
| PostgreSQL | [postgresql.org/download](https://www.postgresql.org/download/) | Postgres.app or Homebrew | Installer | apt per site | `psql --version` |
| MySQL / MariaDB | [dev.mysql.com](https://dev.mysql.com/downloads/), [mariadb.org](https://mariadb.org/download/) | Homebrew or installer | Installer | apt | `mysql --version` |
| SQLite | [sqlite.org](https://sqlite.org/download.html) | Preinstalled | Tools zip, or through your language's driver | `sudo apt install sqlite3` | `sqlite3 --version` |

Database GUI tools: DB Browser for SQLite, DBeaver Community, pgAdmin, MySQL Workbench.

## Choosing a database for the environment

| Environment | SQLite | PostgreSQL | MySQL / MariaDB |
|---|---|---|---|
| Laptop only, no installs wanted | Yes: a file in the project | With setup | With setup |
| Laptop + Docker | Yes | Yes: a container, easy reset | Yes |
| Shared PHP hosting | Sometimes allowed | Rarely offered | Yes: the standard there |
| VPS | Yes for low traffic | Yes; you handle backups | Yes |
| PaaS or serverless | Needs persistent disk or hosted SQLite | Yes: managed Postgres | Yes: managed options exist |

**Default advice:** learning SQL or prototyping, SQLite; a multi-user app you will deploy, PostgreSQL; the host gives MySQL (WordPress, shared hosting), MySQL or MariaDB. Migrations and a query builder or ORM from day one make a later switch a moderate job, not a rewrite.

## Hosting, servers and domains

| What you are building | Server? | Database host? | Domain? | Typical options |
|---|---|---|---|---|
| Static site, docs, web game | No | No | Optional | GitHub Pages, Cloudflare Pages, Netlify, Vercel, itch.io |
| Web app or API | Yes: PaaS, serverless or VPS | Yes | Recommended; required for real users and email | Render, Railway, Fly.io; Vercel or Netlify functions, Cloudflare Workers; a VPS |
| WordPress / WooCommerce | Yes: PHP hosting | Yes: MySQL | Yes | Managed WordPress, shared hosting, VPS, WordPress.com |
| Laravel or plain PHP | Yes | Usually MySQL | Recommended | Shared hosting (check PHP version, SSH, Composer), VPS, Forge or Laravel Cloud |
| Bot | Yes: always-on or webhook | If it stores data | No | VPS, PaaS worker, serverless |
| Real-time or multiplayer | Yes, with long-lived connections | Usually | Recommended | VPS, Fly.io, Render, managed real-time |
| Mobile app | Only for accounts, sync or shared content | If there is a back end | Stores need a privacy-policy URL | App stores + your API host |
| Desktop app or CLI | No | No | Optional | GitHub Releases, itch.io, Steam, registries |

**Basics when you deploy:** a domain from a registrar pointed at your host with DNS records (`A`/`AAAA`, `CNAME`, `TXT`, `MX`); HTTPS is mandatory (most hosts do it automatically; Caddy or Certbot on a VPS); email needs a transactional service plus SPF, DKIM and DMARC; free tiers change often, some sleep when idle, set spending limits where offered.

## Docker: now or later?

Docker packages your app and its dependencies into containers that run the same anywhere; Compose starts several together. Docker Desktop is free for personal use, education, non-commercial open source and small businesses; larger organizations need a paid plan (check current terms). Docker Engine on Linux is free; Podman and Rancher Desktop are alternatives. Plan for 8 GB RAM minimum, 16 GB for comfort.

| Use Docker now when | Fine to add later when |
|---|---|
| Learning Docker is a goal | A single-service app on a PaaS or shared hosting |
| Several services (database, cache, worker) | A low-RAM laptop or no install rights |
| Deploying to a container platform | WordPress on shared hosting, static sites, mobile or desktop apps |
| You want production's database version locally | |

**Container-ready habits, in every project:** configuration from environment variables with a `.env.example`; bind `0.0.0.0` and read `PORT`; log to stdout; do not assume local disk is permanent; migrations as one command; a `/health` endpoint; pinned runtime versions.

## Cloud: now or later?

New-account credits and free plans change; check [aws.amazon.com/free](https://aws.amazon.com/free) and the Google Cloud and Azure equivalents.

| Learn cloud now when | Add it later when |
|---|---|
| Cloud skills are a goal for this project | A PaaS or static host covers the need |
| You need a specific service (object storage, email, functions) | You are still learning the language or framework |

**A good first AWS path:** IAM done safely; S3 + CloudFront for a static site; Lightsail or EC2; RDS; Lambda + API Gateway; later infrastructure as code.

**Safety checklist:**
- [ ] MFA on the root user, then stop using root; an admin user through IAM Identity Center.
- [ ] A budget with email alerts.
- [ ] Never put access keys in code or Git; use short-lived credentials or environment variables.
- [ ] One region; tag everything with the project name.
- [ ] Delete what you created when you finish practicing (NAT gateways, idle databases, forgotten instances and public IPv4 addresses are common surprise costs).

## Add it now or later?

| Thing | Now if | Fine later if | Cost of adding later |
|---|---|---|---|
| Git + a remote | Always | | Lost history |
| Automated tests | Always, from the first feature | | High |
| TypeScript | More than a few files | Tiny scripts | Moderate |
| Accounts and roles | In v1 | None planned | High |
| Database choice | | Migrations + ORM | Moderate |
| Docker | See Docker | See Docker | Low with container-ready habits |
| Cloud | See Cloud | See Cloud | Moderate |
| CI | As soon as tests exist | | Low |
| Accessibility | Always | | High |
| Privacy and consent | Analytics, ads, embeds or accounts at launch | No tracking, no personal data | Moderate, plus legal risk |
| i18n | Several languages in v1 | One language | High |
| Real-time | Ever plausible | Never planned | High |
| Mobile later | API-first back end | Web only | Moderate |

## The SETUP.md dev-studio writes for each project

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
## Troubleshooting (common errors on <your OS> and fixes)
## Deploying (host, DNS, HTTPS, environment variables; only if in scope)
```
