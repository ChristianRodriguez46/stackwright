# Direct: setting a new look

Load in `direct` mode, and in `redesign full` for the new look. Output: PRODUCT.md (if missing), three directions on one comparison page, the owner's pick, then DESIGN.md. Nothing is built until the owner picks.

Contents
1. Two sizes of direct
2. Read first
3. Ask once, material first
4. PRODUCT.md
5. Classify each surface: mode, intensity, business kind, dials
6. The job and the category's anatomy
7. Anti-convergence and the design log
8. The direction card and the pre-emit score
9. Present, pick, stop
10. After the pick

## 1. Two sizes of direct

- **Design-led** (landing pages, portfolios, branded and showcase sites, UI libraries; anywhere the look is part of the deliverable): the full flow below, three directions, comparison page, hero first.
- **Light touch** (ordinary app UI: a tool, a dashboard, a CRUD app): skip the tournament. One Quiet direction for Operate surfaces: a tinted-neutral posture, one accent mixed for the product, the library's components themed (ui-build maps it), tokens and DESIGN.md. Offer at most two accent options side by side. Run the full flow only if the owner asks.

## 2. Read first

Before asking anything, read what exists: PRODUCT.md, DESIGN.md (or an older `.studio/design/DESIGN_PLAN.md`), the theme and tokens, `.studio/RECON.md`, and the **design log** (§7). A section, feature or state inside an established look inherits that look: it is not a new direction, so do not run this flow for it.

**Reference board:** when `.studio/design/REFERENCES.md` exists, read it automatically, with its principles synthesis and the measured study tables (`.studio/design/measure-*.md`, or the `.json` when you need exact values). Use its principles and measured values (type ratios, spacing base, radii, durations) as evidence for the directions, and its "Avoid" lines as extra spent items. Borrow principles, never a brand's exact palette, logo, copy or imagery.

**No board yet:** if the owner mentions sites, apps or recordings they like, or attached screenshots, suggest `/reference-study study <links or files>` first (clickable where possible) and choose colors and type only after the board. If they say go ahead without it, note in DESIGN.md that the references were not studied.

## 3. Ask once, material first

One message, even for a five-word prompt; use the multiple-choice tool for the parts that have options. Assert the likely answer for each and invite correction, so the owner can reply "go ahead".

1. **Material**, the question that decides most: what real things can the page show? Product screenshots (or a URL or folder that browser-qa can capture), their own photos, figures with a source, quotes with a name attached, logos they have permission to use. Whatever is missing becomes a marked slot or a licensed stand-in; **figures, quotes, people and logos are never made up**.
2. **Audience and the job:** who arrives, in what situation, and the one thing they should do.
3. **Feel:** 3 to 6 words, plus anything to avoid. "Clean and modern" is not a feel; ask for an extreme (editorial, technical, playful, austere, warm, luxurious, raw).
4. **Constraints:** stack, an existing brand color or font (from files, never memory), accessibility or locale needs, deadline.

Anything they skip is inferred, and the inferences are listed in a single line at the start of the next reply. Facts are never inferred: a figure they did not give simply does not appear. A precise brief needs only a short confirmation; a sparse one needs one round, at most two. Never ask for CSS values.

## 4. PRODUCT.md

Write it once per project (root of the repo; the owner commits it). It holds product truth; DESIGN.md holds the look.

```markdown
# Product
## Platform            web | ios | android | desktop; stack
## Users               who arrives, from where, in what state of mind
## Purpose             the problem it solves; what success looks like
## Surfaces            | Page or screen | Surface mode | Intensity | The one job |
## Only true here      what this product can claim that a neighbour cannot (with proof)
## Voice               three words; anti-references (what it must never look or sound like)
## Material on hand    real: photos, numbers (with source), quotes (with name), logos (with permission)
                       absent: everything not given (never invented)
## Constraints         accessibility, locales, performance, deadlines, things that must not change
```

## 5. Classify each surface

**Surface mode** (what counts as success for the person on this page; decided per page, not per product):

