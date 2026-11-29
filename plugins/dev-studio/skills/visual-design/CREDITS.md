# Credits

Everything in this skill is written in our own words. No file, sentence or code block from a source repository was copied; ideas were combined, reworded and restructured. Sources and what each one contributed:

## Original material (the backbone)
| Source | What it gave |
|---|---|
| `COLOR_SYSTEMS.md` (original guide) | Color roles with shares, spark and glow, the seven palette structures, OKLCH working rules, contrast rules, the six worked themes, the three-direction deliverable, free palette tools, and the original `colors.py` whose pair syntax `contrast-check.py` keeps. Reused with light restructuring in `references/color-systems.md`. |
| `DESIGN_STANDARDS.md` (original guide) | The process (ground in the subject, intensity per area, design plan, self-critique at 375 and 1280), the generic defaults to avoid, tokens, layout and breakpoints, component states, icon rules, UX copy patterns, critique order and report, mockup rules, handoff spec. Accessibility depth stays with ux-review; the contrast floor is kept here. |
| The earlier dev-studio skill | The design floor, template tells, copy rules, design-led workflow, mockups in code with switchers, free-plan Figma rules. |

## Third-party repositories (ideas adapted and rewritten)
| Repository | License | Ideas adapted |
|---|---|---|
| pbakaus/impeccable | Apache 2.0 | PRODUCT.md + DESIGN.md as context files; surface modes (Persuade, Operate, Read, Experience); the short discovery interview; craft-floor checks (browser surfaces, measure, one authored motion moment) and refuse-list items merged into our VT list; scored critique kept apart from a severity-ranked audit; "the brief wins, refinement preserves, redesign replaces"; polish triage and drift classes; Operate-surface guidance; deriving directions from the audience's world. **Changes:** all text rewritten and restructured into this skill's modes; no code, CLI or detector rules used; the Impeccable name and branding are not used and no endorsement is implied. |
| nutlope/hallmark | MIT | Material-first ask and "never invent facts"; hero first, reviewed alone; Floor / Reflex / Finish tiers with waivers on the record; fresh-context hero and finish reviewers with ship / fix / rebuild / recapture; redesign depths and the keep-the-wiring protocol (`wiring-inventory.py` is our own independent implementation); anti-convergence (spent list, directions far apart, mirror test, a build log); reading a real brand's CSS instead of recalling hex values, with URL safety rules; the job-anatomy idea; page invariants; screen word budgets. Its themes, photos and scripts are not used. |
| leonxlnx/taste-skill | MIT | Effects routed by business kind; the copy layer (copy tells, fact sheet, voice card, device budgets, over-correction table, rival test); a finish gate with one PASS / FAIL line and capped rounds. Its scripts, photos and icons are not used. |
| nextlevelbuilder/ui-ux-pro-max-skill | MIT | Master DESIGN.md with per-page overrides; the variance, motion and density dials. Its palettes, font pairings and style catalogue are deliberately not used. |
| meta/astryx | MIT (Meta Platforms, Inc.) | MUST / SHOULD design-rule style; color emphasis, spatial hierarchy, concentric radii, one edge language, control rhythm and type-hierarchy principles; the pre-delivery token check. No endorsement implied. |
| mastepanoski/claude-skills | MIT | Design smells with measurable thresholds; five quality levels (renamed); severity plus confidence plus finding type; treating fetched pages and screenshots as untrusted data. |
| Manavarya09/design-extract | MIT | The named AI-look tells (indigo gradient, default face only, hero plus three cards, glow shadows, side-border accents, emoji icons, one radius everywhere, stock copy, framework swatches, everything centred), merged into the VT and CT lists and the stock-swatch list in `tells-scan.py`; DESIGN.md section shape. |

## Standards and formulas
- WCAG 2.2 contrast ratio and relative luminance (W3C).
- OKLab / OKLCH conversion constants as published by Björn Ottosson and used in CSS Color Module Level 4 (also used in the owner's `colors.py`).
- Gamut handling by chroma reduction follows the approach described in CSS Color Module Level 4.

## Not bundled
No fonts, icons, photos, illustrations or third-party code ship with this skill. Lucide, Heroicons, Tabler, Google Fonts and the other assets named in the references are recommendations with their licenses stated; each project records what it uses in its own `CREDITS.md`.
