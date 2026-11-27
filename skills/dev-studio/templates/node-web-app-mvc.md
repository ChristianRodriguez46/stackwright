# Template: Node web app (MVC)

**Pattern:** MVC with a service layer. Routes map URLs to controllers; controllers stay thin; services hold the business rules; models are the only code that talks to the database; views are server-rendered pages.
**Use for:** apps with pages, forms, logins and a database: booking systems, trackers, admin tools.
**Proven on:** not yet; refine after the first project that uses it.

## Layout

```
<app>/
  package.json          scripts: start, dev, setup (migrate + seed), test, verify
  .env.example          every setting with a safe default; .env is never committed
  server.js             starts the app on PORT
  src/
    app.js              builds the app: middleware, routes, error handler
    config.js           reads environment variables once, validates them
    routes/             URL to controller, grouped by feature
    controllers/        read request, call a service, render or redirect
    services/           business rules (availability, pricing, booking rules)
    models/             SQL only, parameterized queries, one file per table
    middleware/         auth, CSRF, validation, rate limit, security headers, errors
    views/              page templates + partials (layout, nav, forms, flash messages)
    public/             CSS, small browser scripts, images
  db/
    migrations/         ordered SQL files
    seed.js             fake sample data so the app works on first run
  tests/
    unit/               services and validation
    integration/        HTTP tests against the app on a random port with a throwaway DB
    smoke.mjs           browser smoke script (Playwright): main pages and the main flow
  docs/                 decisions.md, one doc per feature, learning/
  README.md  CHANGELOG.md  SETUP.md
```

## Request flow

```mermaid
flowchart LR
  B[Browser] --> M[Middleware: security headers, session, CSRF, rate limit]
  M --> R[Route]
  R --> C[Controller]
  C --> V{Valid input?}
  V -- no --> F[Re-render form with errors, 422]
  V -- yes --> S[Service: business rules]
  S --> D[(Model to SQLite or Postgres)]
  S -- rule broken --> E[Friendly error, 409/403]
  C --> T[View to HTML]
  T --> B
```

## Rules that keep it fast and correct

- Contracts first: the DB schema (migrations), the route list, service function signatures and view names, written as code with stubs before builders start.
- Slices: data layer (migrations, models, seed), then services + controllers per feature, in parallel with views and styles (they use the route list and view names only).
- One command to run from a fresh clone: `npm install`, `npm run setup`, `npm start`.
- Server-ready: config only from environment variables, `PORT`, logs to stdout, a `/health` route.
- `npm run verify` = unit + integration tests + type check + `tests/smoke.mjs`.
- No server to host it yet: SQLite by default, sample data on first run, screenshots and a short GIF in the README instead of a live demo.

## Security baseline

- Passwords hashed with Argon2id or bcrypt; never stored or logged in plain text.
- Session cookies `HttpOnly`, `SameSite=Lax`, `Secure` in production; regenerate the session ID at login; expire sessions.
- CSRF token on every form that changes data.
- Server-side validation on every input; parameterized queries only; output escaped by the views.
- Authorization checked on every admin route and every object (not just hidden links).
- Rate limit on login and contact forms.
- Errors show a friendly page; details go to the log, never to the visitor.

## Known failure modes (give this list to the reviewer)

- Double booking when two people book the same slot at once (needs a transaction and a unique constraint, not just a check before insert).
- Time zones: appointments stored in local time drift; store UTC, show local.
- Admin pages reachable by URL without login, or one customer viewing another's booking.
- Session not regenerated at login (fixation); logout does not destroy the session.
- Forms without CSRF tokens; open redirects after login (`?next=` to another site).
- Mass assignment: copying the whole request body into a model (setting `is_admin`).
- Validation only in the browser.
- Stack traces on error pages; `.env` committed; secrets in logs.
- Seed or migrations not repeatable, so a fresh clone fails to start.

## README order

Description, screenshots, features, requirements (with versions), how to build, how to use, architecture (below), configuration, tests, possible improvements, license.

````markdown
## Architecture

Layout: Node web app (MVC with a service layer).

```mermaid
flowchart LR
  Browser --> Routes --> Controllers --> Services --> Models --> DB[(SQLite)]
  Controllers --> Views --> Browser
```
````

## Changelog

- First public version.
