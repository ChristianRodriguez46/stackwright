# Information architecture review and task walkthrough

Contents: 1 Information architecture (audit pass 2) · 2 Cognitive walkthrough (walkthrough mode) · 3 Walkthrough output · 4 Pitfalls

## 1. Information architecture review

Goal: can people find things, and does the structure match how they think about the subject? Do this before judging details, because a wrong structure makes detail fixes wasted work.

### 1.1 Build the map first
List every screen or page reachable from the primary entry points, with how you get there and how deep it sits (clicks from home). For code targets, read the routes and the nav components; for a URL, use the sitemap or crawl the nav; for screenshots, map what you can see and mark the rest unknown. Keep it as an indented outline.

### 1.2 Checks

| Area | Ask | Typical failure |
|---|---|---|
| Labels | Would the audience use this word? Does one label mean one thing? | "Resources" holding six unrelated things; "Solutions" with no hint of what is inside |
| Grouping | Are items grouped by the person's task or by the company's org chart? | Pages organized by internal team names |
| Depth and breadth | Top level has roughly 5 to 9 items; the main tasks are within 3 clicks | A key action four menus deep; a top bar with 15 items |
| Wayfinding | Can I tell where I am, how I got here, and where I can go? | No active state, no breadcrumb on deep pages, same page title everywhere |
| Search | Is there search where the content is large? Does it forgive typos and show scope? | Search that returns nothing for a plural; results with no context |
| Findability | Can the top tasks be found from the home page in a few seconds? | The main action buried in a footer or behind a login |
| Naming consistency | Same thing, same name, everywhere (nav, page title, button, email) | "Projects" in nav, "Workspaces" on the page, "Boards" in help |
| Redundancy | Duplicate paths are intentional | Three nav items leading to the same page with different names |
| Orphans and dead ends | Every page links onward; no page is reachable only by chance | A confirmation page with no next link |
| Mobile structure | The same tasks are reachable without hover or tiny menus | A mega-menu that works only on hover |
| Content hierarchy on a page | Is the most important content first, and are sections in task order? | Pricing after five scrolls of slogans |

### 1.3 Quick findability test (desk version)
For each main task, write the path you would take from the entry point, counting clicks and noting any step where the label does not obviously lead there. A path with an unclear label or more than three clicks is a finding, scaled by the task's importance. Say it is an expert estimate; the real test is a first-click test with people (see `personas.md` test plan).

### 1.4 Reporting
One finding per structural cause, with the paths affected. Offer a better grouping or label as a suggestion, but ask the owner before restructuring the whole nav. Tag IA findings `IA` plus the area.

## 2. Cognitive walkthrough

A task-focused inspection that simulates a first-time user thinking through each action. It judges learnability: can someone who has never seen this figure out the next step from what is on screen?

### 2.1 Inputs
- **Task** in the person's words, with a clear end ("Change my delivery address for next week's order").
- **User:** experience with this product and the domain, device, setting, motivation. Use the owner's description; if absent, state the assumed user at the top.
- **Start state:** where they begin and what they already know.
- **Evidence:** screens or code for every step. A missing screen makes that step `evidence-gap`.
- **Success:** how the user knows they are done.

### 2.2 Steps
1. **Decompose** the task into single observable actions (find the link, click it, locate the field, type, confirm, notice the result). Keep actions small; a screen with three required decisions is three actions.
2. **For each action, answer four questions:**
   - Q1 Will the person try to do the right thing, given what they want and what they know? (goal and mental model)
   - Q2 Will they notice the right control is there? (visibility; not hidden, not below the fold, not hover-only)
   - Q3 Will they connect that control with what they want? (label, icon, grouping, wording)
   - Q4 After they act, will they see that it worked and that they are closer to the goal? (feedback, state change, next step)
3. **Rate each action** clear, shaky or fail, using words and a one-line reason. A "no" to any question makes the action shaky; "no" to Q2 or Q3 with no alternative path makes it a fail.
4. **Find the failure points:** actions with two or more "no" answers, or one "no" at a point of no return.
5. **Estimate** first-try success in words: likely, possible or unlikely. Name the most probable failure mode (wrong path, missed control, misread label, no feedback). Do not invent percentages or times; this is inspection, not measurement.
6. **Recommend** the smallest fix for each failure point, and note quick wins versus restructuring.

### 2.3 Variants
- **Different users:** repeat for a keyboard-only user, a screen reader user, a phone user in sunlight, someone with low domain knowledge. State which behaviors differ; the answers to Q2 and Q4 change most.
- **Error path:** re-walk the step where the most likely mistake happens (wrong password, out of stock, validation fails). Can the person recover?
- **Return visit:** walk the second use, not just the first, if the product is something people use again.

## 3. Walkthrough output

```markdown
## Walkthrough: <task>   User: <who>   Start: <where>   Evidence: <screens/code/observed>
| # | Action | Q1 | Q2 | Q3 | Q4 | Rating | Note |
|---|---|---|---|---|---|---|---|
| 1 | Find "Delivery" in the account menu | yes | yes | no ("Fulfilment") | n/a | shaky | label differs from the person's word |
### Failure points
### First-try success: likely / possible / unlikely, and the likely failure
### Findings   (shared finding line, step number in the location)
### Quick wins / larger fixes
```

Cells use yes, no or n/a, plus "gap" where there is no evidence. Findings attach to the step: `[Major · high · likely] Walkthrough step 4, "Save address" — ...`.

## 4. Pitfalls

- Walking the product the way its builder knows it, not as a stranger would. Write down what the stranger knows (and does not) before step one.
- Letting a good-looking screen excuse an unclear label.
- Treating the happy path as the whole task. Include the one error most likely to happen.
- Skipping the result: the last action's feedback (Q4) is where tasks quietly fail.
- Turning the walkthrough into a score. Keep it to findings and likelihood in words.
