# Engineering baselines

Load when writing or reviewing code. An owner's own `ENGINEERING_STANDARDS.md` wins where it differs, and a project's own consistent conventions win over both (note the difference). Put a one-page digest of the parts a card needs in `.studio/standards/` for sub-agents.

Contents: 1 Principles · 2 Naming · 3 Comments · 4 Security · 5 API and errors · 6 Data · 7 Testing · 8 Performance · 9 Logging · 10 Dependencies · 11 Static sites and games · 12 Per-language security notes

## 1. Principles

1. Working and secure first, clean second, styled third.
2. Build only what was agreed; ideas go in the SPEC's ideas list.
3. Prefer boring, explicit code.
4. Small units: a function does one thing. Question any function over about 40 lines or nested more than 3 levels.
5. No magic values: named constants.
6. Fix small problems you touch; log bigger ones as tech debt instead of widening scope silently.
7. Follow the project's files and conventions. Descriptive file names, no version suffixes: version control keeps the history.

## 2. Naming

Names should make the code readable without comments.

| Rule | Good | Bad |
|---|---|---|
| Say what the value holds | `full_name`, `first_name` | `x`, `data`, `temp`, `val`, `obj`, `thing` |
| Functions are verb + thing | `get_program`, `save_feedback`, `send_reset_email` | `program`, `feedbackHandler2` |
| Do not repeat parameters in the name | `get_program($program_id)` | `get_program_by_id($program_id)` |
| `_by_x` only to tell alternate lookups apart | `get_program_by_reference_code($code)` beside `get_program($id)` | `_by_id` everywhere |
| Booleans ask a question | `is_active`, `has_phone`, `can_edit` | `active`, `phone_flag` |
| Include units and formats | `timeout_seconds`, `price_cents`, `created_at` | `timeout`, `price` |
| Collections plural, items singular | `programs`, `program` | `program_list_array` |
| Short but clear, 1 to 3 words | `program_name` | `program_name_string_value` |
| Single letters only as loop counters | `i`, `j` | `p`, `d` as real variables |
| Only common abbreviations | `id`, `url`, `db`, `api` | `usr`, `cfg`, `mgr` |
| Reuse schema names in code | column `program_id`, variable `program_id` | `pid`, `progId` |

Case style follows the ecosystem unless the project differs: snake_case for Python, Rust, Ruby and SQL; camelCase for JS/TS, Go, Java, Kotlin and C#; PascalCase for types; UPPER_SNAKE for constants; kebab-case files in JS/TS unless the framework says otherwise. SQL tables are plural snake_case; migrations are named by timestamp and description.

In a review, a rename is low priority unless the name is actively misleading (it says one thing and holds another). A rename must update every use.

## 3. Comments and docs in code

- A docstring on every function and endpoint: purpose, parameters, return value, errors. Use the ecosystem's format.
- Inline comments explain why, not what: non-obvious logic, workarounds, security or performance decisions.
- No comments that restate the code. No dead code: delete it.
- `TODO(reason): ...`; every TODO left at delivery is listed in the delivery notes.
- No teaching in comments, and no mention of how the code was produced.

## 4. Security

Applies to every project unless the SPEC marks an item not applicable.

**Access control**
- Check authentication and role permission on the server for every action. Hiding a button is not access control.
- Deny by default: new routes are private until someone decides otherwise.
- Object-level access: user A must not reach user B's record by changing an id.

**Input**
- Validate every input on the server: type, length, required, allowed values, format. Client-side validation is a UX feature only.
- Reject unexpected fields.

**Injection**
- SQL: parameterized queries or the ORM's bound parameters only. Whitelist identifiers (sort column, direction) against a fixed list.
- Shell: avoid input in commands; if unavoidable, an argument array, never a shell string.
- Paths: normalize and confirm the result stays inside the allowed directory.

**Output**
- Escape for the context: HTML body, attribute, JavaScript, URL, CSS. Use the template engine's auto-escaping; treat every raw or unescaped helper as a review flag.

**Requests**
- CSRF protection on every state-changing request when cookies carry auth.
- CORS: an explicit origin allow-list, never `*` with credentials.
- SSRF: when the server fetches user-supplied URLs, allow-list hosts and block private and metadata ranges.
- Rate-limit public and auth endpoints: login, sign-up, reset, contact forms, anything that sends email.

**Auth and sessions**
- Passwords hashed with Argon2id or bcrypt. Never a home-made scheme.
- Session cookies `HttpOnly`, `Secure`, `SameSite=Lax` or `Strict`; regenerate the session id at login and on privilege change.
- Reset tokens random, single-use, short-lived, stored hashed; the same response whether or not the email exists.

**Secrets**
- From environment variables or a secrets manager. Commit `.env.example`; keep `.env` in `.gitignore`. Never on a command line or in a log.

**Uploads**
- Check size and type by content. Store outside the web root under random names; serve through a controller that checks access.

**Errors and logs**
- Responses never show stack traces, SQL or internal paths. Logs hold no passwords, tokens, card numbers or needless personal data.

**Headers (web)**
- Content-Security-Policy, Strict-Transport-Security on HTTPS sites, `X-Content-Type-Options: nosniff`, Referrer-Policy, `frame-ancestors`.

**Dependencies**
- Commit the lockfile; run the ecosystem's audit before delivery.

Privacy is the other half: `references/privacy-and-compliance.md`.

## 5. API and errors

