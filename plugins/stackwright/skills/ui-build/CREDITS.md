# Credits

Everything in this skill is written in our own words. No sentence or code block from a source repository was copied. Ideas were combined, reworded and restructured. The owner's own documents are kept close to verbatim, with US spelling and gender-neutral wording.

## Original material
| Source | What it gave |
|---|---|
| `react-ui-libraries.md` (original guide) | The libraries-first default path, the alternatives table, when to style by hand, the practical checks, the shadcn + Vite steps, and the full 57-entry list with links and notes (from Orbit's December 2025 article "60+ Best Free React UI Libraries & Component Kits for 2025"). In `references/libraries.md` and `references/setup.md`. |
| `templates/ui-library.md` (original guide) | The whole template for a reusable CDN or npm UI library: milestones, layout, CSS and JS rules, build and release, docs site, failure modes. In `references/ui-library-projects.md`, with a license wall and a pointer to composition rules added. |
| `DESIGN_STANDARDS.md` (original guide) | Only the component floor: the state table, icon rules, accessibility items that code must get right, form and error behavior, UX copy patterns. In `references/component-rules.md`. The rest stays with visual-design and ux-review. |
| `MOTION_AND_EFFECTS.md` (original guide) | Headings only, to draw the boundary: ui-build keeps simple state transitions; everything else is motion-design. |

## Third-party repositories (ideas adapted and rewritten)
| Repository | License | Ideas adapted |
|---|---|---|
| shadcn-ui/ui | MIT, (c) 2023 shadcn | `info --json` first and which fields to read; presets and style-by-geometry; Base UI versus Radix differences; registries and namespaces; the MCP server; `--dry-run` and `--diff`; never blind `--overwrite`; fixing imports and icons after third-party adds; mapping brand tokens to shadcn variables, pinning radius and shadows, editing variants, moving control heights together; composition and styling rules (rewritten, not copied). The official shadcn agent skill is mentioned as an optional install. shadcn/ui itself is MIT; this skill contains none of its source. |
| vercel-labs/agent-skills (composition-patterns, react-best-practices) | MIT declared in README and four SKILL.md files; no LICENSE file or copyright holder | Reworded only. The one-rule, impact-level, wrong and right format; composition rules (no boolean-prop explosions, compound components, explicit variants, state ownership); the impact-ranked performance order (waterfalls, bundle, server, re-renders, rendering). No text or code reused. |
| DavidHDev/react-bits | MIT + Commons Clause | Component names, categories and shadcn registry install commands only. No source code is in this skill, and it must never go into a library the owner publishes. Notes on dependencies, reduced motion and cleanup are our own observations. |
| meta/astryx | MIT, (c) 2026 Meta Platforms, Inc. | Template-first pages; the pre-delivery token and component re-read; Astryx as an optional whole-stack choice. No endorsement implied; its name is used only factually. |
| nextlevelbuilder/ui-ux-pro-max-skill | MIT, (c) 2024 Next Level Builder | Only the idea of a master design file with per-page overrides. Its palettes, fonts and style catalogue are not used. |
| Magic UI, Aceternity UI | various | Named as component sources only, with install form for Magic UI; licenses to be checked by the owner before use. |

## Scripts
`scripts/component-check.py` and its tests are original to this skill.
