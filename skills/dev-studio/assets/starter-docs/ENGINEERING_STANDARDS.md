# Engineering standards

House rules for every project built with dev-studio. Sub-agents read this file (or a one-page digest of it) before they build or review anything. This is a starter copy: edit it to match how you work.

**Precedence:** what you say in the conversation, then the Working preferences in `DEVELOPER_PROFILE.md`, then this file, then the skill's built-in baselines. When a project's existing code consistently does something differently, follow the project and note the difference.

## Principles

1. **Working and secure first, clean second, styled third.** Polish code that does not work yet and you will polish it again.
2. **Build only what was agreed.** Ideas go in the ideas list in `SPEC.md`, not into the code.
3. **Prefer boring, explicit code.** Clever code costs every future reader.
4. **Small units.** A function does one thing. If you need "and" to describe it, split it. Question a function longer than about 40 lines or nested more than 3 levels deep.
5. **No magic values.** Use named constants (`MAX_TITLE_LENGTH = 120`), not a bare `120` scattered through the code.
6. **Leave it better.** Fix small problems you touch, and log bigger ones as tech debt instead of silently expanding scope.

## Naming

| Rule | Good | Bad |
|---|---|---|
| Say what the value holds | `full_name`, `first_name` | `x`, `data`, `temp`, `val`, `obj` |
| Functions start with a verb + the thing | `get_program`, `save_feedback`, `send_reset_email` | `program`, `feedbackHandler2` |
| Do not repeat parameters in the name | `get_program($program_id)` | `get_program_by_id($program_id)` |
| Use `_by_x` only to tell apart alternate lookups | `get_program_by_reference_code($code)` next to `get_program($id)` | `_by_id` everywhere |
| Booleans are yes/no questions | `is_active`, `has_phone`, `can_edit` | `active`, `phone_flag` |
| Include units and formats | `timeout_seconds`, `price_cents`, `created_at` | `timeout`, `price`, `created` |
| Collections plural, items singular | `programs` / `program` | `program_list_array` |
| Short but clear (1 to 3 words) | `program_name` | `program_name_string_value` |
| Single letters only for loop counters | `for (i = 0; ...)` | `p`, `d`, `n` as real variables |
| Only common abbreviations | `id`, `url`, `db`, `api`, `html` | `usr`, `cfg`, `mgr` |
| Code reuses schema names | column `program_id`, variable `program_id` | `pid`, `progId` |

**Case style per ecosystem** (follow the project if it differs):

| Ecosystem | Variables / functions | Types / classes | Constants | Files |
|---|---|---|---|---|
| Python | `snake_case` | `PascalCase` | `UPPER_SNAKE` | `snake_case.py` |
| PHP | `snake_case` or `camelCase` (match project) | `PascalCase` | `UPPER_SNAKE` | PSR-4: `PascalCase.php` for classes |
| JS / TS | `camelCase` | `PascalCase` | `UPPER_SNAKE` | `kebab-case.ts` or match framework |
| Go | `camelCase` (exported `PascalCase`) | `PascalCase` | `PascalCase` / `camelCase` | `snake_case.go` |
| Rust | `snake_case` | `PascalCase` | `UPPER_SNAKE` | `snake_case.rs` |
| Java / Kotlin / C# | `camelCase` | `PascalCase` | `UPPER_SNAKE` (C#: `PascalCase`) | `PascalCase.java/.kt/.cs` |
| Ruby | `snake_case` | `PascalCase` | `UPPER_SNAKE` | `snake_case.rb` |
| SQL | `snake_case` tables (plural) and columns | | | `YYYYMMDDHHMM_description.sql` |

**Files:** descriptive names with no version numbers (`feedback_api.php`, not `feedback_api_v2.php`). Version control keeps the history.

## Comments and docs in code

- **Every function and endpoint gets a docstring**: purpose, parameters, return value, errors. Use the ecosystem's format (PHPDoc, JSDoc/TSDoc, Python docstrings, rustdoc, Javadoc, XML docs).
- **Inline comments explain why, not what.** Comment non-obvious logic, workarounds (with a link to the issue), and performance or security decisions.
- **Do not write comments that restate the code.**
- **Do not commit dead code.** Delete it; git remembers it.
- **TODOs carry a reason**: `TODO(reason): ...`. Every TODO left at delivery is listed in the delivery notes.

## Security baseline

Aligned with the OWASP Top 10. Every item applies to every project unless the spec marks it N/A.

**Access control**
- Check authentication and role permission on the server for every action. Hiding a button is not access control.
- Deny by default. New routes are private until someone decides otherwise.
- Check object-level access: user A must not read or edit user B's record by changing an ID (IDOR).

