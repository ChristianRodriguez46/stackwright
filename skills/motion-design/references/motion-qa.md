# Motion QA

Defined here, executed by browser-qa (`/browser-qa motion <url>`). When this skill reviews without a browser it lists these checks as evidence-gaps instead of claiming a pass. Source: the owner's house rules, plus checks from our own scanner.

Run them with Playwright where available and put results in the review report (pass or fail, with the number and a screenshot or file path).

- **Choreography:** record the main flow (`recordVideo`), turn the recording into a contact sheet (reference-study owns the contact-sheet method), and compare it with the motion spec table.
- **Reduced motion:** in a context with `reducedMotion: 'reduce'`, two screenshots taken one second apart match, and no content is missing. Also confirm there is a designed reduced form, not simply a frozen page.
- **Weight parity:** screenshots of each signature effect at Light, Medium and Full, at 375 and 1280 px, tiled side by side. All three should read as the same design.
- **Budgets:** the gzip size of every entry file (`gzip -c <file> | wc -c`) against the design plan (default 30 KB CSS, plus 20 KB JS for Medium).
- **Frame time:** under 4x CPU throttling (DevTools Protocol `Emulation.setCPUThrottlingRate`), a `requestAnimationFrame` probe over 5 s of scrolling reports the share of frames over 20 ms; a `PerformanceObserver` lists long tasks.
- **Layout shift:** a `layout-shift` observer across every skeleton-to-content swap. Target CLS 0.
- **Idle cost:** once the page settles with the hero scrolled away, no animation loop keeps running (check `document.getAnimations()` and a frame counter).
- **No JavaScript:** with JS off, every page shows its Light look with all content visible.
- **Replay and interruption:** trigger each animated control twice quickly and reverse it mid-flight; nothing stacks, sticks or leaves two copies mounted.
- **Leftover hints:** after animations finish, no stray `will-change` or inline transform remains on elements that are done.
- **Offscreen and hidden tab:** background loops pause when scrolled away and when the tab is hidden.
- **Static scan:** `python3 -I scripts/motion-scan.py <path>` for layout-property animation, `transition: all`, missing reduced-motion handling and long durations (candidates only; confirm by reading).
- **Real device:** gestures, scroll-linked scenes and heavy 3D get one pass on a real mid-range phone, reported by the owner if the workspace has none.
