# Learning and portfolio guide

How dev-studio teaches while it builds, so you can explain everything you ship; how a project becomes a strong portfolio piece; and how project ideas are generated. This is a starter copy: set the level, exercise format and portfolio deliverables you want.

**The test:** at the end of a project you can open any file and say what it does and why it is built that way, trace a request from click to database and back, and explain the main decisions in an interview.

# Learning mode

## Settings

Your profile (`DEVELOPER_PROFILE.md`, Learning goals and Working preferences) sets the depth. The skill default is Light.

| Level | What you get |
|---|---|
| Full | A concept primer before building; notes for every slice; line-by-line notes on key code; comparisons with your home stack; checkpoints; exercises; an explain-back at the end |
| Medium | A primer; notes for new concepts and key files; checkpoints at the major gates |
| Light | A line of why at each real decision; a short summary at delivery |

"Go faster" or "explain more" changes the level for the current project. These levels are separate from the Light, Medium and Full weights of motion effects.

## Before building: the concept primer

Written to `docs/learning/primer.md` at Medium and Full:
1. **What you will learn:** 3 to 5 concrete objectives.
2. **The mental model:** one diagram of how the pieces fit, each arrow explained in a sentence.
3. **New vocabulary:** each term in one plain sentence with a tiny example.
4. **From your home stack:** what maps to what, for example:

   | Concept | Home stack (plain JavaScript) | This project (Vue) |
   |---|---|---|
   | State that updates the page | a variable plus a manual DOM update | `const count = ref(0)` |
   | Derived value | a function called on each update | `computed(() => count.value * 2)` |
   | Reusable piece of UI | a function that builds elements | a component with `defineProps` |

5. **The toolchain:** what each tool does and the commands you will use.
6. **Official resources** first.

## Notes on the code

Written in one pass at the end of the build (per slice if you ask). Each file in `docs/learning/` is named by subject (`game-loop-notes.md`):

```markdown
# <Area of the code>
## What this adds (2 to 3 sentences, user's point of view)
## Files, in the order to read them
| File | Its job in one line |
## The key code, explained
<10 to 30 important lines with notes on what each does and WHY>
## Why this approach
- Chosen: ... because ...
- Alternative not used: ... (better if ...)
## In your home stack this would look like...
## See it run
<command> → <what you should see>. Try: <a small experiment>
## Common mistakes
- <mistake> → <symptom> → <fix>
## Check yourself
<questions; answers in the solutions file>
```

**The project code stays professional:** normal docstrings and only the comments a real codebase would have. Teaching lives in `docs/learning/` or the chat.

## Exercises

Format and frequency come from your profile (default: none).
- **Snippet explain-back:** a short snippet from the real code; you describe it in your own words, then compare with the written explanation (solutions in a separate file).
- **"Your turn":** a small real addition of 15 to 45 minutes (a validation rule, an endpoint, a test, a UI state). The goal, the acceptance check and the files involved; hints in three levels (a nudge, an approach, near-code); a mentor-style review of what you wrote.
- Exercises never leave the project broken; a working reference solution stays in the solutions file.

## Checkpoints

Short checks after the prototype is agreed, after the build and at delivery: 3 to 5 questions (multiple choice, "predict what happens if", "explain in your own words"). Wrong answers get an explanation. A quiz or flashcard tool is used when available.

## Debugging is a lesson too

Read the error; reproduce it with the smallest steps; form a hypothesis and test it; fix the root cause; add a test so it cannot come back. Interesting bugs go in the learning log: they make good interview stories.

## At the end: explain it back

Before delivery you explain the request lifecycle (or game loop), where data lives, how auth works, and one decision with its trade-off. The skill fills gaps and corrects misunderstandings.

## Learning log

`docs/learning/learning-log.md`: what you learned, what confused you and what cleared it up, links to read next, questions to revisit. The skill offers to copy highlights into your profile's project history.

## Rules in learning mode

- You decide how much is new; the skill never caps it. It names what is new, suggests an order, sizes the project up and plans extra explanation and debugging time.
- Never hand over code you cannot run: every slice comes with the commands for your OS.
- Explain the why; every non-obvious choice names the alternative.
- Official docs first.
- No magic: when a generator creates files, say which matter and which to ignore for now.
- Profile exceptions win (for example scripts you mark "no explanation unless asked").

