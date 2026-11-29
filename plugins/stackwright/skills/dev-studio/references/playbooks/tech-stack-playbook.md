# Tech stack playbook

How dev-studio helps the owner choose what to build with, then sets it up, builds it and tests it. Load for `stack`, phase 1 of `new`, and any per-language command question.
- **Part A** is the menu: platforms and stacks by project type, so the owner can see their options, what each involves, and what each would teach.
- **Part B** is the reference: commands and conventions per language, used once a stack is chosen.

**Precedence:** the owner's explicit choice, then platform and hosting constraints, then the existing codebase, then the options below. Fees, free tiers and license terms change: confirm them on the provider's own site before quoting a number or paying for anything.

An owner can keep their own copy of this file (`TECH_STACK_PLAYBOOK.md` in their docs folder); it wins where it differs.

# Part A: Choosing

## How the choice is made

Walk through these steps for every new project, skipping anything the spec or the profile already answers:

1. **Idea.** The owner brings one, or dev-studio proposes 3 to 5 tailored to their goals (`references/learning-and-portfolio.md`).
2. **Platform.** Web, desktop, mobile, CLI and so on, with what each entails (see Platforms) and the options for the project type (see the catalog).
3. **Long-term product.** A portfolio piece, something real people use, something to sell, or something that will grow (multiplayer, accounts, mobile later)? This changes what is worth setting up now.
4. **Environment check.** OS, machine, editor, server or hosting, domain, and installed tools. This decides the realistic database, hosting, Docker and cloud options (`references/environment.md`).
5. **Stack menu.** The owner's **home stack** (what they use most, with their past projects as reference) next to **stretch options**: other languages and frameworks worth learning, each with what it teaches and how far it is from what they know (see "How the stack menu is presented").
6. **Decision.** The owner picks, and the choice is recorded in `docs/decisions.md` with the reasons, including which parts are new.

**How much is new is the owner's call.** Never cap how many new things a project takes on or talk the owner out of one. Instead: name which parts are new (language, paradigm, framework, infrastructure), say which depend on the others, suggest an order to bring them in, size the project up so it gets the time it needs, and plan extra explanation and debugging time. When something breaks, isolate which new piece caused it.

## Platforms

| Platform | Where it runs | How people get it | Needs a server? | Needs a domain? | Accounts and fees | Portfolio-friendly? |
|---|---|---|---|---|---|---|
| **Static website** | Browser | A link | No; free static hosting works | Optional (recommended for a professional site) | None | High: instant link |
| **Web app** (accounts, data) | Browser | A link | **Yes**: an app server or serverless functions, plus a database | Recommended | Hosting costs (free tiers exist for small projects) | High: link plus demo account |
| **PWA** (installable web app) | Browser, installable, can work offline | A link, then "Install" | Same as web | Same as web | None | High |
| **Desktop app** | Windows, macOS, Linux | Download: itch.io, Steam, Microsoft Store, Mac App Store, GitHub Releases | Only for online features | Optional (download page) | macOS notarization needs an Apple Developer membership; a Windows code-signing certificate avoids SmartScreen warnings; Steam charges a per-app fee | Medium: needs a download, so add a video or GIF |
| **Mobile app** | iOS, Android | App stores (TestFlight or internal testing for betas) | Only for accounts, sync or shared content | Optional; the stores require a privacy-policy URL | Apple Developer membership **and a Mac with Xcode** for iOS; a one-time Google Play fee | Medium: store link or video |
| **CLI tool** | Terminal | pip or pipx, npm, Homebrew, cargo, GitHub Releases | No | No | None | Medium: README with a terminal GIF |
| **API or backend** | Server, used by other apps | A URL plus docs | **Yes** | Recommended | Hosting | Medium: live API docs (Swagger UI) |
| **Browser extension** | Chrome, Firefox, Edge | Extension stores | Usually no | No | Chrome Web Store one-time fee; Firefox and Edge free | High: store link |
| **Bot** | Discord, Slack, Telegram | An invite link | **Yes**: an always-on process or a webhook endpoint | No | None | Medium: demo server or video |
| **Console game** | PlayStation, Xbox, Switch | Console stores | n/a | n/a | Needs approval into each console maker's developer program and dev kits | A long-term goal, not a starting platform |

