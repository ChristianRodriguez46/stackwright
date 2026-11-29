# Redesign: a new look that keeps the wiring

Load in `redesign` and `polish`. Think of a redesign as new work whose raw material is the existing page. The rule of three: **the brief wins, refinement preserves, redesign replaces.** The look gets replaced; everything the page does survives.

Contents
1. Depths
2. What survives at every depth
3. The ask
4. Before: the record and the read
5. The plan block
6. Build order
7. After: the sweep and the handoff
8. Polish (also `redesign <target> polish`)

## 1. Depths

| Depth | Untouched | Replaced | Triggered by the owner saying |
|---|---|---|---|
| **full** | content and wiring | the system and the composition: layout, hero, section forms, nav and footer | "redesign", "new look", "start the look over" |
| **restyle** | content, wiring and layout | the system only: color, type, radius, shadow, how controls look | "restyle", "reskin", "keep the layout", "just colors and fonts" |
| **polish** | content, wiring, layout and system | only items a rule names: tells, contrast, states, tokens, spacing drift | "polish", "tidy it up", "keep the look, remove the generic bits" |

When no depth is given, ask once with the three as choices and recommend the lightest one that answers the owner's complaint; "go ahead" means full. Never mix depths. If a polish reveals that the concept itself is the problem, report that and recommend restyle or full rather than quietly redesigning. A deployed URL whose source you do not have can be critiqued, but not redesigned.

On an **app screen**, full depth rearranges each screen within its current shell (what comes first, how tables, charts and forms sit); routes, navigation targets and component logic do not change, and there is no hero step.

## 2. What survives at every depth

- **Wiring.** Every link target (`href`, router `to`, `push` or `navigate` calls), every form's action, method and submit handler, every field's `name`, `id`, `type` and `autocomplete`, label targets, event handlers, routes, test hooks (`data-testid`, `data-test`, `data-cy`, `data-qa`), script tags, and any id or class that a script or test looks up. Restyle markup in the component where it already lives; logic stays where it is and props keep their names.
- **Content.** Facts, prices, dates, names and quotes carry over unchanged. Figures and quotes already on the page belong to the owner: keep them, and list any that look doubtful so they can confirm them. Add no new claims, sections or images, apart from what they supply or what the floor needs (a focus ring, a pause button).
- **Words,** except where a copy rule flags them. A flagged line is rewritten using facts the page already states, and the handoff shows each changed line next to its original. When an eyebrow goes, check whether the heading beneath it was a figure of speech; if so, promote the plain label to be the heading. Legal, terms and consent text is never rewritten. If the owner says "keep every word", copy findings become notes.
- **Brand.** A logo, color or typeface that the project's files name, or that the owner states, survives every depth, with values taken from the files. Framework defaults (stock indigo, Inter as the display face, the untouched shadcn theme) are not a brand: restyle and full may replace them, and the plan says so in case the owner thought otherwise.
- **Files.** Deleting a file or route, or replacing a whole component tree, needs a file-by-file plan the owner has approved. Tests are never changed to make a redesign pass.
- **A clean starting point.** In a git project, ask the owner to commit or stash first, so the redesign lands as one diff they can read or revert. Never commit, stash or branch on their behalf.
- **Missing logic stays missing.** States the code cannot produce (a failed load, an undo) are listed for the owner; they are not faked in the markup.

## 3. The ask

Skip it if the request already answers these. Otherwise one message:
1. Which parts must survive: the brand, a particular section or page, the layout (keeping the layout means restyle)?
2. In their own words, what feels wrong, and what should it feel like instead?
3. Any new material: screenshots, photos, figures with sources, quotes with names?
Or "go ahead" for full depth.

## 4. Before: the record and the read

1. Read the project as SKILL.md's "Existing projects" describes, then list the pages in scope: route, file, page or app screen.
2. Record the wiring: `python3 <skill>/scripts/wiring-inventory.py <target paths> --out .studio/design/wiring-before.json`.
3. Get before screenshots at 375 and 1280 (browser-qa `shots`, or the owner attaches them) and keep them for the finish review.
4. Write a four-line read from the screenshots, before looking at any scan: the page's audience and single job; at least one thing that works and will stay; the tells that most make it look generated, by ID; anything plainly broken.
5. For full and restyle, run `direct` (`direction.md`) using the existing page as the material list. The current look tells you about the product; it does not get a vote on the new one. Full gets three directions; restyle gets one or three, whichever the owner prefers.

