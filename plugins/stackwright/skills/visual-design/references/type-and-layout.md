# Type, layout, space and shape

Load in `direct` (type and layout choices), `tokens`, `polish` and when a critique reaches hierarchy, type or spacing. House layout rules first, then the merged principles.

Contents
1. Type
2. Space
3. Layout and responsive behavior
4. Shape and depth
5. Controls and density
6. Hierarchy checks

## 1. Type

**Choose faces deliberately for the subject,** not the ones used on every project. One or two families with clear roles; if two, make them clearly different (a contrast in one axis: serif and sans, wide and narrow, heavy and light). A third face only for one outlier job (a numeral display, a signage face). When type is the visual (headlines, a hero), treat the type as part of the design, not a label on it.

| Role | Guidance |
|---|---|
| Display | Character matched to the direction. Not a default sans by habit (VT-16). Leading 1.0 to 1.1; never under 1.0 when it can wrap. Tracking can tighten to about -0.03 em; past -0.04 em letters collide. Cap display size around 6 rem; past that it stops reading as text. |
| Headings | Visible steps. Ratio about 1.2 on Operate screens (fixed rem steps), 1.25 to 1.333 or more on brand surfaces (fluid `clamp()` allowed for display and h1 only). |
| Body | 16 px or more on Persuade and Read surfaces, 14 px or more on dense Operate screens. Leading about 1.5 to 1.6 (serif body slightly more). Measure 60 to 70 characters; never over about 80. |
| Labels, captions | The body face one step smaller, sentence case, untracked (VT-19). Nothing under 12 px. |
| Data | Tabular numerals; mono only for code and real readouts (VT-21). Tables may run wide and dense. |

**Starter scale** (about 1.25): `--text-xs 0.75rem`, `--text-sm 0.875rem`, `--text-md 1rem`, `--text-lg 1.25rem`, `--text-xl 1.563rem`, `--text-2xl 1.953rem`; `--leading-tight 1.2`, `--leading-body 1.55`. Extend upward for display sizes; keep names.

**Operate surfaces:** one well-tuned family can carry everything; a fixed rem scale beats fluid type; product UI can use system fonts and familiar patterns, because trust beats surprise there.

**Fonts and licenses:** prefer open licenses (SIL OFL covers most of Google Fonts; check each family, some are Apache or UFL). Self-host the files (privacy and speed; no third-party font requests before consent). Never ship a font whose license forbids web embedding or redistribution in a public repo. State the license before adding any face (SKILL.md, Licenses). Font loading mechanics (`font-display`, metric-matched fallbacks) belong to ui-build.

## 2. Space

- **4 px base** (starter tokens): `--space-1 4px`, `-2 8px`, `-3 12px`, `-4 16px`, `-6 24px`, `-8 32px`, `-12 48px`, `-16 64px`; extend with 96 and 128 for brand-page sections.
- **Proximity is meaning.** Related things sit closer than separate concerns. Gaps grow with the level: inside a group < between groups < between sections. One gap everywhere hides the hierarchy.
- **Space before boxes.** Group with spacing and alignment first; add a card or border only when space cannot do it (VT-27).
- **Headings belong to what follows:** leave roughly double the space above a heading compared with below it.
- **Density dial** (DESIGN.md records it, 1 to 10): 1 to 3 spacious (24 to 96 px steps, marketing), 4 to 7 standard (16 to 64 px), 8 to 10 dense (8 to 32 px, dashboards). The dial changes the space tokens, never the components.

## 3. Layout and responsive behavior

| Breakpoint | Width | Notes |
|---|---|---|
| Mobile | < 640 px | Single column, 16 px side gutter, primary actions within thumb reach |
| Tablet | 640 to 1023 px | Two columns where the content allows |
| Desktop | 1024 px and up | The full layout |
| Wide | 1440 px and up | Cap the content width; let gutters grow; never stretch text |

- **Mobile first.** No horizontal scroll at 320 px (FL-2).
- **Structure carries information.** Borders, numbers, dividers and labels must encode something real about the content; they are not decoration (VT-34b, VT-36).
- **Things that stay constant on a page:** a single container width and primary button style, the same column gap throughout the body, one radius for each level of nesting, and left-aligned heading groups outnumbering centred ones.
- **Persuade pages:** at 1280 x 800, the headline, the one supporting sentence and the primary action are visible without scrolling. The first screen shows the thing itself (the product, the room, the work), not a description of it. Build and review the hero alone before the rest (`direction.md` §7).
- **Operate screens:** responsive behavior is structural (collapse the sidebar, reflow the table, change column counts), not fluid type. Standard navigation patterns are a virtue. No orchestrated page-load sequences; users came to work.
- **Read pages:** one quiet text column at a comfortable line length, a clear heading ladder and wayfinding (contents, previous and next); code, tables and notes in the shapes readers expect.
- **Overlays escape their containers:** dropdowns and popovers inside `overflow: hidden` get clipped; use `<dialog>`, the popover API, a portal or fixed positioning.
- **Specificity:** avoid selector fights; a type selector and an element selector cancelling each other's margins is a common bug.

Write the layout concept as one sentence plus an ASCII wireframe of the key screen and its alignment rule (design-plan format), for example:
```
[ wordmark ............................ Book a table ]
[ PHOTO of the room, full bleed, 60% height          ]
[ Tonight 18:00-23:00 | 4 Harbour St  | Book a table ]   <- the job's action stays on screen one
[ Menu (rows with prices) ][ The room (2 photos)      ]
```

## 4. Shape and depth

- **Radius follows role:** inner content, control, container, page region and pill each have a character; tune the system's overall sharpness, not single elements. Starter tokens: `--radius-sm/md/lg`, "vary by hierarchy".
- **Concentric corners:** a nested corner's radius equals the outer radius minus the gap between them, so the curves run parallel. Focus rings trace the owning shape without doubled curves.
- **One edge language per surface:** a defined edge or soft elevation, not both at full strength (VT-31). Accents respect the corner instead of colliding with it.
- **Shadows carry offset and blur;** a zero-offset colored halo is decoration (VT-11). On dark bases depth comes from lightness steps (+0.04 to 0.05 L per surface).
- **What looks higher behaves higher:** a surface that appears on top must sit on top in stacking order and escape clipping containers.

## 5. Controls and density

- Controls in one row share an intentional height and baseline (FN-9).
- Size and inner padding are tuned together as one rhythm; text and icons keep room to breathe.
- Visual size and target size are separate: a compact control may look small while its hit area meets FL-9.
- Typical heights: 44 to 52 px on marketing pages; 32 to 40 px in dense app UI, with the hit area expanded.

## 6. Hierarchy checks

- **Squint test:** blur the screenshot (or step back); the primary thing and the primary action should still be obvious.
- **One primary per region:** a toolbar, a card, a form each expose one clear primary action.
- **Combine at most two signals** (size, weight, color, position) to raise something; using all four flattens everything else.
- **Spend boldness in one place:** one memorable element per screen; everything around it quiet.
- **Specificity test:** if this layout would come out the same for any similar project, it is a default, not a choice (plan review). Name what makes it this product's.
