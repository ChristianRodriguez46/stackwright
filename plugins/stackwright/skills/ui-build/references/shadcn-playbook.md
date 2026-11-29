# shadcn playbook

The commands below are written as `shadcn <command>`. Run them through the project's package runner (npm, pnpm or bun) as the [shadcn CLI docs](https://ui.shadcn.com/docs/cli) show, and only with the owner's go.

How to work in a shadcn/ui project: read the project first, use the CLI to preview before changing, follow the project's base, and fix what third-party items bring. shadcn/ui is MIT (copy-paste source the project owns). Commands that install or change files run only with the owner's go (see the ui-build skill's install rule).

## Contents
1. Run `info --json` first
2. Principles
3. Commands you will give the owner
4. Presets and styles
5. Base UI or Radix
6. Registries and namespaces
7. The MCP server
8. After adding third-party items
9. Updating components safely
10. Component selection
11. Composition rules
12. Optional: shadcn's own agent skill

## 1. Run `info --json` first

Ask the owner to run `shadcn info --json` in the project (through the project's package runner, as the shadcn CLI docs show) and paste the output. Read these fields before writing a line:

| Field | What you do with it |
|---|---|
| `base` | `radix` or `base`. Decides `asChild` versus `render`, Select and Slider props, toast package |
| `style` | The geometry family (vega, nova, maia, lyra, mira, luma, rhea, sera). Do not mix styles' idioms |
| `iconLibrary` | Import icons from that package (`lucide-react`, `@tabler/icons-react`, ...). Never assume Lucide |
| `tailwindVersion` | `v4` registers colors in `@theme inline`; `v3` in `tailwind.config.js` |
| `tailwindCssFile` | The one CSS file for tokens. Edit it; never create a second token file |
| `aliases`, `resolvedPaths` | Import prefixes and where files land. Never hard-code `@/` |
| `isRSC` | When true, anything using state, effects, handlers or browser APIs needs `"use client"` |
| `packageManager` | Use it for non-shadcn installs |
| installed components | Do not import what is not added; do not re-add what is there |

If the output is unavailable, infer from `components.json` and `package.json`, say what you inferred, and mark the result `partial`.

## 2. Principles

1. **Existing component first.** Installed, then registry (search before writing custom markup), then compose, then custom.
2. **Compose, do not reinvent.** Settings page: Tabs + Card + form controls. Dashboard: Sidebar + Card + Chart + Table.
3. **Built-in variants before custom classes.** Add a variant by editing the `cva` definition when none fits.
4. **Semantic tokens only.** `bg-primary`, `text-muted-foreground`, never `bg-blue-500`.
5. **Layout in `className`, appearance in tokens and variants.** Overriding a component's color or type with classes at the call site makes every use drift.

The shadcn defaults are a floor, not a look. Left alone they produce the stock shadcn appearance; `theming.md` is how the project avoids it.

## 3. Commands you will give the owner

Run each through the project's package runner.

| Job | Command |
|---|---|
| New project | `shadcn init --name <app> --template vite --preset <style or code> --no-monorepo -y` (templates: `next`, `vite`, `start`, `react-router`, `astro`). Pass `--preset` or `--base`, plus `--no-monorepo`, or `init` stops at a prompt |
| Existing project | `shadcn init` (answers prompts; adds `components.json`) |
| Add | `shadcn add button card dialog` |
| Preview before adding | `add <x> --dry-run` (all affected files), `--diff <file>` (diff of one file), `--view <file>` (file contents) |
| Find | `shadcn search @shadcn -q "sidebar"`; `search owner/repo -q "login"`; `-t ui` filters by type |
| Docs | `shadcn docs button dialog` (URLs for docs and examples; read them before using a component) |
| Inspect an item | `shadcn view @shadcn/button` |
| Project state | `shadcn info --json` |

Always say what each command will change (files, dependencies, CSS) and suggest a clean git state first so the diff shows exactly what happened. `diff` is deprecated in favor of `add --diff`.

## 4. Presets and styles

A preset bundles style, theme, font and icon choices. Codes are opaque strings from ui.shadcn.com; never decode or build one by hand.

- Inspect: `preset resolve [--json]` (current project), `preset decode <code>`, `preset url <code>`, `preset open <code>`.
- Switching on an existing project: ask the owner which they want. **Overwrite** (`apply <code>`: replaces components, fonts and CSS variables, only if components are not customized). **Partial** (`apply <code> --only theme,font`: no component reinstall). **Merge** (`init --preset <code> --force --no-reinstall`, then dry-run and diff each installed component and merge by hand). **Skip** (same command, leaves components as they are). Run inside the project; presets do not encode the base, so pass `--base <current>` in a scratch directory.
- The style decides geometry that CSS variables cannot reach (control padding, density, softness, elevation). Pick by the DESIGN.md's geometry (`theming.md` section 5).

## 5. Base UI or Radix

Base UI has been the default for new projects since July 2026; Radix remains supported, as does React Aria. The `base` field says which one the project uses. The differences that break code:

| Topic | Radix | Base UI |
|---|---|---|
| Custom trigger element | `<DialogTrigger asChild><Button>...</Button></DialogTrigger>` | `<DialogTrigger render={<Button />}>...</DialogTrigger>` |
| Button rendered as a link | `<Button asChild><a href="..">..</a></Button>` | `<Button render={<a href=".." />} nativeButton={false}>..</Button>` (add `nativeButton={false}` whenever the rendered element is not a real button) |
| Toast | `toast()` from `sonner` | `toast` component from the project's `toast` file |
| Select, ToggleGroup, Slider, Accordion | differing prop shapes (value types, `type` versus `multiple`, scalar versus array) | check `docs <component>` before writing |

Never wrap a trigger in an extra element. When unsure, run `docs <component>` and read the example for this base.

## 6. Registries and namespaces

- Forms of reference: `@namespace/item`, `owner/repo/item` (public or private GitHub registry with a root `registry.json`), a URL, or a local file.
- Namespaces start with `@` and are set in `components.json` under `registries`, with a `{name}` placeholder in the URL; private ones can send headers, with `${ENV_VAR}` values resolved from the environment (no tokens in the file). `@shadcn` is built in. A community index of registries is listed on ui.shadcn.com.
- **Never guess a registry.** If the owner says "add a login block" and names none, ask which. Offer `@shadcn` first, then the project's configured ones.
- Each registry's items have their own license. State it before adding (`libraries.md`).

## 7. The MCP server

`shadcn mcp init` writes the config for the owner's editor (`.mcp.json` for Claude Code, `.cursor/mcp.json`, `.vscode/mcp.json`). Tools it exposes: list project registries, list and search items, view items with file contents, find examples, and get the add command. It does not replace `info`: project configuration still comes from the CLI. Suggest it when the owner searches registries often; it is the owner's choice to install.

## 8. After adding third-party items

Registry items from outside `@shadcn` assume default paths and icon sets. Every time:
1. Read each added file. Check dependencies, network calls, `eval`, analytics.
2. Replace hard-coded `@/components/ui/...` imports with the project's alias from `info`.
3. Swap icon imports to the project's `iconLibrary` and rename icons.
4. Check composition: items inside their groups, dialogs with titles, avatars with fallbacks.
5. Replace raw colors with semantic tokens, or map them (`theming.md`).
6. Add `"use client"` where `isRSC` is true and the file uses state or effects.
7. Log the source and license in `CREDITS.md`.

## 9. Updating components safely

Never `--overwrite` without the owner's explicit approval, and never fetch raw files from GitHub by hand; use the CLI.
1. `add <x> --dry-run` lists affected files.
2. `add <x> --diff <file>` for each.
3. No local edits: safe to take upstream. Local edits: read the local file, apply upstream changes while keeping them.
4. "Update everything": confirm, then `--overwrite`, and tell the owner to review the git diff.

## 10. Component selection

| Need | Use |
|---|---|
| Action | Button with a variant |
| Inputs | Input, Textarea, Select, Combobox, Checkbox, RadioGroup, Switch, Slider, InputOTP |
| 2 to 5 exclusive options | ToggleGroup |
| Data | Table, Card, Badge, Avatar, Chart (wraps Recharts) |
| Navigation | Sidebar, NavigationMenu, Breadcrumb, Tabs, Pagination |
| Overlays | Dialog (modal), Sheet (side panel), Drawer (bottom sheet), AlertDialog (confirm destructive) |
| Feedback | toast or sonner, Alert, Progress, Skeleton, Spinner |
| Empty states | Empty |
| Menus | DropdownMenu, ContextMenu, Menubar |
| Hints | Tooltip, HoverCard, Popover |
| Command palette | Command inside Dialog |
| Chat UI | the chat primitives (message scroller, message, bubble, attachment, marker, trace) instead of hand-rolled bubbles and scroll hooks |

## 11. Composition rules

Each rule: why, then a wrong and a right form in words. Code pairs are in the docs (`docs <component>`).

- **Items live in their group.** A select item goes inside a select group, a menu item inside a menu group, a command item inside a command group; otherwise grouping and a11y structure break.
- **Dialog, Sheet and Drawer always get a title.** Screen readers name the dialog from it. Hidden visually with `sr-only` if the design has none.
- **Full Card composition.** Header, title, description, content, footer; not everything crammed into content.
- **Tabs triggers live in the tab list.** Never directly under the tabs root.
- **Avatar always has a fallback** for the failed image.
- **Button has no loading prop.** Compose a spinner (with the icon data attribute), keep the label, and disable it while pending.
- **Icons in buttons** use the component's icon data attribute for placement and carry no size classes; the button sizes them. Pass icon components as objects, not string keys.
- **Use the primitive, not a styled div:** Alert for callouts, Empty for empty states, Separator for rules, Skeleton for placeholders, Badge for status chips.
- **Spacing:** `flex` with `gap-*`, not `space-x-*` / `space-y-*` (they break with conditional children and RTL). Use `size-*` when width equals height. Use `truncate`.
- **No `dark:` color overrides** on components. Semantic tokens carry both modes.
- **No z-index on overlays.** The primitives manage stacking; a manual z-index fights them.
- **Use `cn()` for conditional classes,** never template-string ternaries.
- **Forms** use the field group and field primitives with `data-invalid` on the field and `aria-invalid` on the control; disabled fields get `data-disabled` on the field and `disabled` on the control. See `component-rules.md` section 4.

## 12. Optional: shadcn's own agent skill

shadcn ships an official agent skill (inject project context, enforce the rules above, include evals). The owner can install it by following the shadcn docs. It overlaps this playbook and is the owner's choice; this skill works without it. When both are present, the owner's DESIGN.md and this skill's theming guidance win on look, and the shadcn skill wins on exact CLI behavior.
