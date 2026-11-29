# Setup: shadcn and Tailwind

For `setup` mode and for any build in a project that has no component foundation yet. This skill gives commands; the owner runs them. Tell the owner what each command will change, start from a clean git state (so `git diff` shows exactly what happened), and ask them to paste the output of the last step.

## Contents
1. Detect what exists
2. New Vite + React project
3. New Next.js project
4. Add to an existing project
5. After init
6. Optional extras (MCP, agent skill, Astryx)
7. Rollback

## 1. Detect what exists

Read `package.json`, `components.json`, the Tailwind setup (`@import "tailwindcss"` in a CSS file means v4; a `tailwind.config.*` means v3 or a v4 compat setup), tsconfig paths, and the framework. Cases:
- Nothing yet: section 2 or 3.
- React project without Tailwind: install Tailwind first (section 2 steps 2 to 4), then section 4.
- Tailwind but no shadcn: section 4.
- `components.json` exists: skip to section 5 and run `info --json`.
- Not React (Vue, Svelte, Astro without React, plain HTML): shadcn needs React. Offer Tailwind-based kits (DaisyUI, Preline) or hand-styled CSS from tokens (`libraries.md`), or an Astro project with a React island for shadcn pieces.

## 2. New Vite + React project

From shadcn/ui's Vite guide (npm forms; swap for pnpm, bun):
1. `npm create vite@latest <app> -- --template react-ts`, then `cd <app>` and make the first commit.
2. `npm install tailwindcss @tailwindcss/vite`, and replace the content of `src/index.css` with `@import "tailwindcss";`
3. Path alias: in both `tsconfig.json` and `tsconfig.app.json` under `compilerOptions` add `"baseUrl": "."` and `"paths": { "@/*": ["./src/*"] }`.
4. `npm install -D @types/node`; in `vite.config.ts` add `tailwindcss()` (from `@tailwindcss/vite`) to `plugins` beside `react()`, and a `resolve.alias` mapping `"@"` to `path.resolve(__dirname, "./src")`.
5. `npx shadcn@latest init`, answering the prompts; or non-interactive: `npx shadcn@latest init --template vite --preset <style or code> --no-monorepo -y` (pass `--preset` or `--base`, or it stops at a prompt).
6. `npx shadcn@latest add button`, then `import { Button } from "@/components/ui/button"`.
Pick the preset by geometry once the look is known (`theming.md` section 5); until then, `vega`.

## 3. New Next.js project

1. `npx shadcn@latest init --name <app> --template next --preset <style or code> --no-monorepo -y` creates the app with Tailwind and shadcn together. (Or `npx create-next-app@latest <app>` first, then `npx shadcn@latest init` inside it.)
2. Server components are the default: anything with state, effects or handlers needs `"use client"`.
3. Dark mode: `npm install next-themes` and wrap the root with a theme provider (`attribute="class"`, `defaultTheme="system"`).

## 4. Add to an existing project

1. Commit or stash current work (the owner does this).
2. Tailwind installed? If not, install per the framework's Tailwind guide.
3. Alias `@/*` configured? Add per step 3 above, matching the project's `src` or root folder.
4. `npx shadcn@latest init`. It writes `components.json`, `lib/utils`, and adds CSS variables to the Tailwind CSS file. Preview what it will do first when the CLI offers a dry run; otherwise review the git diff afterward.
5. Existing global CSS: the CLI appends variables; check that the project's own tokens are not clobbered. If they are, restore from git and map the tokens in `theming.md` instead of keeping two sets.
6. Add only the components the current task needs.

## 5. After init

1. `npx shadcn@latest info --json` and paste the result. This sets `base`, `style`, `iconLibrary`, `tailwindVersion`, `aliases` for every later task.
2. `/ui-build theme` to map the project's tokens, if a DESIGN.md exists; if not, `/visual-design direct`.
3. Add Motion only when motion-design asks for it, with `<MotionConfig reducedMotion="user">` at the root.
4. Record the choice in README Requirements and `docs/decisions.md` (library, base, style, icon set), and add licenses to `CREDITS.md` (shadcn/ui MIT; Tailwind MIT; Lucide ISC).
5. Verify: `npm run dev` starts, a Button renders with the theme, `npm run build` passes.

## 6. Optional extras

The owner decides each:
- **shadcn MCP server:** `npx shadcn@latest mcp init` writes the editor config (`.mcp.json` for Claude Code). Lets the assistant search and view registry items directly.
- **shadcn agent skill:** `npx skills add shadcn/ui`.
- **Registries:** add namespaces to `components.json` only when needed (`shadcn-playbook.md` section 6).
- **Astryx (Meta's React 19 design system, MIT, beta)** as the whole stack instead of shadcn: `npm i -g @astryxdesign/cli`, then `astryx init` in the project. It brings its own CLI (search, templates, component docs) and StyleX styling; only suggest it if the owner chooses it. See `check.md` for its workflow.

## 7. Rollback

Everything `init` and `add` do is files plus dependencies in the repo: `git restore .` and `git clean -fd` on the new files (the owner runs them after reviewing `git status`), then `npm install` to restore the lockfile state.

Official docs: ui.shadcn.com/docs/installation (and `/vite`, `/next`, `/cli`); tailwindcss.com/docs/installation/using-vite; motion.dev/docs/react-accessibility.
