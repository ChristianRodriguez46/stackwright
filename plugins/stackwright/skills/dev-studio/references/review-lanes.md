# Review lanes, fix loop and debugging

Load for phase 6, `/dev-studio review`, `/dev-studio audit` and `/dev-studio fix`.

Contents: 1 Who reviews what · 2 The code review lanes · 3 Reviewer rules · 4 The code review report · 5 Refactor review (the `review` mode) · 6 The fix loop · 7 Debugging · 8 Tech debt · 9 Polish and the Definition of Done

## 1. Who reviews what

| Lane | Owner | Notes |
|---|---|---|
| Browser evidence: console, network, responsive, keyboard, storage, ACs, motion QA, the automated accessibility scan | **browser-qa** (`check`, `ac`, `responsive`, `motion`) | Runs first when there is UI; its screenshots feed the two lanes below |
| The look: hierarchy, tells, tokens, copy | **visual-design** `critique` | Fresh sub-agent |
| Usability, WCAG 2.2 AA, information architecture | **ux-review** `audit` or `a11y` | Fresh sub-agent |
| Motion review | **motion-design** `review` | Design-led work |
| Security and correctness, privacy and compliance, quality and performance, the test suite | **this skill** (§2) | Fresh sub-agents |

Every reviewer is fresh: it gets the SPEC or a rules summary, the standards digest, the template's known failure modes and the changed files. Never the builders' reports. It starts by running the verify command.

**M size:** one combined code reviewer (mid tier) covering all of §2 in one pass, beside browser-qa, and visual-design `critique` and ux-review when there is UI.
**L size, or auth, payments or personal data:** the §2 lanes as separate cards in one message, security on the strong tier, and two independent reviewers at the ship gate.

**Two independent reviewers (ship gate for L and for design-led work about to ship):** same rubric, same inputs, no shared context, launched together once the owner agrees (otherwise two separate passes here, each starting from the inputs only). Both must pass. Disagreements are checked by the manager against the code, not averaged. After fixes, both re-review only the changed parts. Three rounds at most, then the owner decides.

## 2. The code review lanes

**Security and correctness**
- Server-side authorization on every action, and object-level access.
- Input validation; injection (SQL, shell, path); XSS and escaping; CSRF; SSRF; CORS.
- Secrets; data exposed in errors, logs and responses; rate limits.
- Framework-specific traps: server actions and route handlers are public endpoints and need their own auth and validation.
- Every AC and its edge cases: empty input, maximum length, duplicates, missing records, the wrong role.
- Race conditions, status codes, transactions, error propagation.
- The template's known failure modes.

**Privacy and compliance** (`references/privacy-and-compliance.md` §5)
- Nothing non-essential loads before consent; reject as easy as accept; GPC honored.
- Policy and notices linked; minimization and retention; export and delete for accounts.
- Self-hosted fonts, click-to-load embeds, pinned CDN scripts.
- Email, payment, children and store rules where they apply.

**Quality and performance**
- Naming, duplication, dead code, long or deeply nested functions, fit with project patterns, test quality.
- N+1 queries, missing limits, unbounded loops, O(n²) in hot paths, leaks.
- React and Next.js: `references/react-review-rules.md`.
- Dependency audit; licenses recorded.

**QA runner**
- The full suite, then every AC against a local server and a throwaway database, pass or fail per AC. Never against a live site or real data.
- UI ACs are checked by browser-qa `ac`; the runner covers API, logic and data ACs.

## 3. Reviewer rules

- Findings only, no edits.
- One line per finding: `[Severity · confidence · type] file:line — what fails, in a concrete scenario → suggested fix`.
- Report only what you can point to and are at least 80% sure of. Before writing a finding, re-open the exact line and confirm it says what you think. Lower confidence is labeled `evidence-gap`, with what would settle it.
- A finding without a scenario (this input or state leads to this wrong result) is a question; list it under OPEN.
- Merge duplicates: one finding with several locations.
- Review the changed code. Unchanged code is in scope only when the change makes it wrong.
- Say what passed and what was not checked.

| Severity | Meaning | Blocks delivery |
|---|---|---|
| Critical | Security hole, data loss or corruption, crash, a failing AC | Yes |
| Major | Wrong behavior in a realistic case, a missing permission check on a secondary path, a serious performance problem | Yes |
| Minor | A low-impact edge case; naming or structure that hurts readability | No; log it |
| Nit | Style preference | No |

## 4. The code review report

```markdown
## Code review: <scope>
### Summary
<1 to 2 sentences on quality and the biggest risk>
### Findings
| # | Severity | Confidence · type | Location | Failure scenario | Suggested fix |
### What looks good
### Not checked, and why
### Verdict
Approve | Request changes | Needs discussion
```