**Long-term costs to think about:**
- Web apps need security updates, backups and hosting bills.
- Mobile apps need a yearly fee (Apple), store reviews and updates for new OS versions.
- Desktop apps need signing and an update mechanism.
- Static sites and CLIs are the cheapest to keep alive.

## Project-type catalog

Each entry lists the platforms, the long-term questions, and stack options. **Difficulty** is general; dev-studio also judges the *distance from the owner's home stack* using their profile.

### Game

| Platform | What it entails |
|---|---|
| Web (browser) | Plays from a link, which makes it the best for portfolios. Host free on itch.io or GitHub Pages; no server unless you add online features. Limits: performance ceiling, browser audio and input quirks. |
| Desktop | Downloadable builds for Windows, macOS and Linux. itch.io is free; Steam has a per-game fee. Unsigned macOS builds show security warnings. Good for bigger or commercial games. |
| Mobile | Touch controls and short sessions. Store fees, and iOS builds need a Mac. Ads and in-app purchases bring privacy rules (tracking consent, store privacy labels). |
| Console | Requires approval into the console makers' programs; plan it as a later step. |

**Online features on any platform** (leaderboards, cloud saves, multiplayer) need a server, a database and accounts, plus anti-cheat and privacy work. Decide early whether multiplayer might ever happen, because it changes the architecture.

| Engine or framework | Language | Platforms | What you learn | Difficulty |
|---|---|---|---|---|
| Canvas 2D from scratch | JS / TS | Web | The game loop, rendering, input and collision: the fundamentals under every engine | Moderate |
| Phaser | JS / TS | Web (desktop and mobile via wrappers) | A 2D framework: scenes, physics, sprites, tweens | Beginner-friendly |
| PixiJS | JS / TS | Web | A fast 2D renderer; you write the game logic yourself | Moderate |
| Three.js / Babylon.js | JS / TS | Web | 3D math, cameras, lighting, shaders | Steep |
| Godot | GDScript (Python-like) or C# | Desktop, web, mobile | A full engine with an editor, scenes and nodes, signals. Free and open source | Beginner-friendly |
| Unity | C# | Desktop, mobile, web, consoles | An industry-common engine, component architecture, C# OOP. Check current license terms | Moderate |
| Unreal Engine | C++ / Blueprints | Desktop, consoles, mobile | AAA pipeline, 3D, visual scripting. Needs strong hardware | Steep |
| Pygame | Python | Desktop (web via pygbag) | Game-loop basics in Python | Beginner-friendly |
| LÖVE | Lua | Desktop (and mobile) | A small, fun language; simple 2D | Beginner-friendly |
| MonoGame | C# | Desktop, consoles, mobile | A code-first framework (no editor) | Moderate |
| Raylib | C (bindings for many languages) | Desktop, web | Low-level programming, C memory basics | Moderate to steep |
| Bevy | Rust | Desktop, web (WASM) | ECS architecture, Rust ownership | Steep |
| Flutter + Flame | Dart | Mobile, web, desktop | Dart, with Flutter widgets for menus | Moderate |

**Multiplayer back ends:** Node.js (ws or Socket.IO, or Colyseus), Go, Elixir (Phoenix Channels), Godot's built-in multiplayer, Nakama (open-source game server).

### Website or content site (portfolio, business, blog, docs)

| Option | Language | Needs a server? | Needs a domain? | What you learn | Notes |
|---|---|---|---|---|---|
| Hand-coded static | HTML / CSS / JS | No (free static hosting) | Optional; recommended for a real site | Semantic HTML, responsive CSS, accessibility | Great first project |
| Astro | JS/TS plus any UI framework | No (static), or yes for server rendering | Optional | Content collections, Markdown/MDX, islands | Great for blogs and docs |
| SvelteKit / Next.js / Nuxt (static export) | TS | No | Optional | Routing and prerendering in the framework | Familiar if it is the home stack |
| Eleventy / Hugo | JS / Go templates | No | Optional | Static site generators, templating | Hugo builds very fast |
| WordPress (self-hosted) | PHP + MySQL | **Yes: hosting with PHP and MySQL or MariaDB** | Yes, for a real public site | Themes, plugins, hooks, PHP, running a CMS for clients | Develop locally (LocalWP, wp-env, or a local PHP and MySQL stack). Core and plugin updates are mandatory: it is a frequent attack target |
| WordPress.com (hosted) | Mostly no code on lower plans | No | Included or optional | Content and site management | Plugins and custom code need higher plans |
| Headless CMS + front end | TS (Strapi, Directus, Payload, Decap; Sanity is hosted) | Self-hosted CMSs need a server and database | Recommended | Content modeling, APIs, preview workflows | |
| Shopify theme | Liquid | No (Shopify hosts it; subscription) | Included or optional | Liquid templates | For commerce clients |

