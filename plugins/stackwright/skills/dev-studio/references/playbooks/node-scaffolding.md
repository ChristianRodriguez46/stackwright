# Node project scaffolding

How dev-studio starts every Node-based project: with the framework's official scaffolder, then building on the real layout instead of a hand-written starter, because generated files change between framework versions and a hand-made copy drifts from what the real tool produces.

Everything here comes from each framework's official docs (links in each section). Re-check an entry against the docs after a framework's major release, and confirm commands on the official site before giving them. An owner's own copy of this file wins where it differs.

**Where the project lives:** ask which folder the project belongs in (or for `pwd` from it) rather than assuming a path. On Windows with WSL2, projects are much faster inside the Linux file system than under `/mnt/c/`. Below, `<app>` is the new project's directory.

## The steps

1. Check the official docs for the create command, the minimum Node version, the prompts and the flag that stops the scaffolder from setting up git.
2. **Terminal session in the owner's project:** run the scaffolder with the owner's permission. **Web or app chat where the owner asked you to build it:** build it in the workspace (with the scaffolder when the workspace can run it), and at delivery mention once that next time they can run the scaffolder themselves and share the folder as a zip to save usage. **The owner wants to save usage or run it themselves:** give the command, the prompts and what to answer, the git command and the doc links, and work from what they share. See `references/working-environments.md`.
3. Work from the actual layout: annotate the tree, map the architecture template onto it, put the contracts in the real folders.

**Check Node first:** `node -v`. Use an even-numbered LTS release; odd-numbered versions are not supported by some frameworks (Nuxt, Astro).

**The git command, after every scaffold:**

```bash
cd <app> && git init && git add -A && git commit -m "Initial scaffold"
```

Some scaffolders set up git themselves (create-next-app, Astro, Nuxt). The commands below turn that off, so this git command makes the only first commit. If git says "nothing to commit", the scaffolder already made one; nothing is wrong.

**npm and flags:** with `npm create ...`, flags go after a `--` (`npm create vite@latest my-app -- --template react`). With `npx ...`, they do not.

## Quick reference

| Framework | Scaffold command | Minimum Node (check the docs) | Dev command and URL |
|---|---|---|---|
| Vite (React) | `npm create vite@latest <app> -- --template react` | 20.19+ or 22.12+ | `npm run dev`, http://localhost:5173 |
| Vite (React + TS) | `npm create vite@latest <app> -- --template react-ts` | same | same |
| Vite (Vue) | `npm create vite@latest <app> -- --template vue` | same | same |
| Vite (Svelte) | `npm create vite@latest <app> -- --template svelte` | same | same |
| Next.js | `npx create-next-app@latest <app> --disable-git` | 20.9+ | `npm run dev`, http://localhost:3000 |
| Nuxt | `npm create nuxt@latest <app> -- --no-gitInit` | 22.x+, even-numbered | `npm run dev -- -o`, http://localhost:3000 |
| SvelteKit | `npx sv@latest create <app>` | same as Vite | `npm run dev`, http://localhost:5173 |
| Astro | `npm create astro@latest <app> -- --no-git` | 22.x+, even-numbered | `npm run dev`, http://localhost:4321 |
| Plain Node | see "Plain Node" | current LTS | whatever `package.json` defines |

## Vite (React, Vue, Svelte, plain JavaScript)

Vite is a build tool and dev server; the template decides which UI library the project starts with.

