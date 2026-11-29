# Copy: voice, UX patterns and the copy tells

Load in `copy` mode, in `direct` (the voice card) and when a critique reaches the words. The UX patterns are the house rules; the fact sheet, voice card, budgets and tells list merge the repos' copy research in our own words. ui-build writes state copy into components; this file decides what it says.

Contents
1. Principles and the UX patterns
2. Never invent: the fact sheet
3. The voice card
4. Word budgets by surface
5. Device budget per page
6. The copy tells list (one list, each with "instead")
7. Over-correction, and what is not a tell
8. The copy mode procedure and deliverable

## 1. Principles and the UX patterns

Clear, concise, consistent, useful, human. Write from the user's side: they manage *notifications*, not *webhook config*. Sentence case, active voice, plain verbs, no filler.

| Pattern | Formula | Example |
|---|---|---|
| CTA / button | Verb + outcome | "Save changes", "Create account", "Download report" (not "Submit", "OK") |
| Consistent action naming | The same verb through the flow | Button "Publish" then toast "Published" |
| Error message | What happened + why + how to fix | "Payment declined. Your bank declined the card. Try another card or contact your bank." |
| Field error | What is wrong + what is allowed | "Title is too long. Use 120 characters or fewer." |
| Empty state | What this is + why it is empty + how to start | "No projects yet. Create a project to start tracking work." + [Create project] |
| Confirmation | Name the action + its consequence; buttons labeled by action | "Delete 3 files? This can't be undone." [Delete files] [Keep files] |
| Loading | Set expectations | "Importing 1,200 rows. This can take a minute." |
| Success | Confirm what happened, briefly | "Invite sent to the team." |
| Tooltip | Only what is not obvious | (none) |

**Tone by situation:** success is pleased, not over the top; errors are calm and specific, never apologetic or vague; warnings are clear and actionable; neutral messages are informative and brief. Voice holds across the product; tone moves with the moment. Prices, forms, errors and the FAQ go plain, because readers there are anxious.

**Localization:** allow 30 to 40% text expansion; no idioms and no text inside images; never build sentences by joining fragments; format dates, numbers and currency by locale.

## 2. Never invent: the fact sheet

Before drafting anything, gather what the brief, the owner's files or the current site actually state, quoting them where you can. Each entry has a place on the page.

| Entry | Contents | Used in |
|---|---|---|
| The thing itself | A single sentence with no adjectives | h1 and the line under it |
| Right fit, wrong fit | Who it suits best, and who should look elsewhere | The line under the h1; one FAQ answer |
| The current alternative | What people use now: a spreadsheet, a big rival, nothing at all | The problem statement; any comparison |
| What sets it apart | A difference that is true and can be shown | The headings that earn their place |
| Their own phrasing | Words lifted from users, reviews and the brief | Problem statement, headings |
| Figures | Each one with where it came from | Inside sentences; never a row of made-up KPIs |
| Quirks that are true | A habit, an object, a bit of history, an in-house word | The texture a writer would otherwise make up |
| An honest limit | What it does not do, or who it does not suit | One plain admission per page |
| The offer | Price, trial, terms, the single action | Buttons and the closing section |

If an entry is empty, leave it empty: the section that needed it shrinks or disappears, and the handoff tells the owner what to supply. Mockups follow the fake-data rule (invented names, `example.com` emails, `555-01xx` phones), and samples are marked as samples. No bracketed placeholders, `[NEED]` notes or "coming soon" lines on a page.

If the owner wants copy and the facts are thin, ask up to five things in one message: what people switched from and why; the single figure they trust most; the objection they hear most often; what the product is weak at or not meant for; one unusual but true detail about how it works.

## 3. The voice card

Today's model copy rarely fails on hype words; it fails by sounding like the same pleasant, slightly wry, self-deprecating writer whatever the product, with a neat twist at the end of each paragraph. Choose a voice for this product deliberately and record it in DESIGN.md (`## Copy voice`):

```
Voice: <two or three words, e.g. "exact, dry, unhurried">
Balance: <x, not y>  e.g. "plain, not cold" / "sure, not loud"
Person: "you" for what the user gets; "we" for the work; feature lines lead with the product
Sentences: <typical length>; one longer sentence per section where it explains
Humour: <where, if anywhere>  e.g. "empty states and the 404 only"
House words: <the product's own nouns, always used the same way>
Never: <three habits this voice refuses>
```

- **Start from the owner's or client's own voice** when there is a sample of it.
- **The rival test:** swap a competitor's name into the h1, the sub-line and every heading. Any line that is still true tells the reader nothing about this product; rewrite it from the fact sheet.
- **The other-trades test:** picture this voice selling a dentist, a bike shop and a law firm. If it suits all of them, move it closer to this product.

