# Tokens, DESIGN.md and the handoff spec

Load in `tokens` mode, after a `direct` pick, and when a critique checks the system. DESIGN.md is the project's look in one file: tokens a machine can read, decisions a person can read. It lives at the repo root next to PRODUCT.md (an older `.studio/design/DESIGN_PLAN.md` counts as the same thing; migrate it only if the owner agrees).

Contents
1. DESIGN.md template
2. Master and per-page overrides
3. Tokens: naming and the owner's base set
4. `tokens` on an existing project: extract and audit
5. Mapping onto shadcn and Tailwind (handed to ui-build)
6. Component documentation and the handoff spec

## 1. DESIGN.md template

```markdown
---
name: <project>
direction: <name> (<safe|bold|wildcard>), picked <date>
posture: <Restrained|Committed|Full palette|Drenched>
dials: { variance: 4, motion: 5, density: 6 }
colors:            # role: hex   (OKLCH in the table below)
  base: "#f6f3ec"
  surface: "#ffffff"
  text: "#13263a"
  muted: "#4f5d6b"
  accent: "#13263a"
  accent-contrast: "#f6f3ec"
  spark: "#e8893a"
  glow: "#f2a65a"
  focus: "#1d5fd1"
type: { display: "<face>", body: "<face>", scale: 1.25, base: "16px" }
space: { base: 4, steps: [4, 8, 12, 16, 24, 32, 48, 64, 96] }
radius: { control: 8, container: 14, region: 24 }
---

# Design: <project>
## Overview        the idea in one sentence; what the visitor remembers; surface modes and the intensity map
## Color           role table: role | hex | OKLCH | share | use; spark and glow placement; contrast table from the script
## Typography      faces with license and source; scale; leading; measure; label and data rules
## Space and layout  scale; density; grid and container; breakpoints; the key-screen wireframe and alignment rule
## Shape and depth  radius by role; edge language; shadows; dark elevation
## Components      the feel in one phrase; buttons, fields, cards: states and variants; icon library and sizes
## Imagery         what pictures show, where they come from, licenses, slots to fill
## Copy voice      the voice card (copy.md §3)
## Motion          pointer to the motion spec (motion-design) and the weight per area
## Do / Don't      this project's own rules, including the tells it is most at risk of
## Waivers         WAIVED <rule>: <reason> (who, date) · DROPPED <item>: <reason>
## Changelog       date: what changed and why
```

Keep it under about 200 lines; it is read by every builder and reviewer.

## 2. Master and per-page overrides

DESIGN.md is the master. A page that needs something different (a Drenched campaign page inside a Restrained product, a denser admin screen) gets `design/pages/<page>.md` holding only what differs, with the reason. Readers load the master, then the page file if one exists; the page file wins for that page only. More than three overrides of the same rule means the master is wrong: change it there.

## 3. Tokens: naming and the owner's base set

Name tokens by role, never by hue (`--color-accent`, not `--orange-500`). Define them once (CSS custom properties, a theme file, or the Tailwind config) and reference them everywhere. The owner's base set:

```css
:root {
  /* color, named by role */
  --color-bg: ...;          --color-surface: ...;       --color-surface-2: ...;
  --color-text: ...;        --color-text-muted: ...;
  --color-accent: ...;      --color-accent-contrast: ...;  /* text on accent */
  --color-spark: ...;       /* complementary highlight, 5% of the screen at most */
  --color-glow: ...;        /* emitted light only (blur, shadow, radial fields), never text */
  --color-border: ...;
  --color-success: ...;     --color-warning: ...;   --color-danger: ...;   --color-info: ...;
  --color-focus: ...;
  /* type */
  --font-body: ...;  --font-display: ...;
  --text-xs: 0.75rem; --text-sm: 0.875rem; --text-md: 1rem;
  --text-lg: 1.25rem; --text-xl: 1.563rem; --text-2xl: 1.953rem;   /* ~1.25 scale */
  --leading-tight: 1.2;  --leading-body: 1.55;
  /* space, 4 px base */
  --space-1: 4px; --space-2: 8px; --space-3: 12px; --space-4: 16px;
  --space-6: 24px; --space-8: 32px; --space-12: 48px; --space-16: 64px;
  /* shape and depth */
  --radius-sm: ...; --radius-md: ...; --radius-lg: ...;   /* vary by hierarchy */
  --shadow-1: ...;  --shadow-2: ...;
  /* motion: names only here; values come from motion-design's spec */
  --duration-fast: 120ms; --duration-base: 200ms; --duration-slow: 320ms;
  --ease-out: cubic-bezier(.2,.8,.2,1);
}
```

