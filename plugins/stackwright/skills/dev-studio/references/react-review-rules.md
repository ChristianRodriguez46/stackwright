# React and Next.js review rules

Load when building or reviewing React or Next.js code. Each rule has an impact level, what to look for, and the fix. Use them as review prompts, not as style law: report a rule only where the code shows the cost (a real waterfall, a real re-render storm), in the shared finding format. Component structure rules (compound components, explicit variants, no boolean-prop piles) belong to ui-build; View Transitions belong to motion-design.

Check the framework's current docs before quoting an API: these areas move between major versions.

## Waterfalls and data fetching (high impact)

| Rule | Look for | Fix |
|---|---|---|
| Fetch independent data together | Several `await`s in a row that do not depend on each other | Start them together and await the group |
| Await late | An `await` at the top of a function whose result only one branch uses | Move the await into the branch that needs it |
| Stream slow parts | A whole page blocked on its slowest query | Wrap the slow part in a Suspense boundary with a real fallback (a skeleton that matches the layout) |
| No fetch chains in effects | `useEffect` fetching, then another effect fetching from its result | Fetch on the server, or use one data layer with caching and deduplication |

## Server side (high impact)

| Rule | Look for | Fix |
|---|---|---|
| Server actions are public endpoints | An action that trusts its caller, or checks the role only in the UI | Authenticate, authorize and validate inside every action and route handler |
| Deduplicate per request | The same query run by several components in one render | The framework's per-request cache around the query function |
| Send only what the client uses | Whole records passed as props to client components | Select and pass the fields needed; never pass secrets or other users' data across the boundary |
| Keep slow side work off the response | Logging, analytics or email awaited before responding | Run it after the response with the framework's post-response hook or a queue |

## Bundle size (high impact)

| Rule | Look for | Fix |
|---|---|---|
| Import from the source, not the barrel | `import { x } from 'big-lib'` pulling a whole index file | Import the specific module, or enable the framework's package-import optimization |
| Load heavy parts on demand | Editors, charts, maps, 3D in the first bundle | Dynamic import with a fallback; load on interaction or when visible |
| Defer third parties | Analytics, chat widgets and tag managers loaded before the page is usable | Load after hydration or on consent (privacy rules apply) |
| Client components only where needed | `"use client"` at the top of a large tree | Push the boundary down to the interactive leaf |

## Re-renders (medium impact)

| Rule | Look for | Fix |
|---|---|---|
| Derive, do not sync | State copied from props or other state through an effect | Compute it during render; memoize only if measured slow |
| Functional updates | `setCount(count + 1)` in callbacks that may run stale | `setCount(c => c + 1)` |
| Mark non-urgent updates | Typing lags because a heavy list re-renders on each key | Wrap the heavy update in a transition, or defer the value |
| Stable identities where it matters | New object or function props each render into memoized children or effect dependencies | Hoist constants; memoize only on a measured problem |
| State close to where it is used | One top-level state causing the whole page to re-render | Move state down, or split the context |

## Rendering (medium impact)

| Rule | Look for | Fix |
|---|---|---|
| Skip offscreen work | Very long pages rendering everything at once | `content-visibility: auto` with an intrinsic size, or virtualize long lists |
| No hydration flicker | Theme or stored preference applied after hydration | Set it before paint with a small inline script, or render it on the server from a cookie |
| Explicit conditionals | `{count && <List />}` rendering a stray `0` | `{count > 0 ? <List /> : null}` |
| Keys are identities | Array index keys on lists that reorder, insert or delete | A stable id from the data |

## Plain JavaScript (lower impact, hot paths only)

| Rule | Look for | Fix |
|---|---|---|
| Index before looping | `find` or `includes` inside a loop over a large list | Build a Map or Set once |
| Batch layout reads and writes | Reading layout and writing styles alternately in a loop | Read everything, then write everything |
| Exit early | Deep nesting where a guard clause would do | Return early |

## How to report

One finding per real problem, with the measured or visible cost in the scenario:
`[Major · high · confirmed] app/dashboard/page.tsx:18 — three independent queries awaited in sequence add their latencies on every load → start them together and await the group`

When nothing here applies, say "React rules: nothing found" in one line. Do not list rules that passed.