## 4. Word budgets by surface

| Surface mode | Budget |
|---|---|
| Persuade (landing, pricing, campaign) | Headline about 8 words or fewer; one supporting sentence of about 12 to 20 words; one or two actions. About 80 words per screen; 300 to 600 visible words for a whole page. Fullness comes from pictures and scale, not more words. |
| Operate (app screens, forms, dashboards) | Buttons 1 to 3 words (verb + object); labels 1 to 3 words; helper text one sentence; errors two sentences at most; empty states two short sentences + one action. |
| Read (docs, articles, help) | Headings that say what the section holds; paragraphs of five lines or fewer; one idea per paragraph; lists only for parallel items. |
| Experience (portfolio, showcase) | The work leads; captions carry facts (client, year, role); an intro of two or three sentences. |

## 5. Device budget per page

These devices are fine once; reached for by habit they become tells. Going over budget is a Reflex finding.

| Device | Allowed per page |
|---|---|
| A heading made of two clipped fragments ("Small menu. Big flavour.") | 1 |
| A heading that pairs two numbers ("Three rooms, one garden") | 0 or 1 |
| A run of negatives ("No forms. No waiting.") | 1, and only if each item is something the user can verify |
| Contrast frames ("X, not Y", "rather than", "instead of", "without the"), all counted together | 2 |
| A wry last line closing a paragraph | 2, never back to back |
| A pun on the product's name | 1, and never in the h1 |
| A row of figures | Only figures the brief supplies |
| A list of three | Only when there really are three things |
| Numbered steps | Only when the sequence matters |
| Testimonials | Only real ones, verbatim, with name and role |
| "Since <year>" or a response-time promise | 1 of each, taken from the brief |
| Praising our own character (honest, genuine, thoughtful) | 0 |

## 6. The copy tells list

One list merged from the house rules and the repos' research. Severity: **ban** (a single use is a finding), **cap** (acceptable once, a finding when it recurs), **context** (only matters alongside other tells). `scripts/tells-scan.py --only copy` flags the ones marked S.

