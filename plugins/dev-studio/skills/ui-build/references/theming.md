# Theming: tokens to shadcn and Tailwind, away from the stock look

visual-design writes the tokens (DESIGN.md, `tokens`); this file is how they land in code. No DESIGN.md? Do not invent a look: send the owner to `/visual-design direct` (new) or `/visual-design tokens` (extract from code), or for a light job ask once for brand color, font and radius feel.

## Contents
1. How the layers connect
2. Role mapping
3. Extra tokens
4. Radius, shadow, fonts, type scale
5. Pick a style by geometry
6. Restyle variants, control heights, focus
7. Dark mode
8. Why every app looks like shadcn, and the counter
9. Verification
10. Token check before delivery

## 1. How the layers connect

CSS variables live in `:root` (light) and `.dark`. Tailwind maps them to utilities (`bg-primary`) through `@theme inline` (v4) or `tailwind.config` (v3). Components only use the utilities. Change a variable and every component changes; change a utility name in one place and you have forked the system. Edit the file named by `tailwindCssFile`; do not make a second token file.

Every color is a pair: the name for surfaces and the `-foreground` for text and icons on it.

## 2. Role mapping

Map each DESIGN.md role to the closest variable, then keep the pairs.

| shadcn variable | Role |
|---|---|
| `--background` / `--foreground` | Page canvas and default text |
| `--card`, `--popover` (+ foreground) | Raised surfaces |
| `--primary` / `--primary-foreground` | The main action color and the text on it |
| `--secondary`, `--muted`, `--accent` (+ foreground) | Quiet surfaces, muted text, hover states |
| `--destructive` | Errors and destructive actions |
| `--border`, `--input`, `--ring` | Hairlines, field borders, focus ring |
| `--chart-1` ... `--chart-5` | Data series |
| `--sidebar-*` | Sidebar set |

Rules: keep the colors in the format the brand gives (hex stays hex; OKLCH is the shadcn default and is fine for new palettes). Do not map two roles to one value just to fill the table; a missing role is a gap to report. Check each foreground/background pair with visual-design's `scripts/contrast-check.py` (text 4.5:1, large text and UI parts 3:1).

## 3. Extra tokens

Success, warning and info are not in the default set. Add them to the same CSS file, in `:root` and `.dark`, then register them:
- Tailwind v4: add `--color-warning: var(--warning)` (and `-foreground`) inside `@theme inline`.
- Tailwind v3: add `warning: "oklch(var(--warning) / <alpha-value>)"` under `theme.extend.colors` (the variable must then hold bare channels).
Then use `bg-warning text-warning-foreground`. Hover or active variants (`--primary-active`) follow the same path. Never use raw palette classes like `text-emerald-600` for status.

## 4. Radius, shadow, fonts, type scale

- **Radius.** `--radius` derives every step by arithmetic. When the DESIGN.md has its own scale, pin each step (`--radius-sm` through `--radius-4xl`) in `@theme inline` and replace the existing lines rather than adding a second block. Confirm which classes the installed style uses for buttons, inputs, cards and badges; some cap small controls with a `min()` expression you may need to edit.
- **Shadow.** Override Tailwind's shadow scale in `@theme` (not `@theme inline`). Copy multi-layer shadows exactly. For a hairline-only system set `--shadow-xs` to none, because inputs and outline buttons use it.
- **Fonts.** Load the DESIGN.md faces (self-host or the project's loader), set the sans, serif and mono variables, and a body and a heading variable. State the font license in CREDITS.md. If a face is missing, name the fallback you used.
- **Type scale.** Define the DESIGN.md's steps as utilities or theme tokens (size, weight, line height, tracking). Do not leave headings on default sizes.

## 5. Pick a style by geometry

The style fixes control padding, density, softness and elevation, which variables cannot reach. Read the DESIGN.md's radius, control heights, shadows and density, then choose:

| Style | Character | Pick when the design has |
|---|---|---|
| vega | The classic shadcn look | Neutral, conventional geometry |
| nova | Compact | 32 to 36 px controls, 6 to 8 px radius, hairlines over shadows |
| maia | Soft, rounded, generous | 40 px+ controls, 12 px+ card radius, airy editorial pacing |
| lyra | Boxy and sharp | 0 to 4 px radius, hard edges, mono or technical type |
| mira | Dense | Data-heavy UI, 28 to 32 px controls, tight tables |
| luma | Pillowy, soft elevation | Pill buttons, layered soft shadows, glassy surfaces |
| rhea | Luma, more compact | Luma softness at product density |
| sera | Editorial | Serif-led, content-first layouts |

Pass the style as `--preset` at `init`. Switching later follows the preset rules in `shadcn-playbook.md` section 4.

## 6. Restyle variants, control heights, focus

- Express DESIGN.md component recipes as `cva` variants in the component source (`variant` and `size`), not as `className` at call sites.
- **Control heights move together.** If the button height changes, change input, select and icon-button heights to match, or forms misalign.
- **Focus.** Keep a visible ring at 3:1 against its surroundings. A custom solid outline with offset needs an unlayered rule so it beats the `outline-none` utility, and the default ring shadow canceled so you do not get two rings.
- Add the DESIGN.md "Don't" list as checks (no radius outside the scale, no second accent on buttons, no bold display type) and run them at the end.

## 7. Dark mode

Class-based `.dark` on the root; in Next.js, `next-themes` with `attribute="class"` and `defaultTheme="system"`. Dark values are designed, not inverted: separate lightness for surfaces, softer borders, shadows that still read. Do not write `dark:bg-...` on components.

## 8. Why every app looks like shadcn, and the counter

Defaults are neutral gray, one radius, light shadows, system or Inter type, and the standard card-and-button rhythm. Adding more components does not fix it. What does:
1. Take color, type, radius and shadow from the DESIGN.md, not from the preset's theme.
2. Choose the style by geometry, not by habit.
3. Pin the radius and shadow scales.
4. Restyle variants so the signature details (button shape, field border, card edge) differ.
5. Spend one hand-built element per screen on the signature moment (`libraries.md` section 2).
6. Run visual-design `critique` on the result. If it says "generic", the fix is a design question, not more code.

## 9. Verification

Typecheck; no console errors; the page loads from the top with no horizontal overflow at 375 and 1280; dark mode works; focus rings are visible on every control type. For a theme job, offer a design-system page: contrast-checked color pairs, type specimens, spacing, radius and elevation ladders, each component's state matrix, edge cases (long text, empty, overflow), and do and don't pairs. browser-qa takes the screenshots.

## 10. Token check before delivery

Re-read every file written. Replace each raw `div` or `span` that duplicates an existing component, any imported one-off CSS, and every hard-coded hex, rgb or px value with the component or a token. Then build the project, and deliver what builds, not a description of it. `scripts/component-check.py` covers the mechanical part.
