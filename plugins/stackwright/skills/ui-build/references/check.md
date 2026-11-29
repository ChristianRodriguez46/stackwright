# Check: the self-check list

Used by `check` mode and as the pre-delivery step of `page`, `component` and `form`. First run `scripts/component-check.py <path>` for the mechanical part, then read the flagged files and the rest of the list.

## Contents
1. Order of work
2. The list
3. Report shape
4. Stack options: Astryx
5. Template-first pages
6. Master plus page overrides

## 1. Order of work

1. Script over the target; keep its output as candidates (it matches text, not meaning).
2. Read each file in the target. Confirm or drop each candidate.
3. Walk the list below for what a script cannot see.
4. Write findings with the finding line; one summary line first with counts.
5. If invoked as a pre-delivery step, fix what is yours to fix, rerun, then report what remains.

## 2. The list

**Tokens and theme**
- No raw hex, rgb, hsl or oklch literals in component files; no raw palette classes (`bg-blue-500`); no off-scale pixel values or arbitrary `[13px]` values; spacing, radius, shadow and type come from tokens. (The theme file itself is where values live.)
- No `dark:` color overrides; no `space-x/y`; no `w-N h-N` where `size-N` fits; no manual z-index on overlay primitives.
- No second token file; no `transition: all`.
- Control heights agree across button, input, select.

**States**
- Each interactive component has hover (pointer only), focus-visible, active, disabled, loading, error, empty as applicable.
- Each data region has skeleton, empty with action, error with retry.
- Forms: labels, `aria-invalid`, `aria-describedby`, focus on first invalid field, double submit blocked.

**Accessibility floor**
- No `div` or `span` with `onClick` where a `button` or `a` belongs; no `outline: none` without a replacement focus style.
- Icon-only buttons have an accessible name; decorative icons are hidden from assistive tech.
- Every input has a visible label; images have `alt`; dialogs have titles; headings in order.
- Targets meet 24 px (44 px primary touch).
- Hover-only information is also reachable by focus and touch.

**shadcn and library use**
- Base-correct triggers (`asChild` versus `render`); items inside groups; Avatar fallback; Tabs triggers in a list; icons from the project's library; imports use the project's aliases.
- Added third-party files were read; licenses logged in CREDITS.md; no React Bits (or other restricted) source in anything the owner distributes.
- Components exist in the library before custom markup was written.

**React**
- Rules from `react-rules.md` with a scenario each; `"use client"` present where `isRSC` and state or effects require it; list keys stable.

**Scope**
- Nothing here exceeds simple transitions; effects are slots handed to motion-design.
- No invented content: fake data is labeled; missing content is a marked slot listed in the handoff.

**Delivery**
- The project builds (`npm run build` or the project's verify command; the owner runs it if this session cannot).
- Commands for the owner are listed with what they change.

## 3. Report shape

```
CHECK <target> · files <n> · script <n flagged> · confirmed <n>
SUMMARY: <n Critical / n Major / n Minor / n Nit>
[Major · high · confirmed] src/components/Pricing.tsx:42 — raw #4f46e5 on the CTA, so the theme change in dark mode leaves a bright indigo button on a dark card → use bg-primary text-primary-foreground
...
NOT CHECKED: <screen reader, real browser, contrast of runtime colors>  (hand to browser-qa / ux-review)
GATE: PASS | FIX <n> (round <k> of 3) | OPEN <n>
```
Severity guide: Critical = the component cannot be used (keyboard trap, unlabeled submit); Major = a missing required state or an a11y floor item; Minor = token drift or composition slip; Nit = style.

## 4. Stack options: Astryx

Astryx is Meta's React 19 design system (150+ components, themes, templates, an agent CLI), MIT, in beta, published as `@astryxdesign/*`. It is an alternative to shadcn, not a design tool, and only helps if the owner adopts it whole. If they do: install `@astryxdesign/core` and `@astryxdesign/cli`, run `astryx init`, then build pages with the CLI (`astryx build "<idea>"` names the template; `astryx template <name> <path>` scaffolds; `astryx component <Name>` shows props) and replace raw `div`s, imported CSS and hex or px values with its components and tokens before delivery. Do not mix it into a shadcn project casually; two component systems double the styling surface. Do not imply Meta endorsement.

## 5. Template-first pages

Start every page from the closest existing template, block or page in the project: keep its frame, gap and padding, then replace the content and read the props of each component before using it. A page invented from a blank file drifts from the system; a page cut from a template inherits spacing, states and rhythm.

## 6. Master plus page overrides

When the project has a master design file (DESIGN.md) and per-page overrides (`design/pages/<page>.md`), read the page override first for that page, then the master for everything it does not mention. A page override changes that page only; do not push it into shared components unless the owner asks.
