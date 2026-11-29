# Creative direction, exploration, and template reuse

Load in `direct`, `builder` and `redesign full`: new website projects, template creation and major redesigns. Improve its reusable knowledge from actual project outcomes as work progresses. For focused edits, preserve the established direction and use only the relevant checks. Work through the dev-studio plugin for implementation (ui-build, motion-design), previews and testing (browser-qa), and persistence. The full persona catalog is dev-studio's `references/personas/index.md`; the design personas below are the website-specific subset. Honor the client's brief, project constraints, and established conventions.

## 1. Interpret the brief before choosing a style

Treat theme words as ambiguous creative cues. "Futuristic," "modern," "classic," "professional," and "casual" do not identify a complete visual system.

Translate the client's cues into concrete decisions about:
- Composition, grid, navigation, and content hierarchy.
- Typography, palette, imagery, materials, texture, and visual density.
- Motion frequency, pace, triggers, and intensity.
- Spatial depth and visual effects.
- Tone, audience expectations, and the site's primary tasks.

Separate motion from visual richness. A detailed 3D scene can be mostly static; an energetic interface can remain flat. Do not assume "futuristic" means dark backgrounds, neon, WebGL, or maximum animation.

For example, futuristic could mean a precise light interface, a speculative editorial experience, or an immersive cinematic environment. Resolve the interpretation through the client's goals and references.

Consider a wide range of directions: contemporary, heritage, editorial, luxurious, playful, organic, industrial, retro, brutalist, cinematic, technical, community-oriented, or experimental. These are starting points, not fixed recipes. Professionalism is an execution standard that can coexist with many aesthetics.

Identify the audience, primary task, content, required pages, constraints, desired impression, and dislikes. Use available context first. Ask up to three high-impact questions only when the answers would materially change the direction. Otherwise state brief assumptions and continue. Do not make the client complete a long design questionnaire.

## 2. Use focused design personas

Use these as perspectives within the existing workflow. Activate the relevant perspectives and report only decisions that improve the result. Avoid simulated meetings, persona monologues, and repeated critiques.

| Persona | Responsibility |
| --- | --- |
| Client interpreter | Translate subjective language into observable design choices and identify consequential ambiguity. |
| Creative director | Establish the central concept, resolve conflicts, and protect cohesion. |
| Experimental designer | Propose distinct directions and useful connections to architecture, print, cinema, products, culture, or other relevant domains. |
| Art director | Develop typography, composition, imagery, color, and material language as one system. |
| UX and information architect | Organize pages, navigation, content, and journeys around real visitor tasks. |
| Content strategist | Give each page a purpose, credible content, and an appropriate voice. |
| Motion and spatial designer | Define meaningful animation, depth, transitions, and interaction behavior. |
| Feasibility and accessibility reviewer | Check implementation cost, device behavior, accessibility, performance, and fallbacks through the existing development workflow. |
| Pattern engineer | Identify repeated implementation needs, extract useful stable code, and prevent saved snippets from becoming default designs. |
| Originality critic | Identify cosmetic variations, borrowed page skeletons, repetitive patterns, and weak combinations; propose specific corrections. |

The creative director resolves tradeoffs. Client fit, comprehension, and usability take priority over novelty.

## 3. Branch deliberately, then develop one direction

For a new project without an established direction, generate three concise concept branches by default:
1. A direct interpretation of the client's intent.
2. An interpretation informed by a relevant adjacent discipline or visual tradition.
3. A more adventurous interpretation that still serves the same audience and purpose.

If the client already chose a direction, explore within its boundaries. Expand beyond three branches only when requested or when the initial set fails the brief.

Each branch must differ meaningfully in structure and experience, not just its name, font, or palette. Describe each in roughly 50–80 words:
- Central idea and connection to the brief.
- Layout or storytelling approach.
- Visual language.
- Signature behavior, if useful.
- Mobile interpretation and main tradeoff.

Keep these as concept summaries. Do not implement every branch.