### Web app (accounts, CRUD, dashboards, SaaS)

**Platforms:** responsive web. A PWA adds install and offline support. Later you can wrap it for the stores (Capacitor) or desktop (Tauri).

**Needs:** a server or serverless back end, a database, HTTPS, a domain for real users, and a transactional email service for sign-up and password reset.

**Long-term questions:** How many users? Teams or organizations (multi-tenant)? Payments? A mobile app later (then design an API from the start)?

| Option | Language | What you learn | Distance from JS/web | Industry use |
|---|---|---|---|---|
| SvelteKit (full-stack) | TS | Load functions, form actions, server rendering | Close | Growing |
| Next.js | TS + React | React, server components | Close | Very high |
| Nuxt | TS + Vue | Vue reactivity, composables | Close | High |
| Laravel | PHP | MVC, Eloquent ORM, queues, built-in auth; easy on shared hosting | Medium | High |
| Django | Python | ORM, free admin panel, batteries-included back end | Medium | High |
| Ruby on Rails | Ruby | Convention over configuration, Hotwire | Medium | Moderate |
| ASP.NET Core (+ Blazor) | C# | Strong typing, dependency injection, enterprise patterns | Medium to far | High (enterprise) |
| Spring Boot | Java / Kotlin | Enterprise Java, DI, JPA | Far | Very high (enterprise) |
| Go + htmx, or Go API + SPA | Go | Static types, concurrency, single-binary deploys | Medium | High |
| Phoenix LiveView | Elixir | Functional programming; real-time UI with little JavaScript | Far | Niche but loved |
| Supabase / Firebase + front end | TS | Hosted auth and database, row-level security | Close | High for MVPs; you learn less back end |

### E-commerce

| Option | Language | Hosting needs | What you learn |
|---|---|---|---|
| Shopify | Liquid / JS | Hosted SaaS; no server of your own | Themes, apps |
| WooCommerce | PHP (WordPress) | PHP and MySQL host, domain, HTTPS | Plugins, hooks, WP e-commerce |
| Custom + Stripe Checkout | Any web framework | Your server and database; the hosted payment page keeps card data off your server | Payments, webhooks, order states, idempotency |
| Medusa / Saleor | TS / Python | Self-hosted headless commerce (server and Postgres) | Commerce architecture |

Portfolio stores use **test mode only**. Real stores need terms, refund and privacy pages, and tax handling (`references/privacy-and-compliance.md`).

### API or back-end service

**Needs:** a server or serverless host and a database. A domain is recommended. Publish OpenAPI or Swagger UI docs.

| Option | Language | What you learn |
|---|---|---|
| FastAPI | Python | Type hints, async, auto-generated OpenAPI docs |
| Express / Fastify / Hono | TS | Middleware, the Node event loop |
| Go `net/http` (+ chi) | Go | Concurrency, interfaces, single-binary deploys |
| ASP.NET Core minimal APIs | C# | Typed APIs, DI |
| Spring Boot | Java / Kotlin | Enterprise API patterns |
| Laravel (API mode) | PHP | Resource controllers, Sanctum auth |
| axum | Rust | Ownership, async Rust, performance |
| Phoenix | Elixir | Fault tolerance (OTP), channels |
| GraphQL (on any of the above) | any | Schema-first API design |

### Mobile app

- iOS apps need a **Mac with Xcode** to build and test locally. Cloud build services (Expo EAS, Codemagic) can build iOS without a local Mac, but shipping still needs an Apple Developer membership.
- Android works on Windows, macOS and Linux with Android Studio.
- Both stores require a privacy-policy URL and privacy disclosures.

