# Craft floor, gates and the visual tells list

Load this before any UI edit (polish, redesign, mockup) and in every critique. It holds the one floor, the one visual tells list and the finish checks. Copy tells live in `copy.md`. The floor and the "generic defaults to avoid" come from the owner's DESIGN_STANDARDS; the repos' lists were merged into them, de-duplicated, and each item given an "instead".

Contents
1. How the rules bind (Floor, Reflex, Finish, waivers, rounds)
2. The floor
3. The visual tells list (one list, each with "instead, do")
4. Finish checks
5. Design smells with thresholds
6. Pre-delivery token check

## 1. How the rules bind

Three tiers, so a reviewer always knows what may be argued with:

| Tier | Meaning | Who can waive |
|---|---|---|
| **Floor** | Correctness, access and honesty. A page that breaks one is not done. | Nobody in the pipeline. Only the owner, in their own words, and it stays listed as a known issue. |
| **Reflex** | A default that models (and tired humans) fall into: the tells below. | The direction, on the record, with a reason about this page. |
| **Finish** | Craft detail visible only up close. | Never blocks; each one is fixed or answered. |

**Waivers** go in `DESIGN.md` under `## Waivers` and in the critique report, one line each:
`WAIVED VT-30: the direction is a print-shop neobrutalism; every surface uses the offset shadow, so it is the system`.
A good waiver names the element, the reason and why the reason is true of this project. "Looks nice", "on purpose" or a reason copied from another waiver is not a waiver. The same tell waived on three projects in a row is a house style: record it in the design log and DESIGN.md instead of waiving it again.

**Rounds.** A finish gate runs at most 3 fix rounds on the same issue. Each round ends with one line:
`GATE: PASS` · `GATE: FIX <n open> (round <k> of 3)` · `GATE: OPEN <n> (rounds used up)`.
OPEN means stop fixing, list what is open with the reason, and hand it to the owner. Never declare PASS by judgment when a check still fails.

Check codes in the tables: **S** = `scripts/tells-scan.py` can flag it; **K** = `scripts/contrast-check.py`; **L** = look at a screenshot; **C** = read the code.

## 2. The floor

The owner's design floor, kept whole, plus the honesty rule. Every item applies to every surface and every intensity.

| ID | Rule | Check |
|---|---|---|
| FL-1 | **Contrast (WCAG 2.2 AA).** Body text and placeholders 4.5:1; large text (24 px, or 18.66 px bold) 3:1; meaningful icons, field edges, focus rings and chart marks 3:1 against what touches them. Text on images, glass, video or 3D is measured against the worst backdrop it can sit on. Never round up: 4.49 fails. | K, L |
| FL-2 | **Reflow at 320 px** with no horizontal scroll, and nothing lost at 200% zoom. No `100vw` widths; full-height heroes use `dvh`/`svh`, not `vh`. | S, L |
| FL-3 | **Visible focus** on every interactive element: instant (no fade), 3:1 against its surroundings, never hidden by a sticky bar or overlay, tracing the element's shape. | S, L |
| FL-4 | **Icons:** inline SVG from one library per project (Lucide by default, or Heroicons or Tabler; never mixed), one stroke width, color through `currentColor`, 20 to 24 px in UI and 16 px in dense places on a 4 px grid. No emojis, as icons or as decoration. Primary navigation pairs every icon with a visible label; icon-only controls get an `aria-label` (a `title` alone is not enough); decorative icons get `aria-hidden="true"`. | S (via VT-51, VT-52), C |
| FL-5 | **Tokens, not raw values:** every color, font family, size step, space, radius, shadow and z-layer comes from a token (CSS custom properties or the Tailwind theme). | S, C |
| FL-6 | **All states designed:** default, hover, focus-visible, active, disabled, loading, empty, error, success (and selected where it applies). Loading content gets a skeleton shaped like the content, not a spinner in the middle of it. | C, L |
| FL-7 | **Motion safety** (details in motion-design): a designed reduced-motion version of every animation; content visible with scripts off; no `transition: all`; nothing animates off-screen or in a hidden tab; anything moving on its own for over 5 s can be paused; no more than 3 flashes a second. | S, C |
| FL-8 | **Honesty:** never an invented metric, testimonial, quote, customer logo, rating, case-study count, team member or address. A form never shows "Sent" when nothing was sent. Missing facts become a marked slot or a smaller page. | C, L |
| FL-9 | **Targets:** 24 x 24 CSS px minimum, 44 x 44 for touch-first controls; a compact control may look small while its hit area stays large. | L, C |
| FL-10 | **Readable text:** nothing under 12 px; body 16 px or more on Persuade and Read surfaces, 14 px or more on dense Operate screens; running text leaded 1.4 or more. | S, L, C |
| FL-11 | **Every signature effect has a Light (CSS-only) version** that keeps its signature, so the page works and reads without the heavy weight. | C |

