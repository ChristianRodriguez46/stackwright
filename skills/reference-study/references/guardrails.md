# Guardrails: learn from a reference, never copy it

Load this when a request edges toward copying, before handing values to another skill, or when the owner asks why.

## Why
- A brand's logo, name, imagery, copy and licensed font files are protected. A close look-alike (same palette, type, layout and motion together) can also raise trademark and trade-dress problems, even when no single piece is copied.
- The owner's site should read as their own. A site that is recognizably someone else's says nothing about the owner's skill.
- Measurements are facts about a page, so learning from them is fine. What matters is what you do with them: borrow the idea, change the specifics.

## Borrow / never
| Borrow (principles and measurements) | Never borrow |
|---|---|
| Type scale ratio, number of sizes, weight contrast | The font files; a paid font family chosen only because the reference uses it |
| Spacing base unit and rhythm; section padding range | A site's token file or CSS pasted as-is |
| Radius scale, shadow style (soft, hard, glow, layered) | Logos, wordmarks, brand names, product shots, illustrations, 3D models |
| Motion durations and easing family, stagger, what triggers what | Marketing copy, headlines, microcopy |
| Layout rhythm, density, grid, where the signature sits | The exact composition of a page, reproduced element for element |
| Color logic: roles, proportions, where the spark goes | The exact palette plus type plus layout together |

## Transform before handing over
1. Round (0.5 px, 10 ms, nearest named ratio).
2. Shift at least one defining quality: hue, base unit, ratio, easing curve, or the signature move.
3. Express it as a principle plus a range ("headline to body about 4x, steps near 1.25"), not as a stolen value list.
4. Check the result against the owner's brand and the project's DESIGN.md, not against the reference.

## When the owner asks for a copy
Decline plainly and briefly: "I can't recreate this site or its brand, because the look is theirs and the work should be yours. I can study it for the principles and measurements, then `visual-design direct` makes three directions that feel like this and are not it." Then offer `study`.

## Optional tool: designlang
If the owner has it installed, `npx designlang <url>` can replace `measure.mjs` for the numbers. Use only its analysis output (DESIGN.md, tokens, motion tokens) as a study table. Do not use `clone`, `remix`, `pair`, `fidelity`, logo or imagery extraction, or `--smart` (sends page data to an LLM API). Do not paste its token files into a project. Do not install it for the owner without asking: it downloads packages and a browser.
