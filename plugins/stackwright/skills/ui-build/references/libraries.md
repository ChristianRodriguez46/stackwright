# Libraries

The owner's React UI library list, the default path, when to style by hand, and notes on animated-component sources. The list comes from Orbit's article "60+ Best Free React UI Libraries & Component Kits for 2025" (December 2025) and has 57 entries. Setup steps come from each library's official docs. The shadcn + Vite steps live in `setup.md` too; they are kept here in full so nothing from the owner's doc is lost.

## Contents
1. Default path and alternatives
2. When to style by hand
3. Practical checks when adding a library
4. Animated-component sources: React Bits, Magic UI, Aceternity (picks and licenses)
5. shadcn/ui with Vite (official steps)
6. The full list (57 entries)

## 1. Default path and alternatives

Most of the time libraries are faster and easier than hand-written CSS, so they are the default. Most are for React (Vite + React, Next.js). The Tailwind-based ones (Tailwind CSS, DaisyUI, Preline) also work with Vue, Svelte, Astro and plain HTML.

**For React projects, style with these libraries by default.** The default follows the article's recommended path:

1. **shadcn/ui + Tailwind CSS** as the foundation, with Lucide icons.
2. **Magic UI or Aceternity UI** for animated sections such as heroes and cards (installation only; the effects themselves are motion-design's job).
3. **Motion** for custom animations (motion-design).
4. **Specialty libraries and blocks as needed:** file upload, carousels, dashboard cards, AI chat UI, 3D and so on.

**Other choices, when they fit the project better:**

| Choice | Libraries | Good for |
|---|---|---|
| Full styled library | HeroUI, Chakra UI, Ant Design | A complete, consistent look with little setup. Ant Design suits admin dashboards |
| Tailwind class kits | DaisyUI, Preline | Add class names, get components. Work outside React too |
| Headless components | Base UI, Headless UI, Radix Primitives | Fully custom designs with keyboard and focus behavior handled |
| Ready-made page sections | Animata, Pace UI, Blocks.so, ReUI Blocks, Kokonut UI | Landing pages, sidebars, dashboards, forms |
| Meta's design system | Astryx (`@astryxdesign/*`, MIT, beta) | Only if the owner chooses it as the stack; see `check.md` "Stack options" |

Base UI is now the default primitive layer in new shadcn projects (since July 2026); Radix is still supported. Check the project's `base` field before copying any snippet.

## 2. When to style by hand

Don't over-rely on the libraries. Custom CSS is better for:
- the design's signature element
- a look no library offers
- game, canvas or other drawn UI
- a page so small that a library would weigh more than the page
- a library component that fights the design

The design plan (DESIGN.md) notes which areas use a library and which are custom. Both share the same tokens (Tailwind theme or CSS variables), so the result reads as one design.

## 3. Practical checks when adding a library

- **Free or paid:** confirm the part wanted is free (a few entries below are paid or partly paid), and check the license.
- **Record it:** list it under Requirements in the README, note the choice in `docs/decisions.md`, and add it to `CREDITS.md` if its license asks for attribution.
- **Reduced motion:** wrap the app in `<MotionConfig reducedMotion="user">` when Motion is used. Motion then turns off transform and layout animations automatically for people who set reduced motion on their device.
- **Official docs:** link each library's docs in the project so the owner can look things up.
- **Read what you add:** registry and copy-paste components are third-party source in the owner's repo. Read the files, check dependencies, fix imports to the project's aliases and icon library (`shadcn-playbook.md` section 8).

## 4. Animated-component sources: picks and licenses

These supply animated sections. ui-build installs and wires them; whether to use an effect, at what intensity and weight, is motion-design's call. Check DESIGN.md's intensity before adding any.

| Source | Install | License and limits |
|---|---|---|
| **React Bits** (215+ components; Text Animations, Animations, Components, Micro, Backgrounds) | shadcn registry: `npx shadcn@latest add @react-bits/<Name>-<JS or TS>-<CSS or TW>`, for example `@react-bits/SplitText-TS-TW`. Registry namespace in `components.json`: `"@react-bits": "https://reactbits.dev/r/{name}.json"` | MIT plus Commons Clause. Allowed: inside the owner's own app or site, including client work, with the notice kept; log it in `CREDITS.md`. Not allowed: reselling, bundling or porting the components, or putting them in a library the owner publishes (write original code there). This skill contains no React Bits source |
| **Magic UI** (50+ free) | `npx shadcn@latest add @magicui/<name>` | Check the license on its site before client use; record it |
| **Aceternity UI** | its docs give per-component install; some items are paid | Check which parts are free; record the license |

React Bits pick-list by job (names only):
- Text: SplitText (depends on GSAP, see motion-design for GSAP terms), BlurText, DecryptedText, ScrollReveal, CountUp.
- Backgrounds: Aurora (raw WebGL, no library), Silk, Particles, DotGrid, LiquidEther.
- Interactive: ClickSpark, Magnet, GlareHover, SpotlightCard, Dock, CardSwap.
- Micro: HoldButton, SpringCheck, SquishSwitch, SwipeToast.

Cautions that apply to the whole catalogue: components pull their own dependency stacks (GSAP, Motion, OGL, Three.js), several animate blur or canvas on whole sections, which costs on phones, and reduced-motion is often checked once at start rather than reacting to a live change. Many are showcase-first and easy to turn into the template tells that visual-design refuses (fade-up on everything, neon glows). Per-character split text can read badly in a screen reader: keep one accessible label on the parent. Check each added component for the cleanup of observers, animation frames and WebGL contexts, and that it pauses offscreen.

## 5. shadcn/ui with Vite (official steps)

From shadcn/ui's Vite guide. The guide uses pnpm; these are the npm equivalents.

1. **Scaffold a React + TypeScript project** with Vite's official scaffolder and its `react-ts` template (see `dev-studio`'s node-scaffolding playbook), then make the first git commit.
2. **Add Tailwind:** install the `tailwindcss` and `@tailwindcss/vite` packages, then replace everything in `src/index.css` with `@import "tailwindcss";`
3. **Add the `@` import alias.** In both `tsconfig.json` and `tsconfig.app.json`, under `compilerOptions`, set the base URL to the project root and map the `@` prefix to the `src` folder, exactly as the shadcn/ui Vite guide below shows.
4. **Configure Vite.** Add the Node type definitions as a dev dependency. In `vite.config.ts`, add `tailwindcss()` (from `@tailwindcss/vite`) to `plugins` next to `react()`, and add a `resolve.alias` entry that maps `@` to the `src` folder, as the same guide shows.
5. **Initialize shadcn/ui** with the shadcn CLI's `init` command, and answer its prompts.
6. **Add a component and use it:** `npx shadcn@latest add button`, then `import { Button } from "@/components/ui/button"`.