| ID | Tell | Instead, do | Sev |
|---|---|---|---|
| CT-1 | Vague CTAs: "Submit", "OK", "Click here", "Learn more", "Get started" as a stock second action. | Verb + outcome, using the same verb through the flow (S for "click here", "learn more"). | ban |
| CT-2 | Errors that blame, apologise or say nothing ("Oops! Something went wrong"). | What happened + why + how to fix, calm and specific. | ban |
| CT-3 | Empty states that say only "Nothing here". | What this is + why it is empty + the first action. | ban |
| CT-4 | Confirmations with "Are you sure?" and OK / Cancel. | Name the action and the consequence; label buttons with the action. | ban |
| CT-5 | Hype words in place of facts: seamless, effortless, robust, powerful, cutting-edge, next-generation, world-class, best-in-class, revolutionary, game-changing, supercharge, unlock, unleash, elevate, empower, leverage, synergy, reimagine, delve, tapestry, testament, realm, beacon, myriad, plethora, meticulous, bespoke, holistic, transformative (S). | Whatever fact the word was hiding: the setup steps behind "seamless", the number behind "powerful", the failure handling behind "robust". Literal trade uses are fine (bespoke tailoring). | ban |
| CT-6 | Stock lines: "Say goodbye to", "Look no further", "Join thousands of", "Unlock the power of", "Whether you're A or B", "In today's fast-paced world", "X made simple", "Ready to transform your X?", "Trusted by teams worldwide", "at your fingertips", "The future of X is here", "It's not just X, it's Y" (S). | Say what it does, in the product's own nouns. | ban |
| CT-7 | Residue: lorem ipsum, "[Company Name]", `{{tokens}}`, markdown symbols on the page, "Certainly!", placeholder people (Jane Doe, John Smith) and companies (Acme) (S). | Real content or a marked slot; mockups use the fake-data rules. | ban |
| CT-8 | Invented specifics: a precise time, a batch number, a percentage nobody measured, written to look concrete. **Floor** (FL-8). | Only details from the fact sheet; otherwise a plainer line. | ban |
| CT-9 | Neat, unsourced proof numbers: "3x faster", "10,000+ teams", "98% satisfied". **Floor** (FL-8). | Only figures the owner gives, with unit and source, inside a sentence. | ban |
| CT-10 | Polished testimonials: three short stories, each with a number and a punchline. **Floor** when invented. | The client's real quotes, or none; zero testimonials is a normal page. | ban |
| CT-11 | The default cast: the same few first names and invented company names on unrelated sites. | Names from the brief; mock names that fit the place and generation, marked as samples. | cap |
| CT-12 | The house voice: warm, wry, modest and literary for every client. | A voice card chosen for this product (§3). | context |
| CT-13 | Two-fragment headings, number-pair headings, negation runs, contrast frames over their budget (§5). | Other heading forms: a plain statement; an action verb with its object; the product name over the claim it makes. | cap |
| CT-14 | Virtue words about ourselves: honest, calm, quiet, genuinely, truly, simply, thoughtful, carefully, intentional (S). | Show it with a fact or an admission. A page never calls itself honest. | ban |
| CT-15 | The dry closer: a deadpan twist at the end of most paragraphs. | End on information; spend humour in microcopy. | cap |
| CT-16 | Filler grammar: a trailing ", ensuring ..." clause, a question answered straight away ("The result? ..."), a colon reveal, "plays a key role", "stands as", "serves as" (S partly). | Plain "is" and "has", with the fact up front. | cap |
| CT-17 | Worn-out metaphors: landscape, ecosystem, journey (outside travel), "in the X space", "in the heart of", "where X meets Y". | Name the actual street, tool or object. | cap |
| CT-18 | Em dashes as the default joint in every sentence; exclamation marks in body copy (S counts dashes). | Full stops, colons, brackets, semicolons where natural. | cap |
| CT-19 | Narrating the page: "Here are 3 reasons", "This section shows", "We've added", "Below you'll find". | Cut the narration and state the content; a page does not describe itself or its making. | ban |
| CT-20 | Uniform rhythm: all cards equally long, all paragraphs shaped alike. | Give words to the sections with the most facts; some run long, some are two lines. | context |
| CT-21 | Microcopy left stock under a hand-tuned hero: default form errors, "Thanks!", a bare 404. | Write labels, errors, sent messages, empty states and the 404 in the voice. | cap |
| CT-22 | Repetition: the same price or date in four or more sections; a section whose last line repeats its heading. | Give each fact one home, where it helps the reader most. | cap |
| CT-23 | Hedging: "might", "could", "consider", "perhaps" in product claims and instructions. | Commit to the claim the facts support, or cut it. | context |
| CT-24 | Jargon from the builder's side ("webhook config", "entity", "sync failed: 500"). | The user's words; technical detail only where the user needs it. | cap |
| CT-25 | Origin template: "In <year>, two friends found <old place> and kept <one detail>." | The real story from the brief, or no story section. | ban |
| CT-26 | Footer sign-off lines and a stale copyright year. | The footer holds facts: legal, contact, links; the current year. | cap |
| CT-27 | The name's metaphor run through every section (a brand called Kiln that "fires" everything). | Use it once, or never. | cap |

## 7. Over-correction, and what is not a tell

Removing one habit tends to grow its replacement. After a round of fixes, check for these:

| After you ban | What creeps in | Do this |
|---|---|---|
| Em dashes | Choppy full stops, run-on commas | Use colons, brackets or semicolons where they read naturally |
| "Not X but Y" | Its cousins: "rather than", "instead of", "without the" | Count the whole family together; just state the positive |
| Hype words | Soft words: quietly, steadily, honestly | Replace the adjective with the fact |
| Lists of three | Everything in twos | List however many there really are |
| Vagueness | Specifics that were never true | Facts from the sheet, or a simpler sentence |
| Long sentences | A staccato of fragments | Let one sentence per section run long |
| Blandness | A joke in every section | A small humour budget, spent in microcopy |

**Leave these alone:** correct grammar; plain "is" and "has"; three items when there are three; a refrain repeated on purpose; title case if it is the client's style; text the client wrote themselves (waive the finding with the brief as the reason); persuasion on a sales page, provided it rests on facts.

## 8. The copy mode procedure and deliverable

1. Read PRODUCT.md, DESIGN.md (`## Copy voice`) and the target. No voice card yet: write one and show it first.
2. Fill the fact sheet from what exists; list gaps.
3. Run `python3 <skill>/scripts/tells-scan.py <target> --only copy` for the countable tells; read the rest by eye.
4. Check every CTA, error, empty state, confirmation, loading and success message against §1.
5. Apply the rival test and §5 budgets; read it aloud as the client would.
6. Deliver, per element: the recommended copy, 2 to 3 alternatives with their tone and best use, a one-line rationale, and localization notes. For many lines use a table: `location | before | after | why (tell ID or pattern)`. List every assumed fact and every gap the owner must fill.

Changes come back by size: a few lines as a table, a whole page as an edited file, many files as a zip. In `copy` mode called by dev-studio, edit only the files named under YOU OWN; otherwise return the table.