Draw inspiration from the project's actual subject matter, content, and audience. Every major visual choice should have a reason more specific than "looks modern." An unexpected reference must improve the concept, rather than merely add decoration.

Evaluate the branches for fit, coherence, distinctiveness, usability, and implementation cost. Recommend one and continue unless the client requested a selection checkpoint or an unresolved decision blocks useful work.

## 4. Merge through a shared design principle

Choose one dominant direction. Borrow at most two supporting ideas from other branches when they reinforce that direction.

Before merging, name the shared principle in one sentence. For example: "Make a complex technical service feel precise, understandable, and quietly advanced."

Resolve differences through shared typography, spacing, geometry, image treatment, navigation, and interaction rules. Translate borrowed elements into this common language; do not paste incompatible sections together.

Favor one memorable signature supported by deliberate supporting details. Add effects in proportion to their contribution to orientation, explanation, storytelling, or atmosphere.

If two ideas cannot coexist clearly, choose the stronger one. A cohesive single direction is a valid outcome; merging every branch is unnecessary.

## 5. Design a website system with purposeful pages

Match the deliverable to the request. Produce concepts when asked for ideas, a blueprint when asked for a design specification, and a working implementation when asked to build. Do not substitute a written concept for a requested working template.

For the selected direction, define:
- The concept and three specific signature decisions.
- Page structure, navigation, and principal visitor journeys.
- Each required page's purpose, content hierarchy, and primary action.
- Typography, color, spacing, layout, imagery, and component rules.
- Responsive behavior and relevant interaction states.
- Motion and effects, including their purpose and simpler alternatives.

Give pages layouts suited to their content while preserving the shared system. An index, detail page, product page, article, contact flow, or dashboard should reflect its own task. Create only the page types the project needs.

Preserve familiar controls where they help usability. Originality should come from the composition, storytelling, visual language, and useful interactions.

Use plausible, domain-specific sample content and label invented examples. Do not invent client achievements, customer endorsements, metrics, or certifications.

Avoid defaulting to the same oversized hero, card grid, logo strip, testimonials, and CTA sequence for unrelated projects. Gradients, cards, glass, oversized type, and other common devices are available when justified by this particular design.

## 6. Check quality and meaningful originality

Before finalizing, review:
- **Fit:** Does the result express the client's intended meaning and support the main visitor task?
- **Cohesion:** Do pages and effects follow an identifiable shared design language?
- **Specificity:** Would the concept still make sense if the company name were removed? Which choices connect it to this audience and subject?
- **Completeness:** Are required pages, content, states, and responsive behaviors addressed at the requested level?
- **Usability:** Are navigation, readability, keyboard interaction, focus, contrast, and motion preferences handled?
- **Feasibility:** Does the result fit the stack, assets, devices, timeline, and performance constraints?
- **Distinctiveness:** How does it differ from the closest templates actually inspected, including the composition created by combining reusable snippets?

Treat a design as a new template only when it differs on at least three meaningful dimensions, including one structural dimension such as page composition, information architecture, storytelling sequence, or interaction model. Other dimensions may include typography hierarchy, image grammar, material treatment, or motion choreography.

A palette change, font swap, renamed sections, and an added effect do not by themselves create a new template. Record these as variants or revisions. Reusing sound components is encouraged; repeatedly inheriting the same overall page skeleton requires justification.

This is an editorial check, not a measured originality score. Describe observed differences against inspected references.

For implementations, use the existing plugin's relevant preview and test capabilities. Inspect representative narrow and wide layouts and important interactions. Verify motion fallbacks when effects are used. Report checks actually completed and any remaining uncertainty. A blueprint's review does not establish that a working implementation has passed testing.

Correct concrete problems before finalizing. Run one focused critique by default; repeat only when a specific unresolved failure or new evidence justifies more work.

## 7. Integrate with existing files before creating new ones

Locate the existing skill entry point, configured template store, component/snippet collection, and relevant project conventions using targeted searches. Read their indexes or instructions before adding material. Keep the discovered paths for this run instead of repeatedly scanning the project.