Official docs:
- [shadcn/ui installation](https://ui.shadcn.com/docs/installation)
- [shadcn/ui with Vite](https://ui.shadcn.com/docs/installation/vite)
- [shadcn/ui with Next.js](https://ui.shadcn.com/docs/installation/next)
- [shadcn CLI](https://ui.shadcn.com/docs/cli)
- [Tailwind CSS with Vite](https://tailwindcss.com/docs/installation/using-vite)
- [Motion accessibility](https://motion.dev/docs/react-accessibility)

## 6. The full list

Descriptions are the article's, shortened. Links go where the article links. The notes column is the plugin's own.

### The essentials

| Library | What it is | Notes |
|---|---|---|
| [shadcn/ui](https://ui.shadcn.com/docs/installation) | Copy-paste components the project owns, built on Base UI or Radix + Tailwind | The article's foundation pick |
| [Radix UI](https://www.radix-ui.com/themes/docs/overview/getting-started) | Unstyled, accessible primitives that power shadcn | The link opens Radix *Themes* (the styled layer); the unstyled part is Radix Primitives |
| [Tailwind CSS](https://tailwindcss.com/docs/installation/using-vite) | Utility-first CSS | Required by shadcn/ui, DaisyUI, Preline and most kits below |
| [Lucide Icons](https://lucide.dev/packages) | 1000+ consistent icons; a fork of Feather | Packages per framework |

### Animation

| Library | What it is | Notes |
|---|---|---|
| [Motion](https://motion.dev/docs/react) | Declarative React animation library (formerly Framer Motion) | Use `MotionConfig reducedMotion="user"` |
| [Motion Primitives](https://motion-primitives.com/docs) | Copy-paste animations built with Motion | |
| [Animate UI](https://animate-ui.com/docs/icons) | Pre-built animated icons and components | |

### shadcn ecosystem

| Library | What it is | Notes |
|---|---|---|
| [Magic UI](https://magicui.design/docs) | 50+ free animated components (React, TypeScript, Tailwind, Motion) | The article's animation pick |
| [Aceternity UI](https://ui.aceternity.com/components) | Animated components: hero sections and card effects | The article's animation pick |
| [shadcn Examples](https://shadcnexamples.com/) | Real-world examples, templates, inspiration | |
| [21st.dev (shadcn.io)](https://www.shadcn.io/components) | Extended shadcn component library | The link goes to shadcn.io, a different site from 21st.dev |
| [shadcn Templates](https://www.shadcn.io/template/serafimcloud-21st) | Premium templates built with shadcn | The article calls them premium; check pricing |
| [shadcn Studio](https://shadcnstudio.com/#pricing) | Visual builder for shadcn components | The link opens its pricing; check what's free |
| [Shadway](https://shadway.online/) | More shadcn variants and templates | |
| [shadcn UI Kit](https://shadcnuikit.com/components) | Pre-built component compositions | |

### Full component libraries (the article's "premium-quality free")

| Library | What it is | Notes |
|---|---|---|
| [HeroUI](https://www.heroui.com/docs/guide/introduction) | Modern styled library; see [Scroll Shadow](https://www.heroui.com/docs/components/scroll-shadow) | Styled |
| [Base UI](https://base-ui.com/react/overview/quick-start) | Unstyled components from the MUI team | Headless |
| [Headless UI](https://headlessui.com/react/menu) | Unstyled, accessible components from Tailwind Labs | Headless |
| [Chakra UI](https://chakra-ui.com/docs/components/hover-card) | Modular, accessible, good defaults | Styled |
| [Ant Design](https://ant.design/components/drawer?theme=dark) | Enterprise-grade, very large library | Styled; suits admin dashboards |
| [DaisyUI](https://daisyui.com/components/carousel/) | Tailwind component classes | Needs Tailwind |
| [Preline](https://preline.co/docs/index.html) | Open-source Tailwind components | Needs Tailwind |

### Specialty

| Library | What it is | Notes |
|---|---|---|
| [Vercel AI SDK Elements](https://ai-sdk.dev/elements/overview) | Components for AI interfaces: chat, streaming responses | |
| [COBE](https://cobe.vercel.app/) | 5 kB WebGL globe | |
| [Three.js](https://threejs.org/) | The 3D library for the web | Not React-specific |
| [Shaders by Paper](https://shaders.paper.design/) | WebGL shaders | |
| [Eldora UI](https://www.eldoraui.site/docs/components/terminal) | Terminal components for React | |
| [Vyoma UI](https://www.vyomaui.design/ai-components/magical-chat-input) | AI-focused components: chat inputs, response bubbles | |

### Blocks and page sections

| Library | What it is |
|---|---|
| [Animata](https://animata.design/docs/hero/hero-section) | Animated hero sections and page blocks |
| [Blocks.so](https://blocks.so/sidebar) | Navigation components and sidebars |
| [ReUI Blocks](https://reui.io/blocks/cards/statistic-cards) | Dashboard cards and data-viz blocks |
| [Pace UI](https://ui.paceui.com/docs/blocks/hero) | Landing-page blocks and hero sections |
| [Kokonut UI](https://kokonutui.com/docs/components/file-upload) | File upload, drag and drop, forms |

### Emerging

| Library | What it is |
|---|---|
| [Cult UI](https://www.cult-ui.com/docs/components/texture-overlay) | Texture overlays and visual effects |
| [Neobrutalism.dev](https://www.neobrutalism.dev/docs/button) | Bold, chunky neobrutalist components |
| [8bitcn](https://www.8bitcn.com/) | Retro 8-bit style components |
| [Solace UI](https://www.solaceui.com/) | Calm, minimal components |
| [Fancy Components](https://www.fancycomponents.dev/docs/introduction) | Unique, creative components |
| [Hexa UI](https://www.hextaui.com/docs/ui/components/video-player) | Video players, [radio groups](https://www.hextaui.com/components/radio-group), media |
| [Smooth UI](https://smoothui.dev/doc/components/image-metadata-preview) | Image metadata preview, file handling |
| [Dice UI](https://www.diceui.com/docs/components/masonry) | Masonry layouts and grids |
| [Scroll X UI](https://www.scrollxui.dev/docs/components) | Scroll-based animations |
| [Bundui](https://bundui.io/components/animated-gradient-border) | Animated borders and gradients |
| [Lightswind](https://lightswind.com/components/chain-carousel) | Carousels and sliders |
| [Simply UI](https://www.simplyui.io/components/shimmer-button) | Shimmer buttons, loading states |
| [Kibo UI](https://www.kibo-ui.com/components/dropzone) | Dropzone, file upload |
| [Sera UI](https://seraui.com/docs/svg-icons) | SVG icons |
| [Align UI](https://alignui.com/) | Clean, aligned components |
| [Coss UI](https://coss.com/ui/docs/components/dialog) | Dialog and modal components |
| [Square by LN](https://square.lndev.me/) | Minimal, square-based design |

### Design tools

| Tool | What it is | Notes |
|---|---|---|
| [Gradienty](https://gradienty.codes/) | Copy-paste CSS gradients | |
| [Border Radius Playground](https://design.dev/tools/border-radius-playground/) | Visualize complex border-radius | |
| [Red Ketchup Icon Converter](https://redketchup.io/icon-converter) | Convert images to favicons and app icons | |
| [Lordicon](https://lordicon.com/icons/system/regular/121-bulb) | Animated icons (Lottie, GIF, JSON) | Check the license for free icons |
| [Nucleo App](https://nucleoapp.com/app/) | Icon manager and organizer | Check pricing |

### Enterprise and dashboards

| Library | What it is | Notes |
|---|---|---|
| [Ionic Framework](https://ionicframework.com/docs/api/action-sheet) | Cross-platform mobile and web UI | Pairs with Capacitor for app stores |
| [Keen Themes](https://keenthemes.com/#products) | Admin dashboard templates | The link opens their products; check pricing |

## Notes added by ui-build

- The article's descriptions are shortened; links go where the article links. Re-check pricing and licenses at the source before recommending a paid or partly paid entry.
- Registries beyond `@shadcn` need an explicit choice. Never guess a registry; ask which one (`shadcn-playbook.md` section 6).
- A pick is recorded in `docs/decisions.md` with the reason and the by-hand alternative.