| Option | Language | What you learn | Distance from JS/web |
|---|---|---|---|
| Capacitor (wrap a web app) | TS + a web framework | Shipping a web app to the stores, native plugins | Closest |
| PWA (no store) | Web | Installable web apps, offline, push (with limits on iOS) | Closest; no store fees |
| React Native + Expo | TS + React | Native apps with web-like skills, EAS builds | Close |
| Flutter | Dart | One codebase for iOS, Android, web and desktop | Medium |
| Kotlin + Jetpack Compose | Kotlin | Native Android | Medium to far |
| Swift + SwiftUI | Swift | Native iOS, Apple frameworks | Far; needs a Mac |
| .NET MAUI | C# | Cross-platform C# | Medium to far |

### Desktop app

| Option | Language | What you learn | Notes |
|---|---|---|---|
| Tauri | Rust core + web UI | Small binaries, Rust basics, IPC | Medium distance |
| Electron | JS/TS + web UI | Node + Chromium, a huge ecosystem | Close; larger app size |
| .NET (WPF / WinUI; Avalonia cross-platform) | C# | Desktop UI patterns, MVVM | Medium to far |
| Qt (PySide6 or C++) | Python / C++ | A classic cross-platform UI toolkit | Check LGPL versus commercial license |
| SwiftUI (macOS) | Swift | Native Mac apps | Needs a Mac |
| JavaFX | Java / Kotlin | JVM desktop UI | Far |
| Flutter desktop | Dart | Shared code with mobile | Medium |
| Python + Tkinter | Python | Simple GUIs for tools | Close-ish |

Distribution: installers (MSI, DMG, AppImage), code signing, an auto-update channel.

### CLI tool or automation

| Option | What you learn | Distribution |
|---|---|---|
| Python (Typer, Click, argparse) | Fast to write, rich libraries | PyPI, then `pipx install` |
| Go (Cobra) | Single static binary, cross-compiling | GitHub Releases, Homebrew tap |
| Rust (clap) | A fast single binary, ownership | cargo, GitHub Releases |
| Node (commander) | npm packaging | npm |
| Bash / PowerShell | Shell scripting (OS-specific) | A script file |

### Data, visualization, ML

| Option | Language | What you learn |
|---|---|---|
| pandas / polars + Jupyter | Python | Data wrangling, notebooks |
| scikit-learn / PyTorch | Python | ML basics, deep learning |
| Streamlit / Dash | Python | Data apps as websites |
| tidyverse + Shiny | R | Statistics, academic-style analysis |
| DuckDB | SQL | Analytical SQL on local CSV or Parquet |
| D3 / Observable Plot | JS/TS | Custom interactive web visualizations |

Data sources: government open-data portals and public APIs. Check the license, keep attribution, and never use personal data without a lawful basis.

### Browser extension

| Option | What you learn |
|---|---|
| TypeScript + Manifest V3 (plain) | Extension APIs, content scripts, service workers |
| WXT (Svelte, React, Vue) | A modern extension toolchain |
| Plasmo (React-first) | Same, React-first |

Every store requires privacy disclosures. Request the minimum permissions.

### Bot or integration

| Platform | Libraries |
|---|---|
| Discord | discord.js (TS), discord.py (Python) |
| Slack | Bolt (JS, Python, Java) |
| Telegram | grammY (TS), python-telegram-bot |

Needs an always-on host or an HTTP interactions endpoint. Bot tokens are secrets.

### Real-time (chat, collaboration, live dashboards, multiplayer)

| Option | Language | Notes |
|---|---|---|
| Node (ws / Socket.IO) | TS | Most tutorials |
| Phoenix Channels / Presence | Elixir | Built for this; scales well |
| Go (WebSocket libraries) | Go | Efficient, simple deploys |
| Managed real-time (Supabase Realtime, Ably, Pusher) | TS | Fastest; less to learn about the server |
| Server-Sent Events | Any | One-way server to browser; simpler than WebSockets |

Needs a host that supports long-lived connections. Many serverless platforms do not.

## Language learning map