## 3. The visual tells list

One merged list. Each tell is a default that says "nobody decided this". It is a Reflex unless marked Floor. If the brief asks for a Reflex item in so many words, it is allowed (a client who wants a cream-and-serif bookshop gets one); reaching for it out of habit is not.

### Color and surface
| ID | Tell | Instead, do | Check |
|---|---|---|---|
| VT-1 | Purple or indigo into blue or pink gradients; cyan on black; the "AI product" palette. **Floor.** | One anchor hue mixed for this product in OKLCH; solid fills; any gradient stays inside one hue family and acts as light. | S, L |
| VT-2 | A gradient as the whole identity. | Carry identity in type, layout, one committed color and a signature element. | L |
| VT-3 | Gradient-filled text. | Emphasis by size, weight, or a second line. | S |
| VT-4 | Framework stock swatches as the brand (Tailwind indigo-500, violet-600, blue-600, slate-900; the untouched shadcn neutral theme). | Mix the brand color for this product and write down why it fits. | S |
| VT-5 | Pure `#000` ink on pure `#fff` paper. | Tint neutrals toward the anchor hue (OKLCH chroma 0.005 to 0.02). | S |
| VT-6 | Grey text on a colored surface. | Use the surface's paired "on" token, or tint the secondary text from the surface hue. | K, L |
| VT-7 | Cream or beige paper + high-contrast serif + terracotta or clay accent (the bookish default). | Move one axis on purpose: the accent first, then the paper, then the display face. | L |
| VT-8 | Near-black + one neon green or vermilion accent (the "tech" default); neon strokes on black with no light source in the scene. | Pick ground lightness from the use scene; a dark ground gets a hue of its own; neon only on lit objects that could emit it. | L |
| VT-9 | Pale and shy: a light grey screen whose only color is a small blue button. | Choose a color posture on purpose (`color-systems.md` §3) and give color a job. | L |
| VT-10 | Hue chosen by category: blue for software and finance, green for health. | Take hues from the product's own world: its material, place, users, history. | L |
| VT-11 | Haze effects: soft color clouds, blurred orbs behind headlines, colored halos with no offset. | Solid or textured surfaces; depth from stepped lightness and shadows that have an offset and a blur; the glow role only where something emits light. | S, L |
| VT-12 | Glass and backdrop blur over a flat background. | Glass only where something real sits behind it, with text checked against the worst backdrop. | S, L |
| VT-13 | Accent everywhere: more than about a tenth of a screen without a declared posture. | Accent marks the primary action, the current state and the spark (5% of a screen at most). | L |
| VT-14 | Rainbow: many unrelated hues and no roles. | Roles first: ground, surface, ink, muted, line, primary, spark, glow, states. | L |
| VT-15 | Light or dark chosen by category ("dev tools are dark"). | Decide from how it is used: by whom, where, under what light, for how long. | L |