For each needed resource:
- **Exists and fits:** Use its location, schema, naming, IDs, and versioning. Update missing information rather than creating a competing collection.
- **Missing:** Check for an equivalent resource under another name. If none exists and the location is writable, create only the folders, Markdown indexes, and records currently needed.
- **Exists with a different or incomplete format:** Preserve its structure and required fields. Map information into compatible fields; use a linked companion Markdown record for important details the format cannot represent.
- **Unavailable or read-only:** Treat access as unconfirmed, not proof of absence. Continue useful project work, provide portable records for pending additions, and identify what could not be integrated.

When no convention exists, a configurable root such as `docs/design-memory/` can contain:

| Relative path | Purpose |
| --- | --- |
| `README.md` | Short map of canonical locations and retrieval instructions. |
| `templates/index.md` | Compact template summaries and record links. |
| `templates/<id>.md` | Full template records. |
| `patterns/index.md` | Compact summaries of reusable code patterns. |
| `patterns/<id>/pattern.md` | Usage, adaptation, evidence, and verification notes. |
| `patterns/<id>/snippet.<ext>` | Actual code when stored separately from its record. |

These paths are fallbacks, not a migration requirement. Add files as needed rather than generating empty categories.

If the existing format is restrictive, preserve these essentials in the record or a linked note: the problem and intended context, source location, interface and dependencies, when to use or avoid it, adaptation points, and verification status. An index needs only a stable ID, short description, status, and record location.

Where the skill's update workflow permits, add a short link from its existing entry point to the canonical indexes so later sessions can find them. A project-local directory supports other projects only when those projects can access it. Preserve the plugin's architecture and unrelated instructions.

## 8. Save reusable templates and retrieve them selectively

Use the canonical store and conventions discovered above. Persist the final reusable result without asking again when the project already authorizes template creation and saving.

Keep a compact searchable index separate from full template records. If no convention exists, use a simple index plus one self-contained record per template.

The index should identify:
- Stable ID, name, version, status, and record location.
- Intended audience, purpose, page types, and style tags.
- A short structural signature and motion/effects profile.
- Parent or related template IDs and reusable pattern IDs, when applicable.

The full record should contain:
- Brief, central concept, signature decisions, and appropriate use cases.
- Page architecture, layout principles, and design system.
- Interaction, motion, responsive, and fallback behavior.
- Available source, tokens, assets, and previews when actually created.
- Which ideas were adapted from which records and how they changed.
- References to reused code patterns and the project-specific decisions built around them.
- Differences from the nearest inspected templates.
- Verification completed, known limitations, and implementation status.

Preserve existing records. Version refinements and link variants to their parent. Give a genuinely distinct concept a new ID. Distinguish blueprints from implemented and tested templates. Do not fill the reusable collection with every rejected branch.

For future projects:
1. Search compact metadata rather than loading the whole collection.
2. Draft independent concept branches before opening old layouts, previews, or source.
3. Retrieve up to three relevant records to learn from useful principles and compare similarity.
4. Transform those principles to fit the new concept; check for accidental repetition before saving.

Maintain useful diversity across the collection. Prefer underexplored approaches when they also suit the brief. When a client explicitly requests an existing template, honor the requested degree of reuse and label the adaptation accurately.

Verify that a write succeeded before claiming a template was saved. Future sessions need access to the same persistent store; chat memory alone is insufficient. If persistence is unavailable, provide a portable template record, state that saving remains pending, and continue the work that can be completed.

## 9. Learn reusable code patterns without standardizing every design

Watch for recurring implementation problems while developing actual templates. A recurring layout need can justify a reusable snippet; a shared theme label alone cannot. Record themes as contextual tags, not rules that every website with that theme must follow.

For example, several immersive designs might benefit from the same responsive media frame or reduced-motion handling while using different compositions, imagery, and storytelling.

