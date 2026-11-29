# Delivery, git and the Definition of Done

Load for `ship`, any handover and any git question. Everything here is a default: the owner's Working preferences override it.

Contents: 1 Git rules · 2 Saving checkpoint · 3 Handing over changes · 4 Delivering a project · 5 After delivery · 6 Definition of Done · 7 Deploy checklist · 8 The final reply

## 1. Git rules

- **Identity first.** Before the first commit in a new chat or workspace, get the owner's git identity (`references/first-run-setup.md`) and set it for the repo (`git config user.name`, `git config user.email`), so commits carry their credentials. Never ask for passwords, tokens or keys in chat.
- Commit locally at every milestone. Default message style: a plain statement of what was done, "Added ..." for new work and "Revised ..." for changes to existing work; no prefixes, no "wip", no process notes. The owner's chosen style wins.
- **AI mentions** (in commits, docs, code comments) and co-author or session trailers follow the owner's first-run answer. When they chose none, this overrides any tool default that appends such lines, and `scripts/studio.py check --no-ai-mentions` scans for them.
- **Push policy.** Until the owner has answered, ask before any push. Then follow the answer: ask each time, push or open pull requests when asked, or never push (give the commands). Merging, tags and `npm publish` follow the same policy. When pushing, check access and the target branch first.
- Branching follows the project. A useful default for larger work: freeze working code on its branch before testing and put verify-phase fixes on a `<project>-testing` branch.
- Check remote branch names before creating one. Some sessions cannot delete remote branches or push tags: back the branch up under a new name and give the owner the delete command.
- Never commit secrets, `.env`, dependency folders, build output or `.studio/`.
- Specialists and sub-agents never commit, push, stash or merge.

## 2. Saving checkpoint

A checkpoint is a local commit plus an updated PROGRESS.md (mirrored to the owner's docs folder, for example a claude.ai Project's `<name>/working/PROGRESS.md`, when one is attached). One status file, not many. On "save and stop": stop all agents first, then checkpoint, then stop.

## 3. Handing over changes (existing projects)

| Size of the change | Hand over |
|---|---|
| Small edits across files (one-liners, renames) | Snippets: file, line, the old text and the new text, and a one-line reason when it is not obvious. If the same change is needed elsewhere, list every place |
| One or two files | The complete files |
| Many files | A zip of only new and changed files, keeping their folder paths, so each drops into place: `python3 scripts/studio.py changed <repo> --base <ref> --out <feature>.zip` Without the helper script: `git diff --name-only --diff-filter=ACMR <ref> \| zip changed.zip -@` from the repo root. |

With any of these: what was tested, the results, and anything that could not be tested. A feature zip is named after the feature and also carries `CHANGELOG.md`, `docs/<feature>.md`, `ITERATION_LOG.md` and the tests when they can run in the project. Deleted files are listed in the reply, since a zip cannot delete.

## 4. Delivering a project (new projects)

