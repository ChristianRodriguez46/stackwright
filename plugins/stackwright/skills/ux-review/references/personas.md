# Persona walkthrough (synthetic rehearsal panel)

Contents: 1 What this is and is not · 2 Mandatory header · 3 Inputs · 4 Building the panel · 5 Running a walk · 6 Neutral prompts · 7 Reading the results · 8 Output: hypotheses table · 9 Real-user test plan template · 10 Known limits

## 1. What this is and is not

A rehearsal before real research. Invented people, built from real evidence about the product's users, walk a task or react to a screen. Their reactions are model output, not data from people. Use them to find likely confusion, obvious objections, unclear wording, and to draft better interview and test plans. Never use them to decide go or no-go, set prices, estimate demand or willingness to pay, size an audience, or speak for niche, marginalized or accessibility-dependent groups. The deliverable is a list of hypotheses and a plan for testing them with real people.

Do not output scores, ratings, "would buy" percentages, satisfaction numbers or words like validated, confirmed by users or customers said. Persona reactions are "predicted", "plausible" or "to test".

## 2. Mandatory header

Every persona report begins with this block, unedited in meaning:

```
SYNTHETIC REHEARSAL, NOT EVIDENCE.
These personas are invented and answered by a language model. Such runs lean positive,
show too little spread between people, flatten and stereotype groups, favor familiar brands,
and say nothing reliable about real behavior, new product ideas or what people will pay.
Treat every line as a hypothesis to test with real people.
Model and date: <model name, YYYY-MM-DD>. Evidence used: <list>. No real customer data was sent to any outside service.
```

## 3. Inputs

Ask the owner once, in one message, for the best real evidence they have, in this order of value: interview notes or transcripts (with names removed), support tickets or emails, reviews of this or rival products, analytics (device mix, drop-off steps, search terms), survey answers, sales call notes, the owner's own written description of who uses it. Also take: the task or screen, the target (screens, URL or code), and the goal of the test.

If none exists: say so in the header, label every persona "proto-persona: assumption", keep the panel at 6, and make the first item in the test plan "talk to five real users to ground these". Do not invent statistics, quotes or backstories presented as facts.

Privacy: never paste real names, emails or other identifying details into persona prompts; strip them first. If the evidence is sensitive, summarize it in your own words and keep the raw material local.

## 4. Building the panel

Make 6 to 10 personas. Rules:

- **Grounded:** each trait traces to an evidence line (`from: ticket batch Oct, 14 mentions of password reset`). Traits with no source are marked assumption.
- **Behavior and context, not demographics:** what they do now to solve the problem, the device and place, how much time and attention they have, what they distrust, what they would compare it with.
- **Spread:** include light and heavy users, first-timers and returners, different devices, different confidence with technology.
- **At least two hostile or skeptical** personas, chosen from: someone who does not have this problem; someone loyal to a rival or to the current manual way; a budget-limited person who needs a reason not to pay; someone burned by a similar product; someone who distrusts giving data. They are there to find reasons to leave, not to be clever.
- **At least one accessibility-relevant** persona (keyboard-only, screen reader, low vision, motor, cognitive load) as a prompt to review the flow with those constraints. Label it a rehearsal prompt only; it cannot stand in for disabled users, so the test plan must recruit real ones.
- **Stress personas** are useful too: the impatient expert who skims, the deliberate tester who tries odd inputs, the distracted mobile user who is interrupted twice.

Persona card (keep to a few lines each):

```
P3  "<invented first name>", <role in one phrase>
Context: device, place, time pressure, current workaround
Goal for this task: <one line>
Knows / does not know: <domain, product>
Distrusts: <one thing>
Stance: neutral / hostile / skeptical / enthusiast-risk
Evidence: <source lines>   Assumptions: <marked>
```

## 5. Running a walk

Give each persona its own isolated run: a separate sub-agent when available and the owner has agreed to start them (say how many first), else a separate pass here with the previous persona's output cleared. Isolation stops personas echoing each other. Run each twice. Differences between the two runs show unstable answers; report those as weak signals.

