# Project spec: <project or feature name>

> **How to use:** copy this file, fill in what you know, and attach it or paste it into the chat with `/dev-studio new`. dev-studio reads it, together with your `DEVELOPER_PROFILE.md` if you have one, and asks only about the gaps.
> - Write **"help me decide"** anywhere you want options explained.
> - Write **"you decide"** where you do not care.
> - A filled spec plus "just build it" puts dev-studio on its fast track. The environment check, reviews, tests and privacy checks still run.
> - Tick boxes with an `x`: `- [x]`.

**Date:** YYYY-MM-DD  **Owner:** <you>  **Type:** New project | Feature in existing project | Redesign | Bug fix

## Shape the project

### Idea
- **One-line summary:** <what it is and the problem it solves> or **"help me find an idea"**
- If you need ideas: interests: __ · target role: __ · time available: weekend / 1 to 2 weeks / month+ · what I want to practice: __

### Platform
- [ ] Web (static site)
- [ ] Web app (accounts, data)
- [ ] PWA
- [ ] Desktop
- [ ] Mobile (iOS / Android / both)
- [ ] CLI
- [ ] API
- [ ] Browser extension
- [ ] Bot
- [ ] Game (web / desktop / mobile)
- [ ] help me decide

### Long-term goal
- [ ] Portfolio piece
- [ ] Real people will use it
- [ ] I want to sell it
- [ ] It will grow (accounts, multiplayer, mobile app later)
- [ ] Just learning
- What it might become in a year: __

### Stack
- [ ] Use my home stack
- [ ] Show me stretch options
- [ ] I want to use: __
- What I want to learn on this project: __

### Environment (skip if your profile is current)
- **Building on:** macOS / Windows (WSL2? y/n) / Linux; editor: __
- **Project folder** (or the output of `pwd` from it): __
- **Where it will run:** my laptop only / my VPS / shared hosting / a cloud or PaaS host / app stores / help me decide
- **Domain:** have one / will buy one / not needed / help me decide
- **Hosting budget:** $0 / under $10 a month / under $25 a month / more
- **Database:** SQLite / PostgreSQL / MySQL or MariaDB / help me decide
- **Docker:** now / later / not needed / help me decide
- **Cloud:** now / later / not needed

### Learning and portfolio
- **Explanation level:** Full / Medium / Light
- **Exercises:** snippet explain-back / "your turn" tasks / none
- **Portfolio pack** (README with screenshots, case study, resume bullets): yes / no

## Features

### Users and roles
| Role | Who they are | Can see | Can do | Must NOT be able to |
|---|---|---|---|---|
| Public / guest | | | | |
| Signed-in user | | | | |
| Admin | | | | |

### Features (in priority order)
| Feature | Must / Should / Could | Notes |
|---|---|---|
| | Must | |

### Where it lives and how users get there
<Pages or screens, navigation, entry points.>

### Key flows
**Flow: <name>**
1. User ... and sees ...
2. User ... and sees ...
- Error case: ... sees ...
- Empty case: ... sees ...

### Data
| Entity / table | Field | Type | Required | Limits / format | Personal data? | Notes |
|---|---|---|---|---|---|---|

### Rules
- **Permissions:** who can create, read, update and delete what
- **Validation:** required fields, lengths, allowed values
- **Abuse limits:** rate limits, spam protection, moderation
- **Editing and deleting:** who, when, soft or hard delete
- **Notifications:** emails or messages, and when

### Look and feel
- **Brand and references:** links, colors, fonts, sites you like and why
- **Tone of voice:** __
- **Must work on:** [ ] Mobile [ ] Tablet [ ] Desktop [ ] Dark mode
- **Content:** [ ] I'll write it [ ] Draft it with me [ ] Use open data or assets

### Privacy and legal triggers (tick all that apply)
- [ ] Analytics
- [ ] Ads or tracking pixels
- [ ] Accounts / sign-in
- [ ] Contact form / email sign-up
- [ ] Marketing emails or SMS
- [ ] Payments
- [ ] User uploads or posts
- [ ] Location
- [ ] Could be used by children
- [ ] Video, maps or social embeds
- [ ] AI features using user data
- [ ] App store or extension store release
- **Main audience location** (affects consent rules): US / EU / UK / other: __

### Technical needs
- **Existing systems to integrate:** APIs, auth provider, payment, email service
- **Expected scale:** users, requests a day, data volume
- **Performance targets:** __
- **Browser and device support:** the latest two versions of the major browsers unless stated

### Acceptance criteria ("done" means...)
- [ ] AC-1: Given ... when ... then ...
- [ ] AC-2:

### Out of scope
-

### Delivery
- **Format:** [ ] Branch or pull request [ ] Zip of new and changed files [ ] Full project zip with `.git`
- **Process:** [ ] Guided (ask at each gate) [ ] Fast track (assume and flag)
- **Deploy:** [ ] Not now [ ] Deploy guide [ ] Deploy together, step by step

### Open questions and notes
-
