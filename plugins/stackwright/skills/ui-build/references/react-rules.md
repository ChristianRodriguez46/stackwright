# React rules: composition and performance

Short rules in the format: one rule, its impact, a wrong shape and a right shape (described in words; show code only when the shape is subtle). Reworded from the ideas in Vercel's React guidance; use them when writing and when reviewing. Impact order: eliminate waterfalls and cut bundle size first, then server work, then re-renders, then micro-optimizations.

## Contents
1. Rule format (use it when adding a rule)
2. Composition rules
3. Performance rules by impact
4. Reviewing with these rules

## 1. Rule format

```
RULE <id> · IMPACT <critical|high|medium|low> · <one-line name>
Why: <the cost in one or two sentences>
Wrong: <the shape that causes it>
Right: <the shape that fixes it>
```
One rule per entry, impact stated, wrong and right always paired.

## 2. Composition rules

| Impact | Rule | Wrong | Right |
|---|---|---|---|
| High | No boolean-prop explosions | A card with `isCompact`, `hasImage`, `showFooter`, `isFeatured` that branch inside | Compose with children: a card root plus header, media, footer parts the caller includes or leaves out |
| High | Compound components for anything with parts | A tabs, menu or accordion API that takes arrays of config objects for every part | A root that holds shared state in context and exports named parts that read it |
| Medium | Name the variants | A mode flag toggling between two different layouts | Two explicit components (`ThreadComposer`, `EditComposer`) sharing small internals |
| Medium | Children over render props | `renderHeader`, `renderBody` props | `children` and slots as sub-components; keep render props for cases that need data passed back |
| Medium | State has one owner | Siblings each keep a copy and sync with effects | Lift state into a provider; parts consume a small interface (state, actions, meta) so the provider's storage can change without touching parts |
| Medium | The provider is the only place that knows how state is stored | Parts call a specific store or fetch directly | Parts call context actions; swap local state for a server cache without editing parts |
| Medium | React 19 | `forwardRef` wrappers and `useContext` out of habit | `ref` as a normal prop; `use(Context)` where the project is on React 19 (skip if on 18) |

## 3. Performance rules by impact

**Critical: waterfalls**
- Start independent requests together (`Promise.all` or parallel loaders); do not `await` one after another when they do not depend on each other.
- Move `await` to the branch that needs the value; do not block code paths that never use it.
- Use Suspense boundaries so a slow section streams in while the rest renders.

**Critical: bundle size**
- Import from the specific module, not a barrel file that pulls a whole icon or utility set into the bundle.
- Lazy-load heavy, rarely used parts (editors, charts, maps, modals) with dynamic import.
- Defer third-party scripts (analytics, chat widgets) until after the page is interactive.

**High: server (Next and server components)**
- Fetch in parallel on the server; share one cached read per request for repeated lookups.
- Do non-blocking work (logging, analytics) after the response is sent.
- Treat server actions as public endpoints: authenticate and authorize inside each one (dev-studio's security lane reviews this).
- Pass only the fields a client component needs across the server/client boundary.

**Medium: re-renders**
- Compute derived values during render; do not copy props into state and sync with an effect.
- Use functional state updates when the next value depends on the previous.
- Mark non-urgent updates (filtering a big list while typing) as transitions.
- Keep object and function props stable only where a memoized child needs it; do not wrap everything in `useMemo`.

**Medium: rendering**
- Long off-screen sections: `content-visibility: auto` with an intrinsic size.
- Avoid hydration flicker for values from storage (theme, locale): set before paint with a tiny inline script or render them server-side.
- Render conditionally with an explicit boolean; `{count && <X/>}` prints `0`.

**Low-medium: JS**
- Hoist constants and regular expressions out of render; use `Map` or `Set` for repeated lookups; combine multiple passes over the same array in hot paths.

Lists: virtualize beyond a few hundred rows; keep list items memoizable with stable keys. Images: set width and height to prevent shift; lazy-load below the fold.

## 4. Reviewing with these rules

In `check`, report a rule only with a file and line and a scenario ("search box re-renders the 500-row table on every keystroke because filter state lives in the page root and the table is not a transition"). A rule without a scenario in this codebase is advisory at most. Measure before large refactors; the rules rank where to look, not what is slow.