Each run gets: the persona card, the artifact (screens, text, or a description of the flow, without the owner's hopes or who built it), and the neutral prompts below. It answers in first person, in plain language, in its own voice, in open text. Combine with the four walkthrough questions per step (`ia-and-walkthrough.md` §2) when the task is a flow.

Add a devil's-advocate pass at the end: one run asked only to argue why a sensible person would not use this, and what they would use instead.

## 6. Neutral prompts

The prompt must not hint at the hoped-for answer. Do not say the product is new, innovative, loved, or built by the owner. Do not offer scales. Use open prompts such as:

1. "Describe the last time you tried to <task>. What did you use and what went wrong?"
2. "Here is a page. In your own words, what do you think it is for, and who is it for?"
3. "You want to <task>. Walk through what you would do first, step by step, and say what you expect to happen after each step."
4. "What is unclear or missing here? What would you want to know before you trusted it?"
5. "What reasons might you have for not using this at all? What would you use instead?"
6. "What would make you stop partway through?"
7. "What would you tell a colleague about this, if anything?"

Make clear in the setup that rejecting the product is a fine outcome. Avoid "Would you buy this?", "How much would you pay?", "Rate this 1 to 10", and "Do you like it?" These questions produce flattery and false numbers.

## 7. Reading the results

- **Unanimous praise is a red flag.** Re-run with the hostile personas weighted up and the devil's-advocate pass; if everyone still loves it, say the panel is unreliable and note the positivity bias.
- **Look for repeated confusion** (same wording, same step) across several personas, and for objections that appear only in hostile ones.
- **Keep disagreement.** Do not average the panel into one voice; show different reasons.
- **Separate three kinds of output:** (a) copy or usability issues you can also see directly in the screens (these become normal findings, tagged with the file or screen); (b) objections and misreadings that are plausible but unverified (hypotheses); (c) things the panel cannot know (behavior, price, demand), which go to the "cannot be answered by this method" list.
- **Do not count votes.** "Five of eight personas liked it" is a meaningless number here.

## 8. Output: hypotheses table

```markdown
# Persona walkthrough: <task>   Date: <date>   Model: <name>
(mandatory header)
## Panel
(one line per persona: name, stance, evidence basis, assumption flags)
## Hypotheses
| # | Hypothesis | Personas that raised it | Confidence (low by default) | Real-user test | Result that would disprove it |
|---|---|---|---|---|---|
| H1 | First-time visitors will not realize the free tier needs no card | P1, P4 (hostile) | low | 5-second test and first-click test on the pricing page | 4 of 5 testers state "no card needed" unprompted |
## Issues visible in the artifact
(shared finding lines for wording or usability problems you can point to; these do not depend on the panel)
## Cannot be answered by this method
(price, demand, real behavior, subgroup experience)
## Next: real-user test plan
(section 9)
```

Confidence is low unless the same issue is also visible directly in the artifact (then it is a normal finding), or real evidence from the owner supports it (cite it).

## 9. Real-user test plan template

Keep it small and runnable by one person. Default: five participants per distinct user group; run more groups before more people.

```markdown
## Test plan
Goal: <the questions the hypotheses raise, 3 at most>
Participants: groups, count each, screener questions (past behavior, not opinions), people to include on purpose (at least one using a keyboard or screen reader if accessibility is in scope; at least one who matches a hostile persona)
Method: moderated task sessions of 20 to 30 minutes, or 5-second and first-click tests for single screens, plus a short interview
Tasks: 3 to 5, each written as a goal without naming the interface ("find out if you can try it without paying")
Script: neutral intro (we are testing the page, not you), think-aloud request, no leading, no helping before they give up or ask
Questions after tasks: what was unclear, what they expected, what they would do next, what they would use instead
Observe: first click, hesitation, wrong turns, misread labels, where they stop, workarounds
Record: notes in a table of task, outcome (done / helped / failed), quotes, severity; consent and where recordings are stored
Decision rule: write beforehand which results would change the design (the "result that would disprove it" column)
Afterward: compare with the persona hypotheses to see which were right, so later rehearsals can be calibrated
```

Include a screener draft and interview guide only if the owner asks; otherwise keep the plan to this outline.

## 10. Known limits (state plainly in every report)

- Synthetic personas lean positive, especially about well-known brands, and agree with each other more than real people do.
- They miss the spread between people: averages may look plausible while the range is far too narrow.
- They flatten and stereotype subgroups, and cannot stand in for people with disabilities, children, or small communities.
- They are unreliable for new products with no category to lean on, for what people will pay, and for what people actually do rather than say.
- Different models, prompts and dates give different answers; runs are not reproducible, so log model and date.
- Real-evidence grounding helps but does not fix these; a richly grounded persona is still a guess.
- Use the output to prepare real research, never to replace it.