**Input**
- Validate every input on the server: type, length, required fields, allowed values, format. Client-side validation is only a UX feature.
- Reject unexpected fields rather than silently storing them.

**Injection**
- SQL: parameterized queries or the ORM's bound parameters only. Whitelist identifiers (sort column, direction) against a fixed list.
- Shell: avoid running shell commands with input; if unavoidable, pass an argument array, never a shell string.
- Paths: never join user input into a file path without normalizing it and checking it stays inside the allowed directory.

**Output**
- Escape output for its context: HTML body, attribute, JavaScript, URL, CSS.
- Use the template engine's auto-escaping; treat every "raw" helper as a review flag.
- JSON responses get `Content-Type: application/json`.

**Requests**
- CSRF protection on every state-changing request when cookies carry auth.
- CORS uses an explicit allow-list of origins, never `*` with credentials.
- SSRF: if the server fetches user-supplied URLs, allow-list hosts and block private and metadata IP ranges.
- Rate-limit public and auth endpoints: login, signup, password reset, contact forms, anything that sends email.

**Auth and sessions**
- Hash passwords with Argon2id or bcrypt (`password_hash()` in PHP). Never MD5 or SHA-1, never a home-made scheme.
- Session cookies `HttpOnly`, `Secure`, `SameSite=Lax` (or `Strict`); regenerate the session ID on login.
- Password-reset tokens are random, single-use, short-lived and stored hashed.

**Secrets**
- From environment variables or a secrets manager; never committed. Commit `.env.example` with placeholders; keep `.env` in `.gitignore`.

**File uploads**
- Check size and type (by content, not extension). Store outside the web root under random names; serve through a controller that checks access.

**Errors and logs**
- Error responses never show stack traces, SQL or internal paths.
- Log details server-side, without passwords, tokens, full card numbers or unnecessary personal data.

**Headers (web):** `Content-Security-Policy`, `Strict-Transport-Security` (HTTPS), `X-Content-Type-Options: nosniff`, `Referrer-Policy`, `frame-ancestors` (or `X-Frame-Options`).

**Dependencies:** commit the lockfile; run the ecosystem's audit (`npm audit`, `pip-audit`, `composer audit`, `cargo audit`, `bundle audit`) before delivery.

**Privacy and consent** (full rules in `PRIVACY_AND_COMPLIANCE.md`):
- Non-essential cookies and storage load only after opt-in consent for EU and UK visitors; "Reject all" is as easy as "Accept all".
- Honor Global Privacy Control.
- A privacy policy whenever personal data is collected.
- Collect the minimum, set retention periods, give account holders export and delete.
- Self-host fonts, click-to-load embeds, CDN scripts pinned with Subresource Integrity.
- Payments only through a hosted checkout.

## API and error conventions

| Code | When |
|---|---|
| 200 | Success with a body |
| 201 | Created (include the resource or its location) |
| 204 | Success with no body |
| 400 | Malformed request |
| 401 | Not signed in |
| 403 | Signed in but not allowed |
| 404 | Not found, or exists but the caller may not know it exists |
| 409 | Conflict (duplicate, stale version) |
| 422 | Valid syntax, failed validation rules |
| 429 | Rate limited (send `Retry-After`) |
| 500 | Unexpected server error (generic message only) |

One error shape, everywhere:

```json
{
  "error": {
    "code": "validation_failed",
    "message": "Some fields need attention.",
    "fields": { "email": "Enter a valid email address." }
  }
}
```

- Catch exceptions at the request boundary and map them to that shape.
- Transactions for every multi-step write.
- Timestamps ISO 8601 in UTC; convert at display time.
- Money in integer minor units (`price_cents`) plus a currency code, never floats.
- Paginate lists with a default and maximum limit, and the total or a next cursor.
- Idempotency keys for payment-like or duplicate-sensitive POSTs.
- Version public APIs (`/api/v1/...`) once outside consumers exist.

## Data and database

- Every schema change is a migration with a rollback, or a note on why it cannot have one.
- Constraints in the database too: `NOT NULL`, `UNIQUE`, foreign keys, `CHECK`.
- Index foreign keys and columns used in `WHERE`, `JOIN` or `ORDER BY` on hot paths.
- No `SELECT *` in application code.
- Avoid N+1 queries (JOIN, `IN (...)`, eager loading).
- Every unbounded query gets a `LIMIT`.
- Standard columns: `id`, `created_at`, `updated_at`; `deleted_at` only for soft delete.
- Seed and fixture data is fake: `example.com` addresses, `555-01xx` numbers.

## Testing

**Shape:** a pyramid: many unit tests, some integration tests (HTTP and DB), a few end-to-end tests on the critical flows.

