# Learning mode, ideas and the portfolio pack

Load for learning-mode questions, `/dev-studio ideas` and the portfolio deliverables in phase 7. An owner's own `LEARNING_AND_PORTFOLIO.md` and their profile win where they differ.

Contents: 1 The test · 2 Levels · 3 Rules · 4 Exercises and checkpoints · 5 Idea format · 6 Idea bank · 7 Portfolio pack · 8 Content

## 1. The test

At the end of every project the owner can open any file and say what it does and why it is built that way, trace a request from click to database and back (or a frame through the game loop), and explain the main decisions in an interview. If that would fail, the project is not done.

## 2. Levels

Learning mode is on by default. The profile sets the level; "go faster" or "explain more" changes it for the current project.

| Level | What the owner gets |
|---|---|
| **Full** | A primer before the build; notes for every slice; line-by-line notes on key code; home-stack comparisons; checkpoints; exercises; an explain-back |
| **Medium** | A primer; notes for new concepts and key files; checkpoints at the major gates |
| **Light** | A short primer; a summary of each slice; a final architecture tour |

These levels have nothing to do with motion-design's Light, Medium and Full **weights**. Say "Light weight" or "Light level" whenever both could be meant.

Tutor timing comes from the profile (default: one pass at the end of the build, not per slice).

## 3. Rules

- **No cap on new things per project.** The owner sets how much is new. Name what's new, suggest an order, size up, and plan extra explanation.
- **Never hand over code the owner cannot run.** Every slice comes with the commands for their OS.
- **Explain the why,** and name the alternative.
- **Compare with the home stack** whenever it helps.
- **Official docs first** for every new tool.
- **No magic:** when a generator creates files, say which matter and which can be ignored for now.
- **The code stays professional.** Teaching lives in `docs/learning/` and the chat.
- **Debugging is a lesson too:** show the process, not only the fix (`references/review-lanes.md` §7).
- **Keep the learning log current.**
- **Profile exceptions win.**

When a specialist skill runs in learning mode, say so in its card; it adds a short "why this, and the alternative" note per decision, and the tutor pass folds those notes into `docs/learning/`.

## 4. Exercises and checkpoints

Format and frequency come from the profile. Two common formats:

- **Snippet explain-back:** show a short snippet from the real code; the owner describes what it does in their own words, then compares with the written explanation. Solutions go in a separate file.
- **"Your turn":** a small real addition of 15 to 45 minutes on top of working code (a validation rule, an endpoint, a test, a UI state). Give the goal, the acceptance check and the files involved; hints in three levels (a nudge, an approach, near-code), the next level only when asked; review it like a mentor (what is good, what to improve, why, one thing to read). The project is never left broken, and a reference solution is kept aside.

Checkpoints: after the prototype is agreed, after the build, at delivery. 3 to 5 questions each: multiple choice, "predict what happens if", or "explain in your own words". A wrong answer gets an explanation, not just the right letter.

## 5. Idea format (`/dev-studio ideas`)

Ask up to four quick questions (interests, target role, time, what to practice), read the profile's portfolio list, then propose 3 to 5 ideas:

```
<Name>: <one-line pitch>
For: <specific user>   Platform: <web / desktop / mobile / ...>
Size: <XS to XL>, <n> chats        (one size up if the stack is new to you)
MVP: <3 to 5 core features>        Stretch: <2 to 3 later features>
Stacks: home stack <x> · stretch option <y> (teaches <z>)
Shows employers: <skills it proves>
Needs: server? domain? accounts? content you would create?
```

Favor ideas that add **range** to the portfolio: one polished front end, one back end or API with auth and a database, one deployed full-stack app, one project in a stretch language, plus a game, mobile or data project where it fits the roles the owner wants. Offer useful programs as well as games. A specific, believable problem for a specific user beats a generic app ("a shift-swap board for a small cafe", not "a to-do app"). Suggest a niche the owner knows: domain knowledge makes a project memorable.

End with the next command for the idea they pick: `/dev-studio new <idea>`.

## 6. Idea bank (starting points to tailor)

| Category | Starter | Intermediate | Advanced |
|---|---|---|---|
| Web apps | Recipe scaler with unit conversion | Job-application tracker with stages and stats | Multi-user shift-swap board with roles and approvals |
| Games | Browser arcade game with a local high score | Puzzle game with a level editor and shareable levels | Real-time multiplayer game with rooms |
| Content sites | A hand-coded, accessible portfolio | A CMS site and custom theme for a fictional local business | Headless CMS with preview and scheduled publishing |
| APIs and data | Public-data dashboard | URL shortener with privacy-friendly stats | Price-history tracker on official APIs, with alerts |
| Mobile | Offline habit tracker | Workout logger with charts and sync | Expense splitter with groups and invites |
| Desktop | Pomodoro timer with stats | Markdown notes app with search and tags | File organizer with rules, previews and undo |
| CLI and tools | Batch image resizer | Git stats reporter | Dotfiles manager with profiles and diff |
| Extensions | Reading-time estimator | Tab-group saver with search | Accessibility helper: contrast and focus order |
| Bots | Dice roller or poll bot | Study-group bot with reminders | Moderation helper with audit logs |
| Data and ML | Exploratory analysis of an open dataset | An interactive visualization site from that analysis | A small recommendation engine with an explanation UI |

## 7. Portfolio pack (new projects, or when asked)

| Deliverable | Contents |
|---|---|
| `README.md` | The order in `references/docs-and-tutor.md` §2, with one line on why each technology was chosen |
| `docs/case-study.md` | Problem, constraints, approach, key decisions and trade-offs (linking `docs/decisions.md`), the hardest challenge and how it was solved, results, what I would do differently |
| Screenshots | Laptop (1280) and phone (375) of the key screens; browser-qa `shots` makes them |
| Demo GIF or video | 30 to 90 seconds of the main flow |
| Resume bullets | 2 to 3: action verb, what, tech, result |
| `CREDITS.md` | Every third-party asset, dataset and font with its license |
| Portfolio site | A tile on the Projects page and an About page (`references/docs-and-tutor.md` §3) |
| License | The owner's choice for a public repo |

What makes it strong: a live demo with fake seed data and a resetting demo login where the host allows one; at least one feature or design choice that is the owner's own; visible quality (tests, accessibility, responsive layout, error and empty states, a clean history); decisions explained, not only described.

## 8. Content

- Write real copy with the owner (visual-design `copy` owns voice and UX copy); placeholder text makes a project look unfinished.
- Data: open-data portals and public APIs, with the license and terms checked, attribution kept and rate limits respected. Never real people's personal data.
- Images: the owner's own, free-license libraries (read each license), or generated images where the tool's terms allow, labeled as such.
- Icons and fonts: open-source sets with their licenses recorded; fonts self-hosted.
- Scraping: check the site's terms and robots file; prefer official APIs.
- Game assets: the owner's own or clearly licensed packs, listed in `CREDITS.md`.