| Code | When |
|---|---|
| 200, 201, 204 | Success with a body; created; success with no body |
| 400 | Malformed request |
| 401 | Not signed in |
| 403 | Signed in but not allowed |
| 404 | Not found, or the caller may not know it exists |
| 409 | Conflict (duplicate, stale version) |
| 422 | Valid syntax, failed validation |
| 429 | Rate limited (send `Retry-After`) |
| 500 | Unexpected server error, generic message only |

One error shape everywhere:
```json
{ "error": { "code": "validation_failed", "message": "Some fields need attention.", "fields": { "email": "Enter a valid email address." } } }
```

- Catch exceptions at the request boundary and map them to that shape.
- Transactions for every multi-step write.
- Timestamps ISO 8601 in UTC; store UTC, convert at display.
- Money as integer minor units plus a currency code, never floats.
- Lists paginated with a default limit, a maximum, and a total or next cursor.
- Idempotency keys for payment-like or duplicate-sensitive POSTs.
- Version a public API once outside consumers exist.

## 6. Data

- Every schema change is a migration with a rollback, or a note saying why it has none.
- Constraints live in the database too: `NOT NULL`, `UNIQUE`, foreign keys, `CHECK`.
- Index foreign keys and columns used in `WHERE`, `JOIN` or `ORDER BY` on hot paths, when the data size justifies it now (see the scale rule in `references/review-lanes.md` §5).
- No `SELECT *` in application code. No N+1 queries. Every unbounded query gets a `LIMIT`.
- Standard columns: `id`, `created_at`, `updated_at`; `deleted_at` only if the SPEC asks for soft delete.
- Seed and fixture data is fake.

## 7. Testing

A pyramid: many fast unit tests, some integration tests (HTTP and database), a few end-to-end tests on critical flows. One browser smoke script is usually enough for M.

For each acceptance criterion cover: the happy path; each error status the endpoint can return; each role, including **at least one that must be denied**; edge cases (empty, maximum length, maximum plus one, duplicates, missing records, unicode, whitespace-only, concurrent edits where relevant); the transaction rolling back on failure.

- Never against production, a live domain or a real database. A temporary local server and a throwaway database built from the project schema; where no server is possible, assert-based unit and logic tests.
- Tests are independent and deterministic: inject the clock and the random source.
- Balance and tuning get statistics or simulation tests with fixed seeds.
- Names describe behavior: `test_guest_cannot_delete_feedback`.
- Coverage is a signal, not a target. A flaky test is a bug.
- Skip trivial getters, framework internals and one-off scripts.
- If something cannot be tested here, write down exactly what and why.

Parallel-safe local run:
Start the test server only when the owner has asked for the tests to run, and stop it as soon as they finish:

```bash
rm -f .studio/tmp/qa.db && <migrate command pointing at .studio/tmp/qa.db>
# start the app with PORT=4120 and DATABASE_URL=sqlite:///.studio/tmp/qa.db in a second terminal
# wait until http://localhost:4120/health answers, then run:
<test command>
# then stop the server
```
If the production database engine cannot run here, test on SQLite only when the SQL is portable, and list what was not tested against the real engine.

## 8. Performance

- No N+1 queries; no unbounded loops or queries over user-controlled sizes.
- No O(n²) work on hot paths when O(n) or O(n log n) exists.
- Close files, connections and streams; no leaked listeners or timers.
- Cache only with a clear invalidation rule.
- Front end: images sized and compressed, lazy-load below the fold, no render-blocking scripts without need, a lean bundle. React and Next.js: `references/react-review-rules.md`.

## 9. Logging

Structured logs with levels; a request id on every line of a request; decisions and failures, not noise; never secrets or full personal data. Services expose `/health`, plus `/ready` if they have dependencies.

## 10. Dependencies

Prefer the standard library and the framework's built-ins. Before adding a package: is it maintained; is its license compatible and recorded; is it reasonably used; does it bloat the build; could this be written in under 30 lines. Only the manager adds dependencies during a parallel build.

## 11. Static sites and games

- No untrusted strings in HTML sinks (`innerHTML` and friends). Validate everything read from storage or the URL.
- No third-party requests without a reason; self-host fonts.
- Storage access goes through one safe wrapper that survives a blocked or full store.
- Games: a fixed-step loop, a pure core separate from the browser shell, seeded random for repeatable tests, pause when the tab is hidden.

## 12. Per-language security notes

| Ecosystem | Watch for |
|---|---|
| JS / TS | Validate request bodies at every boundary (Zod or Valibot). Never untrusted strings in `innerHTML`, `{@html}`, `dangerouslySetInnerHTML`, `eval`, `new Function`. Express: helmet and CSRF for cookie auth. ESM versus CommonJS |
| Python | Pydantic for input; never SQL by f-string; Jinja autoescape on; never `shell=True`; `secrets` for tokens; Django `DEBUG=False` in production |
| PHP | `declare(strict_types=1)`; PDO with exceptions and real prepared statements; `htmlspecialchars(..., ENT_QUOTES, 'UTF-8')`; `password_hash` and `password_verify`; `session_regenerate_id(true)` at login; `hash_equals` for CSRF tokens; `random_bytes`; uploads outside `public/`. WordPress: nonces, `sanitize_*` in, `esc_*` out, `$wpdb->prepare()` |
| Go | `html/template`; SQL placeholders; server timeouts and context deadlines; `go test -race` |
| Rust | `clippy -D warnings`; sqlx with bound parameters |
| Java, Kotlin, C# | The framework's security module with deny by default; bean validation; bound parameters; antiforgery tokens |
| Ruby | Strong parameters; never interpolate into `where`; brakeman |
| C, C++ | Warnings as errors, sanitizers in tests, bounds checks, RAII and smart pointers in C++ |