# Portfolio

## What makes a project portfolio-strong

- A specific, believable problem for a specific user: not "a to-do app", but "a shift-swap board for a small cafe".
- Reviewers see it working fast: a live demo with fake seed data where the host can run it, otherwise screenshots, a short GIF and a three-command setup.
- Original beyond the tutorial: at least one feature or design choice that is yours.
- Quality shows: tests, accessibility, responsive layout, error and empty states, a clean history.
- Decisions are visible: a README and case study that explain why.

## Portfolio deliverables (at delivery, when requested)

| Deliverable | Contents |
|---|---|
| `README.md` | What it does · screenshots or GIF (and a demo link and login if any) · features · requirements with versions and one line on why each technology · how to build · how to use · architecture with a diagram · tests · possible improvements · license |
| About page | The README's content for your portfolio site, with screenshots, linking to the docs |
| `docs/case-study.md` | Problem, constraints, approach, key decisions and trade-offs, the hardest challenge, results, what you would do differently |
| Screenshots | Desktop (1280 px) and mobile (375 px) of the key screens |
| Demo video or GIF | 30 to 90 seconds of the main flow |
| Resume bullets | 2 to 3 bullets: action verb + what + tech + result |
| `CREDITS.md` | Every third-party asset, library, dataset and font with its license |
| License | Your choice for a public repo |

## Content

- **Copy:** write your own; visual-design's copy rules guide the draft.
- **Data:** open data and public APIs (check licenses and terms, attribute, respect rate limits). Never real people's personal data; seed with clearly fake data.
- **Images:** your own, free-license libraries (read each license), or generated images where the tool's terms allow, labeled as such.
- **Icons and fonts:** one open-source icon set per project; OFL fonts, self-hosted.
- **Scraping:** check terms and `robots.txt`; prefer official APIs.
- **Game assets:** your own, or clearly licensed (CC0 packs), listed in `CREDITS.md`.

## Showing range

The skill checks your portfolio list and suggests projects that add something new: a polished front end; a back end or API with auth and a database; a deployed full-stack app; a project in a stretch language; game, mobile or data projects if they fit the roles you want.

# Project ideas

## How ideas are generated

Up to four quick questions: what you are into; the role you are aiming for; how much time you have; what you want to practice. Then 3 to 5 ideas:

```
<Name>: <one-line pitch>
For: <specific user>   Platform: <web / desktop / mobile / ...>
Size: <XS to XL>, <n> chats (one size up if the stack is new to you)
MVP: <3 to 5 core features>          Stretch: <2 to 3 later features>
Stacks: home stack <x> · stretch option <y> (teaches <z>)
Shows employers: <skills it proves>
Needs: server? domain? accounts? content you would create?
```

## Idea bank

| Category | Starter | Intermediate | Advanced |
|---|---|---|---|
| Web apps | Recipe scaler | Job-application tracker with stages, reminders and stats | Shift-swap board for a small business, with roles and approvals |
| Games | Browser arcade game with a local high score | Puzzle game with a level editor and shareable levels | Real-time multiplayer trivia or drawing game with rooms |
| Content sites | A hand-coded, accessible portfolio | A WordPress theme for a fictional local business | Headless CMS + static front end with preview and scheduled publishing |
| APIs and data | Public-data dashboard (transit, weather, parks) | URL shortener with privacy-friendly stats | Price-history tracker using official APIs, with alerts and charts |
| Mobile | Offline habit tracker | Workout logger with charts and sync | Expense splitter with groups, invites and settle-up |
| Desktop | Pomodoro timer with session stats | Markdown notes app (Tauri) with search and tags | File organizer with rules, previews and undo |
| CLI and tools | Batch image resizer | Git stats reporter | Dotfiles manager with profiles and diff/apply |
| Browser extensions | Reading-time estimator | Tab-group saver with search | Contrast checker + focus-order visualizer |
| Bots | Dice roller or poll bot | Study-group bot with reminders | Moderation helper with dashboards and audit logs |
| Data and ML | Exploratory notebook on an open dataset | Interactive visualization site from that analysis | Small recommendation engine with an explanation UI |

**Make it yours:** swap in a niche you know (a sport, a hobby, a local community, your job). Domain knowledge makes a project memorable.