| Mode | The visitor | Examples | Ambition shows as |
|---|---|---|---|
| Persuade | decides and acts | landing, pricing, campaign | commitment: a point of view, real imagery, one signature |
| Operate | completes a task | app screens, dashboards, settings, forms | precision: familiar patterns, consistency, density |
| Read | understands something | docs, articles, help, changelogs | comprehension: measure, hierarchy, wayfinding |
| Experience | is inside the work | portfolio, gallery, showcase | the work leads; the interface recedes |

A tool's landing page is Persuade; its docs are Read.

**Intensity per area** (owner's rule; motion-design applies it): Quiet (app screens, forms, dashboards), Expressive (landing pages, portfolios, marketing), Immersive (showcase and storytelling pages). One site can mix them. Intensity decides how much motion and depth an area may use; the floor never changes. Defaults: Operate and Read are Quiet; Persuade is Expressive with an Expressive or Immersive hero; Experience is Expressive or Immersive.

**Business kind decides the effects budget:**

| Kind | Heavy effects (shader, WebGL, real-time 3D, particle fields) | What leads instead |
|---|---|---|
| Software, AI, developer tools, fintech apps | Allowed when they show or explain the product | The product itself, running, in a real capture |
| Games | Allowed; the game's own art first | Key art, in-engine shots, the trailer poster |
| Hardware and devices | Allowed for the product (a render only if the brief asks for 3D) | Photographs of the object |
| Physical products and brands | No; one product render only if asked | Photographs of the product, in use |
| Services (clinic, agency, studio, trade) | No | People at work, the work, type and flat color |
| Places (cafe, shop, hotel, gym, venue) | No | Photographs of the place, hours and address, the booking |

**Dials (1 to 10), recorded in DESIGN.md:** **variance** (1 to 3 centred and calm, 4 to 7 balanced, 8 to 10 asymmetric and bold), **motion** (1 to 3 Light, 4 to 7 Medium, 8 to 10 Full: the weight motion-design builds to), **density** (space tokens, `type-and-layout.md` §2). Dials tune a direction; they never replace one.

## 6. The job and the category's anatomy

Name what the visitor comes to do (book, buy, visit, subscribe, try, hire, read, play) and how real sites in that category are built around it: where the action lives (a booking picker in the nav and hero for a restaurant; today's hours and address for a shop; the latest issue for a newsletter), which sections are the category's own (the menu, the timetable, the lineup, the archive, the work), and how the page ends (on the job's action, not a stock sign-up band, VT-40). The direction dresses this anatomy; it never replaces it with hero, three cards, CTA band, footer (VT-25).

## 7. Anti-convergence and the design log

Without memory, every project drifts to the same few looks. The log is that memory.

**Where it lives:** somewhere that survives across projects: the owner's docs folder (for example `dev-studio/design-log.md` in an attached claude.ai Project, or `~/.dev-studio/design-log.md`), else `.studio/design-log.md` or a copy the owner attaches. Keep a copy at `.studio/design-log.md` in the repo either way.

**Format** (one row per pick, newest first):
```markdown
| Date | Project | Surface | Direction | Structure / posture / anchor hue | Ground | Display / body | Layout shape | Signature | Waivers |
|---|---|---|---|---|---|---|---|---|---|
| 2026-11-10 | fieldnotes | Persuade | Harbour (safe) | Anchor pair + spark / Restrained / 251 | light | Fraunces / Inter | full-bleed photo hero | the chart-room photograph | none |
```

**Before proposing:**
1. Read the newest 10 rows. Everything in the last 3 projects is **spent** for this one unless the owner asks for it; the worked themes in `color-systems.md` count once used.
2. **The spent list** (always): the tells in `craft-floor-and-tells.md` §3, especially VT-1, VT-7, VT-8, VT-25 and VT-28; the faces used in the last 3 rows; a hue picked for the category (VT-10).
3. **Name the autopilot version and drop it.** Write one line describing the page this prompt would get with no thought, and one line for its predictable twist; neither one ships.
4. **Derive candidates from the subject's world,** not from design trends: list 5 to 7 things the audience knows by heart (artifacts, places, rituals, print traditions, signage, tools of the trade, what it looked like before the web), each with how it looks (ground, colors, type voice, one signature). If more than half come from one material family, dig further. On Operate and Read surfaces, take type, palette and density from that world, never its controls: a working screen is never dressed as a cockpit or a newspaper.
5. **Choose three far apart:** safe, bold, wildcard (`color-systems.md` §8). Compare on six axes: ground lightness, anchor hue family, palette structure, display face class, layout shape, signature kind. Any two directions differ on at least three; each differs from the last 3 log rows on at least three.
6. **Mirror test:** if a similar business in the same category asked tomorrow, would it receive this same combination? If so, change one axis and say which.

**After the pick:** append the row (with any waivers) to `.studio/design-log.md`. Then, if this session can write to the owner's cross-project log (a Projects tool with write access, or a reachable docs folder), append it there; if it does not (sub-agents never do), give the owner the row as a ready-to-paste block and say where it goes. Called by dev-studio, put the row under REQUESTS so the manager writes it. The same tell waived on three consecutive projects is a house style: note it in the log instead of waiving it again.

## 8. The direction card and the pre-emit score

Each direction, in this order:
- **Name** and **one-line mood**; **kind** (safe, bold, wildcard).
- **Idea:** one sentence a reader could disagree with, true of this product and no other.
- **Color:** structure, posture, the role table (hex, OKLCH, share), where the spark and the glow appear, contrast results (script).
- **Type:** display and body faces by name, why they fit, license.
- **Layout:** the shape and the hero posture, as one sentence and a small ASCII wireframe.
- **Signature:** the element people will recall afterwards, placed on the first screen and made from real material.
- **Intensity map and dials;** what heavy effects (if any) the business kind allows.
- **Honest risk:** what could go wrong (too dark for the use scene, a face that fails at small sizes, a spark that fails as text).

**Pre-emit score:** before showing, rate each direction 1 to 5 on six axes and rework any axis below 3. Add one line naming the lowest axis and what you changed; if nothing is weak, say what you cut, rather than inventing a flaw.

| Axis | 3 means | 5 means |
|---|---|---|
| Point of view | sets a mood | takes a position someone could argue with |
| Hierarchy | the order takes a moment to find | the order is obvious even when blurred |
| Specificity | suits the category | only works for this product |
| Restraint | carries a decoration it does not need | its boldness sits in one place |
| Floor risk | two or three likely floor gaps | contrast, states and a Light version all workable |
| Distance | three axes away from recent log rows | almost nothing in common with the last three rows |

## 9. Present, pick, stop

1. Write `.studio/design/directions.json` and run `python3 <skill>/scripts/contrast-check.py --palettes .studio/design/directions.json --html .studio/design/directions.html`. Fix every failing text pair before showing (or show it as the direction's risk, never silently).
2. Publish the page as an artifact (or give the file path), then one message: 5 lines of summary, each direction in three lines (idea, look, risk), your recommendation and why, open assumptions with their defaults.
3. Ask with choices: **Safe · Bold · Wildcard · Mix (say which parts) · Re-roll safer · Re-roll bolder**. A re-roll removes every direction already shown; after two re-rolls in a row, ask what quality is missing.
4. **Stop.** This is the design gate: the owner picks. Called by dev-studio, return the RESULT with `STATUS partial` and the pick as the OPEN question.

## 10. After the pick

1. Append the design-log row (§7: Project doc via the Projects tool when the session has one, else a paste block for the owner).
2. Write DESIGN.md (`tokens-and-design-md.md`): tokens, type, space, shape, posture, intensity map, dials, copy voice, the direction's own Do / Don't list, waivers.
3. Next: `/visual-design mockup` (hero first), `/motion-design spec` for Expressive and Immersive areas, or `/ui-build theme` to map the tokens onto shadcn and Tailwind.
