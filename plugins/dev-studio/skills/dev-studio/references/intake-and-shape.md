# Intake, shaping and discovery (phases 0 to 2)

Contents: 1 Profile interview · 2 Working preferences · 3 Recon of existing code · 4 Idea · 5 Platform and long-term product · 6 Stack menu · 7 Now or later, privacy, license · 8 Feature discovery · 9 Fast track and pipelining

Skip anything the profile or a filled `PROJECT_SPEC_TEMPLATE.md` already answers. Use multiple-choice questions, up to 4 per call, recommended option first, one line of trade-off each. Explain choices in plain words: this is where the owner learns why.

## 1. Profile interview (no `DEVELOPER_PROFILE.md`)

Two batches of at most 4 multiple-choice questions:
1. OS and chip, admin rights, editor; laptop only, VPS or shared hosting; domain and monthly budget.
2. Home stack and comfort, experience with the services involved, learning goals and how much explanation they want; target role and portfolio.

Ask for the version-check output, or run the checks yourself when the session can reach the owner's machine (`references/environment.md` §1). If a portfolio repo exists, infer what you can and mark those entries *(inferred)*. Offer to save the profile (start from `assets/starter-docs/DEVELOPER_PROFILE.md`) to the owner's docs folder; write only after a yes. The interview is optional: an owner who says "skip" gets sensible defaults, each labeled as an assumption.

An old or incomplete profile: confirm only what this project depends on.

## 2. Working preferences

Ask once if the profile lacks them; offer to save. Defaults in brackets.