**For each acceptance criterion cover:** the happy path; each error status; each role, including at least one that must be denied; edge cases (empty input, max length and max length + 1, duplicates, missing records, unicode, whitespace-only, concurrent edits); rollback on failure.

**Skip:** trivial getters and setters, framework internals, one-off scripts.

**Rules**
- Never test against production, a live domain or a real database. Use a temporary local server and a throwaway database.
- Tests are independent and order does not matter.
- Test names describe behavior: `test_guest_cannot_delete_feedback`.
- Coverage is a signal, not a target.
- A flaky test is a bug: fix it or quarantine it with an issue.
- What cannot be tested in the workspace is written down in the delivery notes.

## Performance

- No N+1 queries; indexes exist for the queries you wrote.
- No unbounded loops or queries over user-controlled sizes.
- No O(n²) work on hot paths when O(n) or O(n log n) exists.
- Close files, connections and streams; do not leak listeners or timers.
- Cache only with a clear invalidation rule.
- Front end: images sized and compressed, lazy-load below the fold, no needless render-blocking scripts, a lean bundle.

## Logging and observability

- Structured logs with levels (`debug`, `info`, `warn`, `error`) and a request ID on every line of a request.
- Log decisions and failures, not noise; never secrets or full personal data.
- Services expose `/health` (and `/ready` when they have dependencies).

## Dependencies

- Prefer the standard library and the framework's built-ins.
- Before adding a package: actively maintained, license compatible and recorded in `CREDITS.md`, reasonably popular, does not bloat the build, and not something you could write in under 30 lines.
- Only the manager adds dependencies during parallel builds; builders request them in their report.

## Version control

Fill in your choices (dev-studio asks for them on first use and offers to save them in your profile):
- **Commit messages:** for example, plain statements of what was done: "Added ..." for new work, "Revised ..." for changes, no prefixes or "wip". Or Conventional Commits.
- **Author identity:** your `git config user.name` and `user.email`.
- **AI attribution:** whether commits, docs and code may mention AI tools or carry co-author trailers.
- **Pushing and merging:** whether dev-studio may push, open pull requests or merge, or only gives you the commands.
- **Branches:** names describe the work; optionally freeze working code on its branch before testing and put testing fixes on `<project>-testing`.
- Never commit secrets, `.env`, dependency folders, build output or `.studio/`.

## Code review

| Dimension | Look for |
|---|---|
| Security | The security baseline in full |
| Correctness | Every acceptance criterion; edge cases; error handling; off-by-one; null or empty; races; types; transactions |
| Performance | The performance list |
| Maintainability | Naming, single responsibility, duplication, dead code, fit with project patterns, test quality |

| Severity | Meaning | Blocks delivery? |
|---|---|---|
| Critical | Security hole, data loss or corruption, crash, a failing acceptance criterion | Yes |
| Major | Wrong behavior in a realistic case, missing permission check on a secondary path, serious performance problem | Yes |
| Minor | Low-impact edge-case bug, naming or structure that hurts readability | No (log it) |
| Nit | Style preference | No |

Each finding is one line: `[Severity · confidence · type] file:line — what fails, in a concrete scenario → suggested fix`. A finding with no scenario is a question.

```markdown
## Code review: <scope>
### Summary
### Findings
| Severity | Confidence · type | Location | Failure scenario | Suggested fix |
|---|---|---|---|---|
### What looks good
### Not checked, and why
### Verdict
Approve | Request changes | Needs discussion
```

## Documentation

- **SETUP.md** (every project): install and run on your OS and editor; prerequisites with versions and official sources, configuration, database, run, test, troubleshooting.
- **README** (new projects): what it does; screenshots (and a short GIF without a live demo); features; requirements with versions; how to build; how to use; architecture with a Mermaid diagram; configuration; tests; possible improvements; license.
- **Feature doc** (`docs/<feature>.md`): what it does, roles, pages and endpoints, request and response examples, status codes, DB changes, configuration, how to test, a changelog.
- **Decisions** (`docs/decisions.md`): one section per decision with context, options considered (complexity, cost, fit with what you know, pros, cons), what was chosen and why, consequences, when to revisit.
- **CHANGELOG** ([Keep a Changelog](https://keepachangelog.com) style).
- **Learning notes** (`docs/learning/`) in learning mode.
- Doc voice, emoji use and file naming follow your Working preferences.

## Tech debt

Log out-of-scope debt instead of fixing it silently. Categories: code, architecture, test, dependency, documentation, infrastructure. Score Impact, Risk and Effort 1 to 5; **priority = (Impact + Risk) × (6 − Effort)**. List the top items with a one-line reason in the delivery notes.
