# Color systems

Load in `direct`, `tokens` and any critique that touches color. This file is the owner's COLOR_SYSTEMS, restructured, plus emphasis rules and the script interface. A gradient is a technique, not a color system: a palette is a set of roles, proportions and lighting rules, and a gradient is only one way to paint with it.

Contents
1. Roles first
2. Spark and glow
3. Posture: how much color
4. Palette structures (seven) and the six worked themes
5. Working in OKLCH
6. Contrast
7. Emphasis rules (MUST / SHOULD)
8. Three directions and the comparison page
9. Brand truth
10. Free palette tools

## 1. Roles first

| Role | What it does | Share of the screen |
|---|---|---|
| Base | The page background | about 60% |
| Surfaces (1 to 3 steps) | Cards, panels, nav. On dark themes, higher surfaces are lighter | about 25% |
| Text and muted text | Reading | none |
| Accent | The main action and the brand's voice | about 10% |
| Spark | A complementary highlight used sparingly: a glow behind a headline, a badge, a light streak, one icon | 5% at most |
| Glow | Color used as emitted light (blur, `box-shadow`, radial fields). Never a text color | light only |
| Semantic | Success, warning, danger, info, focus | as needed |

Also name: **border / line** (field edges need 3:1), **text on accent** (`--color-accent-contrast`), **selection**, **scrim** (for text over images). Token names describe the role, never the hue (`--color-accent`, not `--purple-500`).

## 2. Spark and glow

Two strong colors that contrast well make a pair. The spark is the third color that makes the pair look designed: take it from the opposite side of the wheel from the dominant hue (complementary or split-complementary), keep it to 5% of a screen or less, and put it where light would naturally fall. Glow is the accent or spark hue at higher chroma and low alpha with a large blur, used only as light: `box-shadow: 0 0 48px oklch(0.6 0.25 293 / 0.45)`. Neither spark nor glow is ever a text color.

## 3. Posture: how much color

Record one posture per surface in DESIGN.md, so a reviewer can tell a choice from sprawl:

| Posture | What it means | Fits |
|---|---|---|
| Restrained | Tinted neutrals carry the screen; accent on actions and state only | Operate screens, Read pages, most Quiet areas |
| Committed | One hue owns a band, the shell or the hero; neutrals elsewhere | Persuade pages, onboarding, a branded dashboard shell |
| Full palette | Several roles visible at once, each with one job | Instrument palettes, data-heavy displays, playful brands |
| Drenched | The ground itself is the brand color; text picks its own pair | Product-led heroes, posters, campaign pages |

An accent past about 10% of a screen with no declared posture is tell VT-13.

## 4. Palette structures and worked themes

Seven structures that go further than a gradient wash. "Seen in" names an entry in the owner's reference library (kept by reference-study).

| Structure | How it works | Seen in | Risk |
|---|---|---|---|
| Tinted dark, one family | A near-black tinted toward the brand hue; surfaces are 2 to 3 lighter steps of the same hue; the accent is that hue at high chroma | Green crypto | Muted text too dim: the recording's grey-green measured about 3.6:1 and needs 4.5:1 |
| Anchor pair + warm spark | Two neutrals of opposite lightness (cream and navy) carry all the text; a warm spark appears only as blurred glow | Orchard juice | The spark fails as text (2.3:1 on cream), so glow only |
| Product-led theming | Each product owns a hue that floods the hero; the anchors stay fixed; text color is chosen per hue | Orchard juice | White on lime or orange fails even for large text (about 2:1); use the dark anchor there |
| Monochrome material + signal | Greys do the work through lighting (silk, chrome, brushed metal); one signal color for action and light streaks | Graphite and red, Chrome type | Looks generic without a real material, meaning real lighting and texture |
| Split-complementary atmosphere | A dark base with a warm field and a cool field in tension (an amber planet, a violet nebula); white text; the call to action bridges both | Space bridge | Mud where the two fields meet; interpolate gradients in OKLCH |
| Instrument palette | Neutral charcoal; each functional color has exactly one job (green for go, orange for media, cyan for system, red for alerts) | Car HUD | Falls apart once the colors start decorating |
| Neon on void | Violet light emitted on black, a white pill button for contrast, a second desaturated tint in the surfaces | Neon DeFi | Turns into the generic "black + neon" look (VT-8) unless the neon belongs to lit objects |