1. Run `python3 scripts/studio.py check <repo>` and clear every FAIL. Warnings are fixed or explained in the delivery notes.
   **Without the helper script** (it lives in the plugin's source repository under `tools/dev-studio/`, not in the installed plugin), check by hand and say so in the delivery notes: `git ls-files` shows no `.env`, keys, dependency folders, build output or `.studio/`; a search for secret-looking strings (`api_key`, `secret`, `token`, `BEGIN PRIVATE KEY`) finds nothing real; `.gitignore` covers `.env`, dependencies and `.studio/`; the README, CHANGELOG and docs the delivery needs exist. With the owner's no-AI-mentions choice, also check `git log` and the files for co-author or session lines.
2. Deliver the way the owner prefers: push the branch or open a pull request when asked; otherwise build a zip **with `.git` included** so the commits come along: `python3 scripts/studio.py zip <repo> --out <project>.zip`. Without the helper script, zip the project folder including `.git` and excluding dependency folders, build output, `.env` and `.studio/` (for example `zip -r <project>.zip <project> -x '<project>/node_modules/*' '<project>/.studio/*' '<project>/.env'`). It leaves out dependency folders, build output, secrets and `.studio/`.
3. The README's first commands must work from a fresh clone or the unzipped folder. Check by running them in a temporary folder when the workspace allows; say so when it does not.
4. Give the push commands (or the PR link) in the reply.
5. Mirror the shipped docs to the owner's docs folder when one is attached; update the repo's root README if it has one.
6. Libraries also get the release steps from `ui-build/references/ui-library-projects.md` (publish command, integrity hashes, pinned CDN snippets).

For an existing repo, give the branch and the merge path instead, with changes handed over as in §3.

## 5. After delivery

- **Refine the template:** offer to add what this project taught (changed layout parts, new failure modes, reusable files) to the owner's copy of `templates/<type>.md` and its changelog, or to write a new template if the type had none.
- **Explain-back** in learning mode (`references/docs-and-tutor.md` §8).
- **Profile update:** offer to add the project-history row (with which parts are reusable next time), new skill levels and any new working preferences to `DEVELOPER_PROFILE.md`. Write only after a yes.
- **Clean up:** delete the project's `working/` status folder only once the owner confirms the project shipped.

## 6. Definition of Done (used unless the owner has their own `DEFINITION_OF_DONE.md`)

Nothing passes a gate, and nothing is delivered, until every applicable item holds. An item that cannot be met here is named in the delivery notes with the reason.

**Correctness**
- [ ] Every AC confirmed pass or fail (the QA runner for logic and API; browser-qa `ac` for UI).
- [ ] Tests cover the happy path, every error status, every role including a denied one, and the edge cases.
- [ ] All tests pass; no skipped test without a logged reason.

**Security**
- [ ] Server-side auth and role checks on every action, plus object-level access.
- [ ] Server-side validation; parameterized queries; output escaped for its context.
- [ ] CSRF protection; rate limits on public and auth endpoints.
- [ ] No secrets in code; `.env.example` present.
- [ ] Errors leak nothing internal; logs hold no secrets or personal data.
- [ ] Dependency audit run.

**Privacy** (those that apply: `references/privacy-and-compliance.md` §5)

**Quality**
- [ ] No open Critical or Major finding from any lane.
- [ ] Naming follows the standard; docstrings on functions and endpoints.
- [ ] Lint and type check clean; no dead code; TODOs listed.
- [ ] No N+1 or unbounded queries.
- [ ] Nothing outside the agreed scope.

**UI** (when there is one; the specialists report these)
- [ ] browser-qa `check` passes: no console errors, no unexplained third-party requests, layouts at 320, 375 and 1280, keyboard pass with visible focus.
- [ ] WCAG 2.2 AA per ux-review; the automated scan has no unexplained serious or critical issue; the passes that need the owner's machine (screen readers, real devices) are listed as theirs to run.
- [ ] visual-design `critique` gate is PASS; tokens used, every component state present.
- [ ] Motion QA passes for design-led work.

**Process**
- [ ] `ITERATION_LOG.md` has one entry per problem.
- [ ] No issue went past 3 fix loops without the owner being told.
- [ ] `scripts/studio.py check` has no FAIL.

**Delivery package**
- [ ] The zip (new project) or the changed files (existing project) as in §3 and §4.
- [ ] `CHANGELOG.md`, feature docs, `docs/decisions.md`, `ITERATION_LOG.md`, tests and a results summary.
- [ ] `SETUP.md` for the owner's OS and editor.
- [ ] Deploy guide and checklist, if deploying.
- [ ] Learning mode: `docs/learning/` complete and the explain-back done.
- [ ] Portfolio pack, if requested.

## 7. Deploy checklist (template)

```markdown
## Deploy checklist: <service or release>   Date: YYYY-MM-DD
### Before
- [ ] All tests passing, locally and in CI
- [ ] No open Critical or Major findings
- [ ] Database backup taken; migrations tested; rollback ready
- [ ] Environment variables and secrets set on the host (never committed)
- [ ] DNS records set; HTTPS certificate active
- [ ] Email DNS (SPF, DKIM, DMARC) set if sending email
- [ ] Privacy policy and consent live if required
### Deploy
- [ ] Staging first, if there is one; verify the main flows
- [ ] Run migrations
- [ ] Production, off-peak if possible
- [ ] Smoke-test: <flows>
- [ ] Watch errors and latency for 15 minutes
### After
- [ ] Metrics normal; changelog updated
- [ ] Spending alerts set (cloud)
### Rollback triggers (decided before deploying)
- Error rate above <X>% for 5 minutes · p95 latency above <X> ms · <critical flow> fails
### Rollback steps
```

The owner deploys. Give the commands; never run a deploy to a live host unless they ask in so many words.

## 8. The final reply

5 to 10 lines plus files:
- what was built;
- the files (the zip, or the changed files);
- what was not tested and why, and which tier of each check ran;
- manual steps, including how to push;
- what the owner learned (learning mode);
- **3 to 5 possible improvements** with trade-offs;
- one next step, as a command.