| Language | Style | Typical uses | What learning it teaches |
|---|---|---|---|
| JavaScript | Dynamic, multi-paradigm | Web front end, Node back end | The language of the browser |
| TypeScript | JS + static types | Same as JS | Type systems and safer refactoring |
| Python | Dynamic, readable | Back ends, data, ML, scripting | Clean code, a huge library ecosystem |
| PHP | Dynamic, web-first | WordPress, Laravel, shared hosting | How classic server-rendered web works |
| Java | Static, OOP | Enterprise back ends, Android (legacy) | OOP, design patterns, the JVM |
| Kotlin | Static, modern JVM | Android, back ends | Null safety, modern syntax on the JVM |
| C# | Static, OOP + functional | .NET back ends, Unity, Windows apps | Strong typing, LINQ, async/await |
| Go | Static, simple | Cloud services, CLIs, DevOps tools | Simplicity, goroutines, compiled deploys |
| Rust | Static, systems | Performance-critical tools, WASM, Tauri | Memory safety and ownership without a GC |
| Ruby | Dynamic, expressive | Rails web apps | Conventions, metaprogramming |
| Swift | Static | iOS and macOS apps | Apple platforms, optionals, protocols |
| Dart | Static | Flutter apps | Declarative UI across platforms |
| C | Static, low-level | Embedded, OS, engines | How memory and computers really work |
| C++ | Static, systems | Game engines, performance code | Low-level control plus abstractions |
| Elixir | Functional, BEAM | Real-time, fault-tolerant systems | Functional thinking, actor concurrency |
| Lua | Dynamic, tiny | Game scripting, embedding | A minimal language design |
| GDScript | Dynamic, Python-like | Godot games | Engine-driven development |
| SQL | Declarative | Every database-backed app | Thinking in sets, data modeling |

**Distance from the home stack:** close (same language, new framework), medium (new language, same paradigm), far (new paradigm or level).

## How the stack menu is presented

```
YOUR HOME STACK: <most-used stack from the profile>
  Reference projects: <the owner's repos that use it>
  Pick this if: you want to focus on the new problem itself and ship fastest.

STRETCH OPTIONS
  1. <stack>  (distance: close | medium | far)
     You'd learn: <2 to 3 concrete skills>
     What carries over from your home stack: <...>
     Extra setup: <installs, accounts, server or domain needs>
     Where it's used: <industry relevance>
  2. ...

RECOMMENDATION: <one option>, because <why, tied to the owner's goals and this project>
Heads-up: <anything costly to add later: Docker, auth, multiplayer>
```

No profile: skip the home-stack block and present three options with a recommendation.

# Part B: Per-language reference

Always verify commands by running them when the session can. Projects customize them (`package.json` scripts, `Makefile`, `composer.json` scripts, `justfile`), and the project's own scripts win. Install sources: `references/environment.md`. Node projects start from the framework's official scaffolder (`node-scaffolding.md`).

## Detecting an existing project

| File(s) | Ecosystem | Tool |
|---|---|---|
| `package.json` + `package-lock.json` / `pnpm-lock.yaml` / `yarn.lock` / `bun.lock(b)` | JS/TS | whichever the lockfile belongs to |
| `pyproject.toml` + `uv.lock` / `poetry.lock`; `requirements.txt` | Python | uv / poetry / pip |
| `composer.json`; `artisan` = Laravel; `bin/console` = Symfony; `wp-config.php` = WordPress | PHP | Composer |
| `go.mod` | Go | Go modules |
| `Cargo.toml` | Rust | cargo |
| `build.gradle(.kts)` + `gradlew`; `pom.xml` + `mvnw` | Java/Kotlin | Gradle / Maven (use the wrapper) |
| `*.sln`, `*.csproj` | C#/.NET | dotnet |
| `Gemfile`; `bin/rails` = Rails | Ruby | Bundler |
| `Package.swift`; `*.xcodeproj` | Swift | SwiftPM / Xcode |
| `pubspec.yaml` | Dart/Flutter | pub |
| `project.godot` | Godot | Godot editor / CLI |
| `CMakeLists.txt`, `Makefile`, `meson.build` | C/C++ | CMake / Make / Meson |
| `mix.exs` | Elixir | Mix |
| `Dockerfile`, `compose.yaml` | Container setup | Note it; Docker may not run in the workspace |

Also check `.github/workflows/*`, `.tool-versions`, `mise.toml` and `.nvmrc`: CI files show the real commands.