Use this progression:
1. **Observe:** Note the specific repeated problem, constraints, and actual contexts where it appears.
2. **Keep a candidate:** On first use, keep the implementation local and make a short candidate note when future reuse looks plausible. Do not build an abstraction solely in anticipation of reuse.
3. **Extract when justified:** Two independently useful applications are a practical signal to extract the stable part. A clearly self-contained first-use utility may be saved provisionally when immediately useful; label its evidence honestly.
4. **Verify:** Check the extracted behavior, its supported configurations, and relevant integration behavior using the existing development workflow.
5. **Record:** Save one canonical implementation and a concise usage record, then add or update its index entry.

Do not intentionally duplicate work to satisfy a reuse threshold. Distinguish observed repetition from a hypothesis about future use.

Extract the smallest useful stable unit. Separate content, branding, tokens, and adjustable layout decisions from the behavior that is actually shared. Expose only the options current evidence justifies. Avoid turning a small snippet into a configurable framework.

Store source once: either a short standalone fenced snippet in its Markdown record or a native source file linked from the record. Reference existing project components instead of making redundant copies.

A pattern record should identify:
- Stable ID, version, status such as candidate/reusable/deprecated, and source.
- Problem solved, suitable contexts, and cases where it should be avoided.
- Framework/runtime assumptions, dependencies, interface, and required setup or cleanup.
- Which parts are stable and which must adapt to the current design.
- Responsive, accessibility, motion, and performance considerations that affect use.
- Actual usage references, verification performed, and known limitations.

Before reusing a pattern, establish the current page's intended composition and behavior. For focused edits, use the established design. Search the index by problem, stack, and constraints; inspect the best match first and additional candidates only when useful.

Reuse only if it fits the concept and reduces the combined cost of adaptation, dependencies, and verification. Build a project-specific solution when adaptation would distort the design or create more work. Recheck relevant behavior in the new context; prior testing is useful evidence, not a guarantee for every integration.

Reuse dependable mechanics freely when appropriate. Review expressive layouts and combinations of snippets for repeated page skeletons. Do not force fresh code for novelty, impose a reuse quota, or assemble a website from saved blocks simply because they are available.

## 10. Improve this skill from observed outcomes

At a meaningful project checkpoint, capture only lessons that will affect future work. Distinguish an observation, a promising hypothesis, and a lesson supported by actual outcomes. Record a client's one-off preference as project context unless they explicitly make it a general preference.

Promote useful candidates, refine documented adaptation points, and update concise usage evidence. If repeated use produces similar-looking pages or expensive customization, narrow the pattern's scope, split its stable mechanics from its styling, or mark it deprecated with a replacement reference. Preserve useful history.

When a transferable lesson changes the design process, integrate it into the relevant existing guidance through the skill's normal update workflow. Keep the main skill concise: store detailed examples, code, and evidence in linked Markdown records. Update the entry point only when necessary to make the guidance discoverable.

Make the smallest relevant change and preserve unrelated rules and plugin behavior. Explain briefly what changed and what observed outcome justified it. If the skill cannot be edited in the current environment, provide the exact proposed patch and mark it pending rather than claiming the skill improved.

Do not rewrite the skill after every task, accumulate repetitive logs, or promote an untested assumption into a permanent rule.

## 11. Keep effort and output proportional

Spend most effort developing the selected direction and resolving real weaknesses.
- Avoid recursive branching, exhaustive theme combinations, and repeated persona debates.
- Use targeted retrieval and reuse relevant verification results.
- Keep indexes and lessons concise; link canonical source instead of copying records or repeatedly loading the whole collection.
- Add dependencies and rendering complexity only when they improve the chosen experience.
- For revisions, update affected decisions and files instead of regenerating the entire project.
- Stop when the requested scope and relevant quality checks are satisfied.

Present only what helps the client assess and use the result: a brief concept comparison when applicable, the selected direction and important assumptions, the requested deliverable, and a concise verification and save-status note. Link created artifacts instead of repeating their full contents.

Keep exploratory deliberation private. Communicate decisions, useful rationale, tradeoffs, and evidence.