| Area | What to settle |
|---|---|
| Docs | Voice [neutral; first person for a personal portfolio]; decisions in one `docs/decisions.md` [or the repo's existing ADR folder] |
| Git | Asked in `first-run-setup.md`: author identity (`git config user.name`, `user.email`); push policy [ask before each push]; commit message style ["Added …", "Revised …", no prefixes or process notes]; AI mentions and co-author trailers [ask]; branch naming |
| Delivery | A branch or pull request, or a zip with `.git` included; changes handed over by size |
| Learning | Level [Light], exercise format [none], tutor timing [one pass at the end] |
| Effort and budget | Base effort [medium]; budget tight or normal |
| House style (optional) | No emojis in docs, no numbered Markdown names. Off unless the owner turns it on; `studio.py check --house-style` enforces it |

## 3. Recon of existing code

Read a small codebase yourself. For a large one, run 2 to 3 read-only explore agents on the fast tier in one message. Record in `.studio/RECON.md`, one page at most:

- stack and versions; build, test and lint commands, **verified by running them**
- conventions and naming; folder layout; patterns in use
- design tokens, theme and components (the specialists read this)
- auth and test setup
- license status of the repo and of what it bundles
- remote branch names
- what the host can run (static only, PHP, a Node server)
- workspace limits: is the package registry reachable; are pushes, tag pushes and branch deletes allowed
- surprises and debt

If the registry is blocked, plan tooling that needs no installs (`node --test`, tools already installed) and say so. If a toolchain cannot run here (iOS needs Xcode), build what can be built, give the owner the commands, and state what was not compiled or tested.

## 4. Idea (the owner has none)

Ask up to four quick questions: interests, target role, time available, what they want to practice. Then propose 3 to 5 ideas in the format in `references/learning-and-portfolio.md` §5, each with its **size and number of chats**. Favor ideas that add range to the portfolio, and useful programs as well as games.

## 5. Platform and long-term product

For each candidate platform say: where it runs and how people get it; **whether it needs a server, a database host or a domain**; store accounts, fees and hardware; ongoing cost; how well it shows in a portfolio.

Then ask what they want long-term: a portfolio piece, something real people use, something to sell, or something that grows (accounts, multiplayer, mobile later). The answer decides what must be built in now.

- **Say plainly which parts run where**, for example "the game is browser code and runs live on static hosting; Node only runs the tests". Say plainly when a choice requires hosting and a domain (WordPress needs PHP and MySQL; accounts need a server and a database).
- **No server yet:** for a project the owner's host cannot run, plan no live demo. Instead: a README and an About page with screenshots and a short GIF; a short setup (`clone`, install, start) with sample data created on first run; SQLite by default; server-ready habits so it can be deployed later. Mention free external back-end hosts only as an option, with current terms checked on the provider's site.

Platform summary (details and fees: `references/playbooks/tech-stack-playbook.md`, or the owner's own copy; re-check fees before quoting):

| Platform | Server? | Domain? | Portfolio view |
|---|---|---|---|
| Static site, browser game | No | Optional | A link; the strongest |
| Web app with accounts or data | Yes, plus a database | Recommended; needed for real users and email | A link and a demo login |
| Desktop app, CLI | Only for online features | No | A download or README with a GIF |
| Mobile app | Only for accounts or sync | A privacy-policy URL for the stores | Store link or video; iOS needs a Mac and a paid account |
| API | Yes | Recommended | Live API docs |
| Browser extension, bot | Extension: usually no. Bot: an always-on process | No | Store or invite link |

## 6. Stack menu

Present in this shape, filled from the profile:

```
YOUR HOME STACK: <most-used stack>
  Reference projects: <the owner's repos that use it>
  Pick this if: you want to focus on the new problem itself and ship fastest.

STRETCH OPTIONS
  1. <stack>  (distance: close | medium | far)
     You'd learn: <2 to 3 concrete skills>
     What carries over from your home stack: <...>
     Extra setup: <installs, accounts, server or domain needs>
     Where it's used: <industry relevance>
  2. ...

RECOMMENDATION: <one option>, because <reason tied to the owner's goals and this project>
Heads-up: <anything costly to add later: Docker, auth, multiplayer>
```

Give 2 to 4 stretch options. Distance: close is the same language with a new framework; medium is a new language in the same paradigm; far is a new paradigm or level.

**No limit on how many new things a project takes on.** The owner decides what they want to learn; never cap it, talk them down, or call a choice too ambitious. When several parts are new, do the work that makes them manageable: name which parts are new, say which ones depend on the others, suggest an order to bring them in, size the project up (`sizing.md`), and plan extra explanation and extra time for debugging. When something breaks, isolate which new piece caused it instead of guessing.

UI stack choices (component libraries, Tailwind, shadcn) are ui-build's to detail; name the default here and let that skill own the setup.

## 7. Now or later, privacy triggers, repo license

- Walk the now-or-later table (`references/environment.md` §6): Docker, cloud, auth, tests, CI, TypeScript, i18n, real-time, mobile later. For each: now or later, and what adding it later costs.
- Run the privacy trigger list (`references/privacy-and-compliance.md` §1). Each "yes" adds work to the architecture and review lanes.
- **License:** if the repo has none, ask which. Flag content that cannot be licensed by the owner: third-party images and logos, team-project code, instructor or textbook material, a CV and photos.

**Gate (phase 1):** idea, platform, stack and environment confirmed. Then add the stack entry to `docs/decisions.md`, draft `SETUP.md` for their OS and editor, and have the toolchain verified on their machine.

## 8. Feature discovery

First restate the feature in one or two sentences. Then one or two batches of 3 to 5 questions, most important first, covering only what is open:

| Topic | Ask about |
|---|---|
| What | Purpose; the problem it solves |
| Who | Roles that use it; who can see each part |
| Where | Which screen or dashboard; how people get there |
| Flow | Each step, and what they see after it: success, error, empty |
| Data | What is entered or stored; required and optional fields; limits; tables touched |
| Rules | Permissions, validation, moderation, abuse limits, edit and delete |
| UI and UX | Layout, mobile, accessibility, wording |
| Done | How the owner will know it works: acceptance criteria |

If they bring research material (interviews, survey answers, support tickets), synthesize it first: themes with how often each came up and a quote, with observations kept apart from interpretations.

Stop when these are covered or the owner has shared what they can. Everything else becomes a labeled assumption in SPEC.md. **Gate (phase 2):** enough to prototype.

## 9. Fast track and pipelining

**Fast track** ("just build it", a complete spec, or the owner is away): write the assumptions into SPEC.md, prototype only UI-heavy work, continue. Fast track never skips the environment check, review, tests, privacy checks or the learning level. A decision that cannot be undone and could go either way still stops for the owner.

**Pipelining:** once the stack is settled, scaffold from the template while the owner answers feature questions. For a Node project, give the scaffold command now (`references/architecture-and-scaffold.md` §6) so they can run it while answering.
