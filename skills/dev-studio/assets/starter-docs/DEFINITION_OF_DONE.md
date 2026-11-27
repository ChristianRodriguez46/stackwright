# Definition of Done

The quality gates for dev-studio. Gate numbers match the skill's phases. This is a starter copy: tick off what applies to you and delete or add items.
- Nothing moves past a gate, and nothing is delivered, until every applicable box is checked.
- If an item cannot be met in the workspace, the delivery notes say which item and why. Items are never silently skipped.

## Gate 1: Shape to Discover (new projects)
- [ ] Idea confirmed (or chosen from 3 to 5 generated ideas).
- [ ] Platform chosen, with what it entails explained: where it runs, server, database and domain needs, store accounts and fees, hardware, ongoing cost.
- [ ] Long-term goal recorded (portfolio, real users, sell, grow), and what must be built in now is identified.
- [ ] Environment confirmed: OS, editor, laptop versus server versus hosting, domain, budget.
- [ ] Database chosen to fit the environment, with the reason.
- [ ] Stack chosen from the menu and recorded in `docs/decisions.md`.
- [ ] The parts that are new to you are named, with an order to bring them in and the size and explanation planned around them.
- [ ] Now-or-later decisions made for Docker, cloud, auth, CI, i18n, real-time and mobile, each with its later cost explained.
- [ ] Privacy triggers identified (`PRIVACY_AND_COMPLIANCE.md`).
- [ ] `SETUP.md` drafted for your OS and editor from official install sources; toolchain verify commands pass.
- [ ] First-run choices recorded: git identity, commit style, push policy, AI attribution.

## Gate 2: Discover to Prototype
- [ ] Request restated and agreed.
- [ ] What, who, where, flow, data, rules, UI and "done" are covered or recorded as assumptions.
- [ ] You confirm there is enough to prototype (or fast track is on).

## Gate 3: Agree to Build
- [ ] Prototype shown: summary, mockup or flow chart, data changes.
- [ ] Mockups use fake data, are labeled "Mockup", and show empty, filled, loading, success and error states, each role, mobile and desktop.
- [ ] Key decisions in `docs/decisions.md`.
- [ ] Data map and cookie and storage inventory drafted (if personal data or cookies are involved).
- [ ] Learning mode: the primer shared.
- [ ] 3 to 5 possible improvements listed with trade-offs.
- [ ] You said yes to "Is this the idea?"
- [ ] `SPEC.md` frozen, every acceptance criterion mapped to its test types.

## Gate 4: Scaffold to Parallel build
- [ ] Toolchain works: install, build, lint, type check and test all run; the placeholder test passes.
- [ ] Container-ready habits: env-var config with `.env.example`, `PORT`, stdout logs, `/health`, a migration command, pinned runtimes.
- [ ] Contracts written as code and compiling.
- [ ] `PLAN.md` gives every slice an owner, owned paths, a port and a test DB, with no file owned twice.

## Gate 5: Build to Verify
- [ ] Every slice's tests and lint pass.
- [ ] Integration done: full build, type check, lint and the entire test suite pass.
- [ ] The app starts locally and the main flow works in a smoke test.

## Gate 6: Verify to Deliver (the real Definition of Done)

**Correctness**
- [ ] Every acceptance criterion confirmed pass or fail (QA runner for logic and API; browser-qa for UI).
- [ ] Tests cover the happy path, every error status, every role (including a denied one) and the edge cases.
- [ ] All tests pass; no skipped tests without a logged reason.

**Security** (`ENGINEERING_STANDARDS.md`)
- [ ] Server-side auth and role checks on every action, plus object-level access.
- [ ] Server-side input validation; parameterized queries; output escaped for its context.
- [ ] CSRF protection; rate limits on public and auth endpoints.
- [ ] No secrets in code; `.env.example` present.
- [ ] Errors do not leak internals; logs hold no secrets or personal data.
- [ ] Dependency audit run.
- [ ] Account security in place if accounts exist.