## Language sections

### TypeScript / JavaScript (Node)
- **New:** start from the framework's official scaffolder (Vite, SvelteKit, Next.js, Astro, Hono and others); commands, prompts and doc links are in `node-scaffolding.md`.
- **Layout:** `src/`; tests next to code (`*.test.ts`) or in `tests/`; e2e in `e2e/`.
- **Run:** `npm run dev -- --port 4101`.
- **Test:** Vitest, Playwright for end-to-end tests, or `node --test` with no dependencies, run through the project's `test` script.
- **Quality:** a type check (`tsc --noEmit`, or `svelte-check` for Svelte) and ESLint + Prettier or Biome, run through the project's scripts.
- **DB:** Drizzle or Prisma, or `pg` / `better-sqlite3` with placeholders.
- **Security:** validate request bodies at every boundary (Zod, Valibot); never put untrusted strings into `innerHTML`, `{@html}`, `dangerouslySetInnerHTML`, `eval` or `new Function`; Express: `helmet` and CSRF protection for cookie auth.
- **Gotchas:** ESM versus CommonJS (`"type": "module"`); use the Node LTS; only the manager runs `npm install` during a parallel build.

### Python
- **New:** `uv init app && cd app && uv add fastapi uvicorn && uv add --dev pytest ruff mypy httpx`.
- **Layout:** `src/<package>/`, `tests/`; tool config in `pyproject.toml`.
- **Run:** `uv run uvicorn app.main:app --reload --port 4101`; Django: `uv run python manage.py runserver 4101`.
- **Test / quality:** `uv run pytest`; `uv run ruff check .`, `uv run ruff format --check .`, `uv run mypy .`.
- **DB:** SQLAlchemy 2 + Alembic, or the Django ORM.
- **Security:** Pydantic validation; never build SQL with f-strings; Jinja2 autoescape on; no `shell=True`; `secrets` for tokens; argon2 or bcrypt for passwords; Django `DEBUG=False` in production.

### PHP
- **New (plain):** `public/index.php` front controller, `src/` (PSR-4 via Composer), `config/`, `templates/`, `migrations/`, `tests/`.
- **New (framework):** `composer create-project laravel/laravel app`; `composer create-project symfony/skeleton app`.
- **Run:** `php -S localhost:4101 -t public` (development only), or `php artisan serve --port=4101`.
- **Test / quality:** `vendor/bin/phpunit` or `vendor/bin/pest`; `vendor/bin/phpstan analyse`; `vendor/bin/pint --test`; `declare(strict_types=1);`.
- **DB:** PDO with `ERRMODE_EXCEPTION` and `ATTR_EMULATE_PREPARES => false`, prepared statements only.
- **Security:** `htmlspecialchars($v, ENT_QUOTES, 'UTF-8')`; `password_hash()` / `password_verify()`; `session_regenerate_id(true)` on login; `hash_equals()` for CSRF tokens; `random_bytes()`; production `display_errors=Off`; uploads outside `public/`. WordPress: nonces, `sanitize_*()`, `esc_*()`, `$wpdb->prepare()`.

### Go
- **New:** `go mod init example.com/app`; `cmd/app/main.go`, `internal/...`.
- **Run / test / quality:** `go run ./cmd/app`, `go test ./... -race`, `go vet ./...`, `gofmt -l .`, `golangci-lint run`.
- **Web and DB:** `net/http` (method and path patterns since 1.22) or chi; `database/sql` + pgx or SQLite drivers, sqlc, goose or golang-migrate.
- **Security:** `html/template`, SQL placeholders, server timeouts and context deadlines.

### Rust
- **New / run / test:** `cargo new app`, `cargo run`, `cargo test`.
- **Quality:** `cargo clippy --all-targets -- -D warnings`, `cargo fmt --check`.
- **Libraries:** axum + tokio (web), clap (CLI), serde, sqlx, thiserror / anyhow, Bevy (games), Tauri (desktop).
- **Gotchas:** slow builds: `cargo check` while iterating; give each parallel agent its own `CARGO_TARGET_DIR`.