For light, everyday products these also work (this skill's additions): **tinted paper + one committed ink** (a light ground with chroma, one strong hue for type and actions), **duotone** (two inks on one paper, every element in one of them), and **material sampling** (colors sampled from the subject's own material, wood, soil, enamel, signage, via reference-study's palette sampling).

### The six worked themes (checked by script; hex is the source of truth)

| Role | Orbit | Graphite | Orchard | Circuit | Verdant | Prism |
|---|---|---|---|---|---|---|
| Structure | Split-complementary atmosphere | Monochrome material + signal | Anchor pair + spark, product-led | Instrument palette | Tinted dark, one family | Monochrome material (chrome) + iridescent spark |
| Base | `#0b0816` | `#0a0a0b` | `#f9f7ee` | `#0e0f11` | `#06100e` | `#050506` |
| Surface | `#161029` | `#151517` | `#ffffff` | `#17191c` | `#0c1816` | `#121214` |
| Surface 2 | `#211a3a` | `#202023` | `#efe9db` | `#212328` | `#12231f` | `#1c1c1f` |
| Text | `#f4f1fb` | `#f2f2f3` | `#0f253b` | `#f3f4f6` | `#e8f3ef` | `#fafafa` |
| Muted | `#b4aacb` | `#a3a3aa` | `#4b5a6a` | `#9ba1a9` | `#9cb5ad` | `#a6a6ad` |
| Accent | `#8f6bff` violet | `#e5231b` signal red | `#0f253b` navy | `#59f015` go green | `#53b782` mint | `#fafafa` white pill |
| Text on accent | `#0b0816` | `#ffffff` | `#f9f7ee` | `#0e0f11` | `#04110c` | `#050506` |
| Spark | `#f59e4b` amber | `#f6701d` ember | `#f08a24` orange (glow only) | `#ff7a1a` media orange | `#f2c94c` gold | `#74d9fb` to `#e0b57f` sheen |
| Glow | `#7c3aed` | `#ff2a1f` | `#f6a04d` | `#38bdf8` system cyan | `#2fd08a` | the sheen colors |
| Text / base | 17.7 | 17.7 | 14.5 | 17.4 | 17.0 | 19.5 |
| Muted / surface 2 | 7.5 | 6.5 | 5.8 | 6.0 | 7.5 | 7.0 |
| Text on accent | 5.4 | 4.6 | 14.5 | 12.7 | 7.8 | 19.5 |

- **Orbit:** a deep-space base with an amber field low on the page and violet glow above. The call to action runs violet to amber, interpolated in OKLCH.
- **Graphite:** silk or brushed-metal backgrounds in greys. Red appears only on the main action and in light streaks. Red text only at large sizes (4.3:1 on the base).
- **Orchard:** cream and navy sections alternate, and an orange blur glows behind headlines. Product hues for the hero: purple `#5e27a5` with white text (9.1:1), lime `#87ca35` with navy text (7.8:1), orange `#e9a731` with navy text (7.4:1).
- **Circuit:** a charcoal dashboard where each color has one job. Alerts use `#ff4d4f`. Every functional color takes dark text when used as a fill (white on them is under 3.3:1).
- **Verdant:** the recording's look with the muted text raised from `#5b6f6b` (3.6:1 on the base, 3.1:1 on surface 2) to `#9cb5ad` (8.8:1 on the base, 7.5:1 on surface 2). Gold sparks mark rewards and highlights.
- **Prism:** black with chrome type and objects. The cyan-to-gold sheen lives only on reflections and edges, never on text or fills.

The themes are starting points and proof that the method works, not a menu: before reusing one, check the design log (`direction.md` §5). A theme used on a recent project is spent. Note that five of the six are dark; a light subject deserves a light structure, not a dark theme by habit (VT-15).

## 5. Working in OKLCH

OKLCH (`oklch(L C H)`) works in lightness, chroma and hue as people see them, so ramps stay even and hues do not drift. All current major browsers support it.

- **Ramps:** fix the hue and step lightness from about 0.98 down to 0.15 in 10 to 11 stops. Let chroma peak in the middle and fall off at both ends. Keep chroma inside sRGB unless the project targets wide-gamut screens (the script warns when a value is outside sRGB; oklch.com shows the gamut edge).
- **Tinted neutrals:** greys with chroma 0.005 to 0.02 at the brand hue feel designed. Pure greys feel like defaults.
- **Dark elevation:** each surface step is about +0.04 to 0.05 lightness. Shadows barely show on dark bases.
- **States from tokens:** `color-mix(in oklch, var(--color-accent) 85%, white)` for hover and `color-mix(in oklch, var(--color-accent) 85%, black)` for pressed, so a theme only defines roles. Check the mixed results too: compute them once and pass them to the script.
- **Gradients:** interpolate in OKLCH to avoid grey dead zones: `linear-gradient(in oklch, ...)`. Build mesh-like fields from 2 to 4 stacked `radial-gradient`s at different positions instead of one diagonal wash, and add 3 to 6% grain against banding.
- **Light and dark:** define roles once, with `light-dark()` or a `[data-scheme]` block. Components never change; only tokens do. Dark is not an inversion: lower the chroma of big surfaces, raise the lightness of accents, recheck every pair.

## 6. Contrast

- Text needs 4.5:1; large text (24 px, or 18.66 px bold) and UI parts need 3:1, against the real background (WCAG 2.2).
- Text over imagery, glass or 3D: measure against the lightest and the darkest region that can sit behind it, or add a scrim. The script takes several backgrounds and reports the worst.
- Glow and spark colors are not text colors.
- Product-led hues choose their own text color: compute both white and the dark anchor and use the higher (`--best-text`).
- Check every state pair: hover and pressed fills with their text, the focus ring against the base and the surfaces, field borders against their surface.
- Run the script on every pair in the tokens and put the results in DESIGN.md (`## Color`, contrast table).

Script (Python 3, no dependencies; on Windows use `py` for `python3`):
```
python3 <skill>/scripts/contrast-check.py "#f4f1fb:#0b0816" "#b4aacb:#211a3a"          # fg:bg pairs, as before
python3 <skill>/scripts/contrast-check.py "oklch(0.7 0.12 160):#0c1816|#12231f" --kind large   # worst of two backgrounds
python3 <skill>/scripts/contrast-check.py --oklch "#8f6bff" "#f59e4b"                    # convert hex to OKLCH
python3 <skill>/scripts/contrast-check.py --best-text "#87ca35" "#ffffff" "#0f253b"      # which text color wins on a hue
python3 <skill>/scripts/contrast-check.py --palettes directions.json --html .studio/design/directions.html
python3 <skill>/scripts/contrast-check.py --css src/app/globals.css --pair "foreground:background" --pair "ring:background:ui"
```
It accepts hex, `rgb()`, `hsl()`, `oklch()`, `oklab()` and shadcn-style bare HSL channels, composites alpha, never rounds a failing ratio up, and exits 1 when any pair fails. The `--palettes` input format is in §8.

## 7. Emphasis rules

- **MUST** judge a foreground and its background as one decision, never a color on its own.
- **MUST** keep color from being the only signal for status or meaning; add an icon, text or pattern.
- **SHOULD** give each local action group one primary emphasis; peers and destructive actions stay clear without competing.
- **MUST** keep the primary action identifiable when actions collapse at small widths, without raising every remaining control.
- **SHOULD** let hover and press tints blend with the surface they sit on, so the element keeps its identity.
- **MUST** keep every interaction state (resting, hovered, pressed, focused, selected, disabled) visibly different in light and dark; muted text and disabled text must not look identical.
- **MUST** keep hover color optional: touch and keyboard users get the same meaning without it.

## 8. Three directions and the comparison page

For Expressive and Immersive work the plan offers three directions on one comparison page (an artifact):
- **Safe:** fits the subject's conventions.
- **Bold:** pushes one structure further: a stronger spark, a darker base, product-led color.
- **Wildcard:** a structure the owner did not ask for that still fits the subject.

Make them far apart: different structures, and at least two of ground lightness, anchor hue family and posture differ between any two. Three tints of one idea is one direction.

Each direction shows its name, a one-line mood, its structure, the role table (hex, OKLCH, share of the screen), where the spark and glow appear, the contrast results, and a sample hero, card, button and skeleton in that palette. The owner picks one or mixes them, and the choice becomes the tokens.

Input for `--palettes` (the script fills OKLCH, runs the default pairs and writes the page):
```json
{ "title": "Fieldnotes: color directions",
  "directions": [
    { "name": "Harbour", "kind": "safe", "mood": "Chart room at dawn", "structure": "Anchor pair + warm spark",
      "posture": "Restrained", "spark_use": "glow behind the headline", "glow_use": "lamp light on the hero photo",
      "colors": { "base": "#f6f3ec", "surface": "#ffffff", "surface-2": "#ece6d8", "text": "#13263a",
                  "muted": "#4f5d6b", "accent": "#13263a", "accent-contrast": "#f6f3ec", "border": "#8a8f96",
                  "spark": "#e8893a", "glow": "#f2a65a", "focus": "#1d5fd1" } } ] }
```
Default pairs, for roles that exist: text and muted on base, surface and surface-2 (text); accent-contrast on accent (text); accent, border and focus on base (UI, 3:1). Add `"pairs": [["fg","bg","text|large|ui"], ...]` for anything else (for example a product hue with its text). Spark and glow are shown but never tested as text.

## 9. Brand truth

Never take a real brand's colors or fonts from memory: recalled hex values are confidently wrong. In order: the project's own files (tokens, theme, logo SVG, brand guide); values the owner pastes; a measurement by reference-study (`/reference-study measure <url>`). If none is available, ask once for the primary color and fonts, or build without brand claims.

## 10. Free palette tools

oklch.com (an OKLCH picker with the gamut edge), Huemint (palettes generated for a layout), Realtime Colors (a palette previewed on a real page), Adobe Color (color-wheel harmonies), Coolors, Adobe Leonardo (contrast-based ramps) and Radix Colors (ready-made ramps). Use them for ideas; the script decides contrast.