- **Command:** `npm create vite@latest <app> -- --template <template>`
- **Templates:** `react`, `react-ts`, `react-compiler`, `react-compiler-ts`; `vue`, `vue-ts`; `svelte`, `svelte-ts`; `vanilla`, `vanilla-ts`; also `preact`, `lit`, `solid`, `qwik` (each with `-ts`).
- **Prompts:** with a name and `--template`, few or none. If it offers to install and start now, answer No so the git command runs next.
- **After scaffolding:** `npm install`; `npm run dev`; `npm run build` (into `dist/`); `npm run preview`.
- **Files that matter first:** `index.html` (entry page at the root), `src/main.*` (mounts the app), `src/App.*`, `public/`, `vite.config.*`.
- **Docs:** [Getting started](https://vite.dev/guide/) · [Env and modes](https://vite.dev/guide/env-and-mode) · [Build](https://vite.dev/guide/build) · [Static deploy](https://vite.dev/guide/static-deploy) · [Config](https://vite.dev/config/) · [Troubleshooting](https://vite.dev/guide/troubleshooting)
- **UI library docs:** [React](https://react.dev/learn) · [Vue](https://vuejs.org/guide/introduction.html) · [Svelte](https://svelte.dev/docs/svelte/getting-started)
- **Styling and components:** ui-build owns this (shadcn/ui with Tailwind by default for React; Tailwind with DaisyUI or Preline elsewhere).

## Next.js

A React framework with routing, server rendering and API routes. Server features need a Node server; static hosts only serve a static export.

- **Command:** `npx create-next-app@latest <app> --disable-git`
- **Prompts:** "Use the recommended Next.js defaults?" Yes gives TypeScript, ESLint, Tailwind CSS, App Router, Turbopack, the `@/*` alias and an `AGENTS.md` file. Customize lets you pick JavaScript, Biome or no linter, a `src/` folder, no Tailwind, the React Compiler. Answer No to any optional feedback prompt the owner does not want.
- **Installs dependencies itself.**
- **After scaffolding:** `npm run dev`; `npm run build`; `npm start`; `npm run lint`.
- **Files that matter first:** `app/layout.tsx` (root layout), `app/page.tsx`, `public/`, `next.config.*`, `AGENTS.md`.
- **Docs:** [Installation](https://nextjs.org/docs/app/getting-started/installation) · [create-next-app](https://nextjs.org/docs/app/api-reference/cli/create-next-app) · [Project structure](https://nextjs.org/docs/app/getting-started/project-structure) · [Deploying](https://nextjs.org/docs/app/getting-started/deploying)

## Nuxt

A Vue framework with routing, server rendering and server API routes.

- **Command:** `npm create nuxt@latest <app> -- --no-gitInit` (the old `npx nuxi init` is out of date).
- **Prompts:** template; modules (`--no-modules` skips); package manager.
- **After scaffolding:** `npm run dev -- -o`. On Windows, if reloads are slow, use WSL and try `127.0.0.1:3000`.
- **Files that matter first:** `app/app.vue`, `app/pages/`, `app/components/`, `server/`, `public/`, `nuxt.config.ts`; `.nuxt/` and `.output/` are generated.
- **Docs:** [Installation](https://nuxt.com/docs/getting-started/installation) · [create nuxt](https://nuxt.com/docs/4.x/api/commands/init) · [Directory structure](https://nuxt.com/docs/4.x/directory-structure) · [Deployment](https://nuxt.com/docs/getting-started/deployment)

## SvelteKit

A Svelte framework with routing and server rendering, built on Vite.

- **Command:** `npx sv@latest create <app>`
- **Prompts:** template (`minimal`, `demo`, `library`), type checking (TypeScript or JSDoc), add-ons (ESLint, Prettier, Vitest, Playwright, Tailwind), package manager.
- **Answer up front:** `--template minimal --types ts --no-add-ons --install npm`
- **Files that matter first:** `src/routes/+page.svelte`, `src/routes/+layout.svelte`, `src/app.html`, `static/`, `svelte.config.js`.
- **Deploying needs an adapter:** `adapter-static` for static hosts, `adapter-node` for a Node server.
- **Docs:** [Creating a project](https://svelte.dev/docs/kit/creating-a-project) · [sv create](https://svelte.dev/docs/cli/sv-create) · [Project structure](https://svelte.dev/docs/kit/project-structure) · [Adapters](https://svelte.dev/docs/kit/adapters)

## Astro

A framework for content sites (portfolios, blogs, docs) that ships plain HTML by default.

- **Command:** `npm create astro@latest <app> -- --no-git`
- **Flags:** `--template minimal`, `--yes`, `--skip-houston`, `--add <integration>`.
- **Files that matter first:** `src/pages/`, `src/layouts/`, `src/components/`, `public/`, `astro.config.mjs`.
- **Docs:** [Install](https://docs.astro.build/en/install-and-setup/) · [Project structure](https://docs.astro.build/en/basics/project-structure/) · [CLI](https://docs.astro.build/en/reference/cli-reference/) · [Deploy](https://docs.astro.build/en/guides/deploy/)

## Plain Node (no framework scaffolder)

For a Node server without a generator, such as the `node-web-app-mvc` template:

```bash
mkdir <app> && cd <app> && npm init -y && printf 'node_modules/\n.env\n' > .gitignore
git init && git add -A && git commit -m "Initial scaffold"
```

**Docs:** [npm init](https://docs.npmjs.com/cli/commands/npm-init) · [Node.js API](https://nodejs.org/docs/latest/api/)

## Sharing the result (when the owner ran it)

File list (enough for planning): `cd <app> && git ls-files`

Zip (keeps `.git`): `zip -r <app>.zip <app> -x "<app>/node_modules/*"`

## Adding a new framework

1. Find its official docs (the framework's own site, not blogs or memory) and read the installation and CLI pages for the current version.
2. Note the create command, minimum Node, prompts and answers, the no-git flag, what it installs, the dev command and URL, the files that matter first, and links to getting started, CLI, project structure, deployment and troubleshooting.
3. Use it the same way: command, git command, build on the real layout.
4. Offer to add a section here (or to the owner's copy) with a changelog line.