`audit` combines the lanes into one page: a verdict per lane (code, look, UX, browser), the merged top findings, which tier of each check ran, and one overall verdict (ship, fix then ship, rework).

## 5. Refactor review (the `review` mode)

For reviewing or refactoring existing files, features or folders. No code changes until the owner selects findings.

1. **Scope:** only what the owner names. Read it fully; read callers, schema and config only as needed.
2. **Audit** for security, correctness, efficiency and maintainability (§2). Three files or fewer: inline. More: reviewer cards.
3. **Report.** Start with a summary table sorted by priority:

   | # | Location (file:line) | Issue | Type | Severity | Priority |

   | Priority | Meaning | Usual severity |
   |---|---|---|
   | 1 | Fix now: a security hole, data loss or exposure, something broken | Critical |
   | 2 | Fix soon: a likely bug or a real problem users will hit; an actively misleading name | Major |
   | 3 | Worth doing: a clear gain in reliability or efficiency | Minor |
   | 4 | Nice to have: readability or maintainability; most renames | Minor |
   | 5 | Optional: style | Nit |

   Then for each finding: **What** (the problem, with the code quoted) · **Why** (the concrete impact) · **Fix** · **Pros and cons** of the fix · **Workflow impact** (does it change behavior, the API, the database or deploy steps; write "none" if not) · **Alternatives**, and why the proposed fix is preferred. Every finding carries all six parts, however small; write "none" where a part is empty. Cite the line numbers as they are in the file: re-open it before writing the table.
4. **Match the project's current size.** Do not recommend optimizations that pay off only at scale (indexes, caching layers, queues, sharding) unless there is a measured or obvious problem now. Put them, and only them, under **"Later, when data grows"** with the trigger ("add an index on X when the table reaches tens of thousands of rows or that page becomes slow").
5. **Ask which findings to work on.** If a chosen fix looks wrong, say so with a better option; the owner decides. If the owner says a finding is wrong, check it against the code: withdraw it if they are right, explain if it stands.
6. **Fix** the selected findings through the fix loop (§6), with an iteration log.
7. **Deliver by size** (`references/delivery-and-git.md` §3) with what was tested, the results, and what could not be tested.
8. **Changelog** only after the owner says they have applied the changes: date, what was refactored and why, files changed, behavior or workflow changes, follow-ups.

## 6. The fix loop

1. Merge duplicate findings; check every Critical and Major yourself.
2. Fix small ones here; send larger ones back to the slice owner with a new card listing the findings.
3. Each fix follows the debug steps in §7 and adds a regression test.
4. Log every problem in `ITERATION_LOG.md`: the problem, why it happened, the fix, the re-test result.
5. Re-run the verify command; re-run only the review lane a fix touched.
6. Record accepted Minors as known issues.
7. Apply the stall rules (`references/orchestration.md` §10). Never deliver code that has not met the standard; if blocked, stop and tell the owner what and why.

The code meets the standard only when all tests pass, no Critical or Major is open, and every AC is met.

## 7. Debugging

1. **Read the error:** which line, which file, what the message actually says.
2. **Reproduce** with the smallest steps. UI bugs: browser-qa reproduces and captures console and network.
3. **Isolate:** narrow to the smallest failing input or commit.
4. **Hypothesize and test:** one hypothesis at a time, each confirmed or ruled out by a log line or a test. Record the ones ruled out.
5. **Fix the root cause,** not the symptom.
6. **Add a regression test** that fails before the fix and passes after.
7. **Verify** as in phase 6.

A stubborn bug: one investigator sub-agent per hypothesis, in parallel, each gathering evidence only and editing nothing. Output a debug report: symptom, reproduction, root cause, fix, test, and what was ruled out. In learning mode, narrate how each step narrowed it down; interesting bugs go in the learning log.

## 8. Tech debt

Debt found out of scope is logged, not fixed silently. Categories: code, architecture, test, dependency, documentation, infrastructure. Score Impact, Risk and Effort from 1 to 5.

**Priority = (Impact + Risk) × (6 − Effort)**

List the top items in the delivery notes with a one-line reason each.

## 9. Polish and the Definition of Done

Once functionality passes: polish. One element is memorable and the rest stay quiet (visual-design `polish`), then re-check the look and accessibility.

Evaluate against the owner's own `DEFINITION_OF_DONE.md` when present, otherwise `references/delivery-and-git.md` §6. An item that cannot be met here is named in the delivery notes with the reason. Items are never skipped silently.
