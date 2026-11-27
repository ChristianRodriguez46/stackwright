# Docs and the tutor pass

Load for phase 7 docs, the `explain` mode and any documentation request. Formats come from the owner's Working preferences first; the ones below are the defaults those preferences describe.

Contents: 1 Rules for every doc · 2 README · 3 About page · 4 Feature docs · 5 Other docs · 6 Learning notes · 7 The `explain` mode · 8 Explain-back

## 1. Rules for every doc

- Written in the owner's doc voice (neutral by default; first person for a personal portfolio when the owner wants it), to professional standards.
- A doc explains a program or a feature and ends with a changelog section. Status (progress, plans, checklists, "checked on" dates) never goes in a shipped doc.
- Follow the repo's existing doc conventions. With the optional house style on: no numbers in Markdown file names or headings, no emojis, no mention of how the work was produced.
- No docs about things outside the repo: say those in chat.
- Most useful information first; show commands and examples; link instead of duplicating; update docs in the same change as the code.
- One docs and tutor card (mid tier) after verification writes them, unless the owner asked for notes per slice.

## 2. README (new projects), in this order

1. What the program does (and a demo link and demo login, if any).
2. Screenshots near the top; a short GIF when there is no live demo.
3. Features.
4. Requirements: what was used, with versions; every third-party library and asset.
5. How to build.
6. How to use it (or play it): commands and examples.
7. **Architecture:** the template or pattern used, with a Mermaid diagram.
8. Configuration: every environment variable.
9. Tests: how to run them (test commands live in the README only).
10. Privacy, when the project stores anything.
11. **Possible improvements:** what, why, rough effort.
12. License.

The first commands must work from the unzipped folder. Keep existing badges on a root README the owner already has.

## 3. About page (portfolio sites)

`about.html`: the README's content without the testing section, with screenshots at phone and laptop sizes, linking to the detailed docs in the repository. For Node and full-stack projects with no live demo it carries, in order: the description, features, requirements with versions, how to build, how to use.

## 4. Feature docs

`docs/<feature>.md`: what it does; roles and permissions; pages or endpoints; request and response examples; status codes and error messages; how it works, naming the key functions; its tuning numbers; database changes; configuration; how to test it; a changelog section.

## 5. Other docs

- `SETUP.md`: `references/environment.md` §8.
- `CHANGELOG.md`: Keep a Changelog style; per entry the date (YYYY-MM-DD), what was added, changed and fixed, database changes and deploy steps.
- `ITERATION_LOG.md`: one entry per problem found in review or testing: the problem, why it happened, the fix, the re-test result.
- `docs/decisions.md`: `references/architecture-and-scaffold.md` §4.
- A deploy guide and checklist when deploying: host, domain and DNS, HTTPS, environment variables, rollback triggers (`references/delivery-and-git.md` §7).
- A handoff spec when someone else will maintain the UI (visual-design `tokens` writes the design half).
- A privacy policy draft and the cookie inventory when they apply, labeled as drafts and not legal advice.
- `CREDITS.md`: every third-party asset, library, font and dataset with its license and attribution.

## 6. Learning notes (`docs/learning/`)

Notes that read like the owner's own study notes, not a tutorial: what I learned, how it compares with my home stack, watch-outs, small code bits.

Per area of the code:
- the files in reading order, each with its job in one line;
- the key 10 to 30 lines, with notes on what each block does and why;
- why this approach, and the alternative not used (and when it would be better);
- how it would look in the home stack, as a short side-by-side;
- how to run it, and one experiment that changes behavior and what to watch for;
- common mistakes: the mistake, the symptom, the fix;
- check-yourself questions.

Also: a primer before the build at Full and Medium level (3 to 5 learning objectives, the mental model as one diagram, new vocabulary in one sentence each, the home-stack mapping table, what each tool does, official doc links); exercises in the owner's format with solutions in a separate file; `learning-log.md` (what was learned, what confused them and what cleared it up, what to read next).

Files are named by subject (`game-loop-notes.md`), never numbered.

## 7. The `explain` mode

`/dev-studio explain <file or folder>` teaches existing code and changes nothing.

1. Read the target fully; read callers and the schema only as needed. A large folder: a fast-tier explore agent returns the map first.
2. Answer in chat at the owner's level (Full, Medium, Light):
   - what this code is for, in two sentences from the user's point of view;
   - a reading order for the files, each with its job in one line;
   - the key 10 to 30 lines, quoted, with what they do and why;
   - how data moves through it (a small diagram when it helps);
   - why it is built this way, and the alternative;
   - the same idea in the owner's home stack, when that helps;
   - how to run it and one experiment to try;
   - 2 to 3 check-yourself questions.
3. Say what you are unsure of. Do not invent the author's intent: label a guess as a guess.
4. Offer to save the explanation as study notes under `docs/learning/`; write only after a yes.
5. If the code shows a real problem (a security hole, a bug), mention it in one line and suggest `/dev-studio review <path>`; do not turn the explanation into a review.

Profile exceptions win: scripts the owner marked "no explanation unless asked" (Blender scripts, for example) come with minimal comments until they say "explain this", and then get a line-by-line or concept-by-concept breakdown.

## 8. Explain-back (learning mode, before delivery)

Ask the owner to explain, in their own words: the request lifecycle or game loop; where data lives; how auth works, if any; one decision and its trade-off. Correct gaps kindly and specifically. Where a quiz or flashcard tool is available, use it for the checkpoint questions. This is the interview rehearsal; note what was shaky in the learning log.