## 5. The plan block

Show it before editing; delete nothing until the owner has seen the Files line.
```markdown
- Redesign: restyle, 2 pages (/menu, /contact)
- Before: Floor gaps FL-3 and VT-1; 5 Reflex tells; a stock purple template, but the menu table reads well and stays
- Survives: 9 links, 1 form with 3 fields, 4 handlers, 2 test hooks; the green logo color
- Files: edit src/pages/menu.astro, src/pages/contact.astro, src/styles/global.css; create none; delete none
- Direction: <the picked direction, or "restyle inside the current layout">
```

## 6. Build order

1. Tokens first (DESIGN.md and the token file), so library components and custom parts change together; ui-build maps them onto shadcn and Tailwind where the project uses them.
2. Shared pieces next: nav, footer, buttons, fields.
3. Then pages, starting with the most visited. At full depth, build the first screen alone and have it reviewed in a fresh context (`critique.md` §7) before the sections below it.
4. For several pages at restyle or full, freeze the system in DESIGN.md after the first page so later pages follow it. With more than three pages, dev-studio may offer to hand each page to its own sub-agent, along with DESIGN.md and this file, and does so only if the owner agrees.
5. Where the layout was kept (polish, restyle), layout and spacing problems become notes telling the owner which depth would fix them. Do not re-space a page you were told to keep.

## 7. After: the sweep and the handoff

1. Compare the wiring: `python3 <skill>/scripts/wiring-inventory.py <target paths> --compare .studio/design/wiring-before.json`. A missing link, form, field, handler, test hook, id or script is a FAIL; a missing heading or aria reference is a WARN. Put each one back, or record the owner's reason in DESIGN.md `## Waivers`: `DROPPED /press link: the owner removed the press page (2026-11-10)`.
2. Run the project's own checks (type check, build, tests) through dev-studio or the owner. A failing check means the redesign is not done.
3. Take after screenshots at the same widths and run the finish review in a fresh context with the before shots (`critique.md` §8). It has to say where the old version was stronger.
4. Run the pre-delivery token check (`craft-floor-and-tells.md` §6).
5. Hand off:
```
Redesign   restyle, 2 pages
Before     Floor 2, Reflex 5
After      Floor 0, Reflex 1 waived (VT-30)
Wiring     9/9 links, 1/1 form, 3/3 fields, 4/4 handlers, 2/2 test hooks, 6/6 headings
Changed    color, type, radius, button and field styles
Dropped    none
For you    1 figure kept as found ("open since 1998"): please confirm; 3 lines reworded (table below)
Shots      .studio/design/before/ and .studio/design/after/
```
Return changes by size: a few lines as snippets, one or two files as files, many files as a zip.

## 8. Polish (also `redesign <target> polish`)

Polish refines; it never redesigns by stealth. The look, content, behavior and everything outside the target stay as they are.

1. Read the system (DESIGN.md, tokens, shared components, nearby screens) and the latest critique of this target, if any.
2. Before fixing a problem, sort it: a missing token (a value the system should own), a one-off (an existing component or pattern should be used instead), a concept mismatch (flow or hierarchy differs from comparable screens: report it, leave it), or a local defect. Fix it at the lowest level that removes the cause.
3. Work through this order, and bring the whole target up to the bar rather than perfecting one corner:
   1. Floor gaps: contrast, focus, reflow, invented content, content hidden until a script runs.
   2. Missing states: loading, empty, error, success, disabled.
   3. Hierarchy, responsive and system drift: one primary per region, off-scale spacing, stray radii, raw values.
   4. Visual tells (VT list) and copy tells (CT list), within the current look.
   5. Finish checks (FN list) and cleanup.
4. If markup changes in more than two files, record the wiring first (`--out`) and compare afterwards.
5. Before and after shots at 375 and 1280 (browser-qa `compare`), the token check, then the gate line. A polish finish review looks only for what still feels machine-made.

If the concept is the problem, stop and say so, and recommend `restyle` or `full` with the reason.