**Privacy and compliance** (tick those that apply)
- [ ] Cookie and storage inventory complete; nothing non-essential before consent; "Reject all" as easy as "Accept all"; a "Cookie settings" link.
- [ ] GPC honored.
- [ ] Privacy policy (and terms if needed) drafted, labeled "draft, not legal advice", linked in the footer and at collection points.
- [ ] Only necessary data collected; retention set; export and delete for accounts.
- [ ] Fonts self-hosted; embeds click-to-load; CDN scripts pinned with SRI.
- [ ] Email, payment, children and store rules met where they apply.

**Quality**
- [ ] No open Critical or Major findings.
- [ ] Naming follows the standards; docstrings on every function and endpoint.
- [ ] Lint and type check clean; no dead code; TODOs listed.
- [ ] No N+1 or unbounded queries; indexes for new queries.
- [ ] Nothing outside the agreed scope.

**UI** (if applicable; the specialist skills report these)
- [ ] browser-qa `check` passes: screenshots at 375 and 1280 px, layout holds at 320 px, no console errors, no unexplained third-party requests, keyboard pass with visible focus.
- [ ] WCAG 2.2 AA per ux-review: contrast 4.5:1 text and 3:1 large text and UI; keyboard access and visible focus; labels and alt text; targets at least 24×24; reflow at 320 px and 200% zoom; reduced motion respected.
- [ ] The automated accessibility scan has no unexplained serious or critical issues; passes that need your machine (screen readers, real devices) are listed for you to run.
- [ ] visual-design `critique` gate is PASS.
- [ ] Motion QA passes for design-led work.

**Process**
- [ ] Problems found in review and testing are logged with cause, fix and re-test result.
- [ ] No issue went more than 3 fix loops without being escalated.
- [ ] `scripts/studio.py check` has no FAIL (with the flags your preferences turn on).

## Gate 7: Delivery package
- [ ] **Existing project:** a branch or PR, or a zip of only new and changed files, the files themselves, or snippets, by size of change. **New project:** a branch or PR, or a full zip with `.git` and without dependencies, build output, secrets or `.studio/`.
- [ ] Commits use your git identity and commit style; pushing and merging followed your push policy, and you have the commands or the PR link.
- [ ] `CHANGELOG.md`, `docs/<feature>.md`, `docs/decisions.md`, tests and a results summary.
- [ ] `SETUP.md` for your OS and editor.
- [ ] Deploy guide and checklist, if deploying.
- [ ] Learning mode: `docs/learning/` complete and the explain-back done.
- [ ] Portfolio pack, if requested: README, About page, `docs/case-study.md`, screenshots, resume bullets, `CREDITS.md`.
- [ ] Reply: what was built, files, what was not tested and why, manual steps, 3 to 5 possible improvements, one next step.
- [ ] The architecture template was offered an update with what this project taught.
- [ ] Offered to update `DEVELOPER_PROFILE.md`, written only after a yes.

## Deploy checklist (template)

```markdown
## Deploy checklist: <service or release>   Date: YYYY-MM-DD
### Pre-deploy
- [ ] All tests passing (locally and in CI)
- [ ] No open Critical or Major findings
- [ ] Database backup taken; migrations tested; rollback ready
- [ ] Environment variables and secrets set on the host (never committed)
- [ ] DNS records set; HTTPS certificate active
- [ ] Email DNS (SPF, DKIM, DMARC) if sending email
- [ ] Privacy policy and cookie consent live if required
- [ ] Rollback plan written
### Deploy
- [ ] Deploy to staging and verify the main flows
- [ ] Run migrations
- [ ] Deploy to production (off-peak if possible)
- [ ] Smoke-test key flows
- [ ] Watch errors and latency for 15 minutes
### Post-deploy
- [ ] Metrics normal; CHANGELOG updated; spending alerts set (cloud)
### Rollback triggers (decide before deploying)
- Error rate above <X>% for 5 minutes · p95 latency above <X> ms · <critical flow> fails
### Rollback steps
1. ...
```