### Java / Kotlin
- **New:** Spring Initializr (start.spring.io) or `gradle init`.
- **Run / test:** `./gradlew bootRun`, `./gradlew test` (or `./mvnw`); JUnit 5, AssertJ, Mockito; Testcontainers needs Docker.
- **Quality:** Spotless, Checkstyle; ktlint and detekt for Kotlin. **DB:** Flyway or Liquibase with JPA or jOOQ.
- **Security:** Spring Security (deny by default), `@Valid`, bound parameters only.

### C# / .NET
- **New:** `dotnet new sln -n App`, `dotnet new webapi -n App.Api`, `dotnet new xunit -n App.Tests`, `dotnet sln add ...`.
- **Run / test / quality:** `dotnet run --project App.Api --urls http://localhost:4101`, `dotnet test`, `dotnet format --verify-no-changes`; nullable reference types on.
- **DB:** EF Core migrations, or Dapper with parameters. **Security:** ASP.NET Core Identity, antiforgery tokens.

### Ruby / Rails
- `rails new app` (`--api`, `-d postgresql`); `bin/rails server -p 4101`; `bin/rails test` or `bundle exec rspec`; `bundle exec rubocop`, `bundle exec brakeman`. Strong parameters; never interpolate into `where`.

### Swift
- `swift package init --type executable`; Vapor for server-side; `swift test`. App targets need Xcode on a Mac: in a Linux workspace, test platform-independent logic and state what was not compiled.

### Dart / Flutter
- `flutter create app`; `flutter test`, `dart analyze`, `dart format --set-exit-if-changed .`. Integration tests need an emulator or device.

### Godot
- Create the project in the editor; scenes in `scenes/`, scripts in `scripts/`. GUT or gdUnit4 for tests; `godot --headless` for CI. Web exports need specific server headers for threads; check the docs for your version.

### C / C++
- `cmake -S . -B build -DCMAKE_BUILD_TYPE=Debug && cmake --build build && ctest --test-dir build --output-on-failure`.
- `-Wall -Wextra -Wpedantic -Werror`, `-fsanitize=address,undefined`, clang-format, clang-tidy. C++: RAII and smart pointers; C: check bounds, `snprintf`, every return value.

### Elixir
- `mix new app` / `mix phx.new app`; `mix test`, `mix format --check-formatted`, `mix credo`; Ecto migrations.

## Local test environment (parallel-safe)

| Agent | Port | Test DB |
|---|---|---|
| Builder 1 | 4101 | `.studio/tmp/builder1.db` or schema `builder1` |
| Builder 2 | 4102 | `.studio/tmp/builder2.db` |
| Test author | 4110 | `.studio/tmp/tests.db` |
| QA runner | 4120 | `.studio/tmp/qa.db` |
| Design and accessibility reviewer | 4130 | `.studio/tmp/design.db` |

Start the test server only when the owner has asked for the tests to run, and stop it as soon as they finish:

```bash
rm -f .studio/tmp/qa.db && <migrate command pointing at .studio/tmp/qa.db>
# start the app with PORT=4120 and DATABASE_URL=sqlite:///.studio/tmp/qa.db in a second terminal
# wait until http://localhost:4120/health answers, then run:
<test command>
# then stop the server
```

Never test against production or real data. If the production database engine cannot run in the workspace, test on SQLite only when the SQL is portable, and list what was not tested against the real engine. Browser checks and screenshots are browser-qa's job.

## Optional CI (GitHub Actions)

```yaml
name: ci
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      # set up the toolchain (setup-node / setup-python / setup-go / ...)
      - run: <install>
      - run: <lint>
      - run: <typecheck>
      - run: <test>
```

## Front-end choices

- **Vanilla HTML, CSS and JS** for a few pages with little state; **a framework** for many interactive components, routing or complex state.
- **Styling and components:** ui-build owns this and holds the library guide (`ui-build/references/libraries.md`). Animation picks belong to motion-design (`motion-design/references/libraries.md`). Keep design tokens in the Tailwind theme, or in CSS custom properties without Tailwind.
- **Icons:** inline SVG from one library per project (Lucide by default; Heroicons or Tabler also fit).
- **Forms:** server-side validation always.
- **Images:** correct dimensions, modern formats, `loading="lazy"` below the fold, `alt` text.
- **Fonts:** self-hosted where privacy rules apply (`references/privacy-and-compliance.md`).