**Dark mode** (if in scope): redefine the same names under `@media (prefers-color-scheme: dark)` or a `[data-scheme="dark"]` block (plus a toggle if the spec asks). Components never change; only tokens do. Hover and pressed states come from `color-mix(in oklch, ...)` on the role tokens (`color-systems.md` §5).

## 4. `tokens` on an existing project: extract and audit

`/visual-design tokens [path]` with no DESIGN.md yet:
1. **Find the sources:** `globals.css` / `app.css` (`:root`, `.dark`, `@theme` in Tailwind v4), `tailwind.config.*` (`theme.extend`), `components.json` (shadcn style and base color), theme files, CSS-in-JS theme objects, inline styles.
2. **List what is there:** `python3 <skill>/scripts/contrast-check.py --css <file> --list` prints every color token with hex and OKLCH; `python3 <skill>/scripts/tells-scan.py <src>` counts raw values outside tokens (VT-4, FL-5 hits).
3. **Cluster and name:** near-identical colors (same role, tiny lightness or hue gaps) become one token; give each a role; spacing values snap to the scale; radii group by role.
4. **Write DESIGN.md** describing what is there, honestly, with a `## Drift` section: duplicates, off-scale values, raw values by file, missing states, contrast failures from the script. Do not change code in this mode; list proposed consolidations as a short plan for `polish` or ui-build.
5. **Design-system audit table**, in the report:

| Area | Measure | Score /10 |
|---|---|---|
| Naming consistency | role names vs hue names; one convention | |
| Token coverage | count of hardcoded hex, spacing and font values (from tells-scan) | |
| Component completeness | states, variants and docs per component | |

## 5. Mapping onto shadcn and Tailwind (handed to ui-build)

visual-design names the roles; ui-build writes the theme (`/ui-build theme`). The usual mapping, for the hand-off note:

| Our role | shadcn variable |
|---|---|
| base | `--background` |
| text | `--foreground` |
| surface | `--card`, `--popover` (with `-foreground` = text) |
| accent / accent-contrast | `--primary` / `--primary-foreground` |
| surface-2 / text-muted | `--muted` / `--muted-foreground` (also `--secondary`) |
| a tint of accent for hover rows | `--accent` (shadcn's "accent" is a hover surface, not our brand accent) |
| danger | `--destructive` |
| border | `--border`, `--input` |
| focus | `--ring` |

Spark and glow have no shadcn slot: add them as extra tokens (`--spark`, `--glow`) in the theme. Pin radius and shadow so the result does not read as stock shadcn (VT-4, VT-32).

## 6. Component documentation and the handoff spec

Component documentation (owner's template, for design-system work):
```markdown
## Component: <Name>
**Use when:** ...  **Don't use when:** ...
### Variants  | Variant | Use when |
### Props     | Prop | Type | Default | Description |
### States    | State | Visual | Behavior |
### Weights   | Weight | What it adds | Cost (gzip) |   (effects: Light / Medium / Full)
### Accessibility  Role · Keyboard (Tab/Enter/Space/Esc/Arrows) · Announced as
### Do / Don't
### Code example
```

Handoff spec, when someone else will build or maintain a screen (owner's template):
```markdown
## Handoff Spec: <screen/feature>
### Overview  (what it does, user context)
### Layout    (grid, breakpoints, responsive behavior)
### Tokens used  | Token | Value | Usage |
### Components   | Component | Variant | Props | Notes |
### States and interactions  | Element | State | Behavior |
### Responsive   | Breakpoint | Changes |
### Edge cases   empty · very long text (truncation rule) · loading · error · missing data · slow network · 100+ items
### Motion       | Element | Trigger | Animation | Duration | Easing | Light / Medium / Full | Reduced motion |
### Accessibility  focus order · ARIA · keyboard · announcements
### Content rules  character limits · truncation · formatting
```
Principles: don't assume (unspecified means the developer guesses); reference tokens, not values; show every state; explain the why ("collapses on mobile because users work one-handed").