### Type
| ID | Tell | Instead, do | Check |
|---|---|---|---|
| VT-16 | Only a default face (Inter, Roboto, Open Sans, Poppins, Lato, Arial, the system font) as the display voice. | A display face whose character fits the direction; a plain sans may stay for body and UI on Operate surfaces. | S |
| VT-17 | More than three families, or more than three weights in running use. | Display + body, plus one outlier with one job. | S, L |
| VT-18 | One word in a heading singled out by color, highlight or italics. | Style the heading as a whole; if something needs stress, break the line or add a smaller second line. | L |
| VT-19 | Tracked small capitals on labels, tags, nav links and table heads. | The body face one step smaller, sentence case, no extra tracking. | S |
| VT-20 | An eyebrow or kicker above a heading that only announces it. **Floor** (owner's ban list). | Delete it. If it carried a fact, make that the heading, or use a real label (`<figcaption>`, `<th>`, `<label>`, `<time>`). | S, L |
| VT-21 | Monospace worn as a "technical" costume, on small data labels and meta rows. | Mono only for code and real readouts (an instrument panel, a terminal, measurements). | S, L |
| VT-22 | The centred stack: badge, title, lede, buttons and mark all on one axis. | Two centred elements at most; break one alignment on purpose. | L |
| VT-23 | Prose wider than about 75 characters or squeezed under 45. | 60 to 70 characters for running text. | L |
| VT-24 | A timid scale: section heads barely bigger than body text. | Visible steps: about 1.2 ratio on Operate screens, 1.25 to 1.33 or more on brand surfaces. | L |

### Layout and structure
| ID | Tell | Instead, do | Check |
|---|---|---|---|
| VT-25 | The default page skeleton: hero, a row of three feature cards, a call-to-action band, footer. | Build from the visitor's job and the category's own sections: the menu, the schedule, the work, the product doing its job. | L |
| VT-26 | Same-size cards of icon + heading + text as the page structure; an icon in a colored tile or coin. | Vary size and form by content; inline icons; a list, a table or one large statement. | L |
| VT-27 | A card inside a card. **Floor** (nested containers are never the answer). | One containment layer; group with space before adding boxes. | L, C |
| VT-28 | The SaaS card kit: everything in identical rounded cards with the same soft grey shadow and the same hover lift. | Let content decide the container; give each clickable element one hover cue, and none to things that cannot be clicked. | L |
| VT-29 | A thick colored stripe down one side of cards, callouts or list items. | A hairline, a tinted surface, or nothing. | S |
| VT-30 | Hard offset shadows (`4px 4px 0`) outside a direction built on them. | Shadows with offset and blur, or an edge, as the system decides. | S |
| VT-31 | A thin border plus a big soft shadow on one surface. | Pick one way to show an edge per surface. | S, L |
| VT-32 | One radius on everything, or radii that vary at random. | Radius by role (control, container, region); nested corners concentric: inner radius = outer radius minus the gap. | S, L |
| VT-33 | Everything centred, section after section. | Left-align most text groups; center one moment on purpose. | L |
| VT-34 | Identical seams: each section divided by the same gap or rule. | Vary the transitions: open space, a hairline, a tinted band, a new ground color. | L |
| VT-34b | Broadsheet by reflex: hairline rules everywhere, zero radius, dense newspaper columns on a subject that is not a publication. | Structure that encodes the content (borders, numbers and dividers must mean something), not newspaper costume. | L |
| VT-35 | Big-number blocks: an oversized figure above a tiny caption, or a band of three or four stats. | A figure only with its unit and source, inside the sentence it proves. | L |
| VT-36 | Step numbers or 01 / 02 / 03 on items that have no order. | Numbers only when the order is the content. | L |
| VT-37 | An uncapped container on wide screens; text touching the screen edge on a phone. | Cap the container and let the gutters grow; at least 16 px of side padding on phones. | L |
| VT-38 | Thin screens: a heading and one line adrift on a wide canvas. | Every screen has something with mass: a picture, a table, a statement at section size. | L |
| VT-39 | Modals by default, for tasks that do not need to interrupt. | Inline or progressive disclosure; keep modals for real interruptions or protected focus. | L |
| VT-40 | The stock close: an email sign-up band before the footer when the job is not subscribing. | End on the job's own action: book, buy, download, visit. | L |
| VT-41 | Reflex chrome: wordmark left, links center, button right; a footer of four link columns and a social row. | Decide the nav and footer for this site and record the choice. | L |

### Imagery, content and chrome
| ID | Tell | Instead, do | Check |
|---|---|---|---|
| VT-42 | Invented proof: metrics, testimonials, logo walls, ratings, counts. **Floor** (FL-8). | The owner's real material, a marked slot, or nothing. | C, L |
| VT-43 | Hand-drawn browser chrome (traffic lights, URL pill) or a device frame around everything. | A real screenshot in a `<figure>`; one frame at most, with real content inside. | L |
| VT-44 | A fake product UI of styled boxes and made-up numbers. | Capture the real product (browser-qa `shots`), or a labeled sample built from its real states. | L |
| VT-45 | A drawing of the subject (a loaf, a plant, a mascot) where a photograph belongs; geometric masks faking an organic cut-out. | A licensed photograph, the product itself, or type at scale; a real cut-out asset. | L |
| VT-46 | Empty colored boxes where pictures should be; a row of blank portraits. | A few marked slots the owner fills, or set the content in type. | L |
| VT-47 | Mood stock and the trade's cliché shot (latte art from above, hands on a laptop). | The owner's photos, or licensed detail shots that carry a fact; list stand-ins to replace. | L |
| VT-48 | 3D, particles or shaders unrelated to the subject; WebGL on a cafe page. | Heavy effects only where the business kind earns them (`direction.md` §4) and where they show the product. | L |
| VT-49 | Decoration text: rotated labels, scroll cues, version or BETA pills, weather strips, captions under every image. | Delete it; a fact it carried moves to a caption or the footer. | L |
| VT-50 | Template punctuation: `A · B · C` meta strings, `→` appended to every link, "WORD — fragment" labels, decorative status dots. | Line breaks, columns, a verb as the label. | S |
| VT-51 | Emoji or unicode glyphs as icons. **Floor** (FL-4). | One icon library. | S |
| VT-52 | Two icon libraries on one page. | One library; a brand mark may come from elsewhere. | S |
| VT-53 | Sparklines, progress rings and soft rounded boxes standing in for content. | Real data or nothing. | L |

### Motion seen in a still (the motion itself belongs to motion-design)
| ID | Tell | Instead, do | Check |
|---|---|---|---|
| VT-54 | Fade-up on everything; the same entrance on every section. | One authored moment per view, the rest still; ask motion-design for the spec. | C |
| VT-55 | Content that stays invisible until a script shows it. **Floor** (FL-7). | Render it visible; let the script add the class that hides it before animating. | S, C |
| VT-56 | `transition: all`, or transitions on width, height, top or left. **Floor** (FL-7). | Name each transitioned property; move things with transform and opacity. | S |

**Spend boldness in one place.** Make one element memorable and keep everything around it quiet. Before finishing, remove one decoration. (Owner's rule; every tell above is a symptom of breaking it.)

## 4. Finish checks (answered, never blocking)

- FN-1 Browser surfaces themed: `::selection`, `caret-color`, `scrollbar-color`, focus ring style, link underline offset.
- FN-2 Tabular numerals in tables, prices and changing figures.
- FN-3 Typographic quotes and a real ellipsis in prose.
- FN-4 `text-wrap: balance` on headings, `pretty` on paragraphs; no one-word last line in a heading at 375 or 1280.
- FN-5 One filled primary button style per page; never two filled buttons side by side.
- FN-6 No lone item on the last row of a grid under a fuller row.
- FN-7 Heading levels never skip; the document has `lang`, a `<title>` and a meta description.
- FN-8 Images reserve their aspect ratio (no layout shift); helper and error text reserve their line.
- FN-9 Mixed controls in one row share a height and baseline.
- FN-10 Highlights sit behind the x-height; underlines 2 px or thinner, offset 0.25 em or less.
- FN-11 Content a phone never gets: nothing important shown at 1280 is hidden at 375.

## 5. Design smells with thresholds

Measurable red flags for critique. Each one alone is a question; two or more in one area is a finding.

| Area | Smell |
|---|---|
| Type | Body under 16 px (Persuade, Read) or 14 px (Operate); any text under 12 px; multi-line leading under 1.3; more than 3 families or 3 weights |
| Color | Pure black on pure white; more than 5 hues with no roles; accent over 10% of a screen with no posture; contrast fails (FL-1) |
| Spacing | Off-scale values (13, 17, 23 px) used more than 3 times; the same gap between every element; headings sitting closer to the previous block than to their own (aim for about twice the space above) |
| Consistency | More than one style for the same button level; radii that change at random; mixed icon styles or sizes |
| Edges | Text within 16 px of a phone edge; a container with no max width at 1920 |
| Depth | Shadows with no offset; a border and a heavy shadow fighting on one surface; something that looks on top but sits underneath |
| Dated | Bevels, gloss, drop-shadowed text, skeuomorphic textures with no reason in the direction |

## 6. Pre-delivery token check

Before any UI work is handed back (polish, redesign, mockup, or a self-check for ui-build):

1. Re-read every changed file. Replace raw colors, font sizes, spacing, radii, shadows and z-index numbers outside the token block with tokens, or add the missing token on purpose.
2. Run `python3 <skill>/scripts/tells-scan.py <changed paths>` and act on every Floor hit; fix or waive each Reflex hit.
3. Run `python3 <skill>/scripts/contrast-check.py` on the token pairs (or `--css <tokens file>`), including hover, disabled-adjacent and focus pairs.
4. Confirm every state in FL-6 exists for each interactive component you touched.
5. Write the one gate line (§1).
