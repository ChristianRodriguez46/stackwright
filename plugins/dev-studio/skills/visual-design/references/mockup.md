# Mockup: designing in code

Load in `mockup` mode. Mockups are built in code as one self-contained HTML file published as an artifact: it is free, shows real type, color and motion, and becomes the first version of the build. Owner's DESIGN_STANDARDS §10, plus the hero-first rule.

Contents
1. Two kinds of mockup
2. Rules for every mockup
3. Hero first
4. The switchers (palette, weight, state)
5. Skeleton
6. Publish and check

## 1. Two kinds of mockup

- **App features (Operate):** the mockup is for layout and flow. Keep it plain (the project's tokens, or neutral greys if none), clickable enough to walk the main flow. Polish comes after the function works.
- **Design-led work** (landing pages, portfolios, branded sites): the look is the deliverable, so the mockup carries the direction: real type, the palette, the signature, and the real effects at **Medium** weight, with a Light / Medium / Full switcher, and a palette switcher while the color directions are still open.

## 2. Rules for every mockup

- A visible **"Mockup"** label on every screen (a small fixed tag, readable, not covering content).
- **Fake data only:** invented names, `example.com` emails, `555-01xx` phones; samples look like samples. Never invented proof presented as real (FL-8): use marked slots.
- **States:** empty, filled, loading (skeletons), success and error, and each role's view, including what a denied role sees.
- **Widths:** every key screen at mobile (375) and desktop (1280); nothing breaks at 320.
- **The floor holds** in the mockup too: contrast by script, visible focus, Lucide (or the project's library) icons inlined as SVG, no emojis, tokens as CSS variables, reduced motion honored.
- **Content from PRODUCT.md and the fact sheet;** copy follows the voice card and the UX patterns (`copy.md`).
- **Self-contained:** one HTML file, CSS and JS inline, no external requests except fonts where the artifact allows them. If web fonts cannot load, name the intended faces on the page and fall back to local ones; never embed a font file whose license forbids it.
- **Licenses:** any image, icon set or font in the mockup is stated with its license (SKILL.md, Licenses).

## 3. Hero first

For Persuade and Experience pages, and for `redesign full`:
1. Build the nav and the first screen only.
2. Run the hero review in a fresh context (`critique.md` §7) on shots at 1280 x 800, 1440 x 900 and 375 x 812 (browser-qa `shots`, or the owner's screenshots of the artifact).
3. Act on `ship` or `fix`; one fix round, then build the rest of the page.
4. The finish review (`critique.md` §8) runs on the whole mockup before it is called done.

## 4. The switchers

All three are plain buttons in one small fixed panel (`aria-pressed`, keyboard reachable, labeled), set attributes on `<html>`, and change only CSS variables or which modules run. Markup never forks per option.

- **Palette** (`data-palette`): one block of role tokens per direction. Remove the switcher once a direction is picked.
- **Weight** (`data-weight="light|medium|full"`): the weights and their effects come from motion-design's spec. Light is CSS only and is also what reduced motion and no-JS get; Medium adds the small module; Full loads heavy modules on demand. Without a motion spec, build Light only, show the switcher with Medium and Full disabled and a one-line note pointing to `/motion-design spec`.
- **State** (`data-state="filled|empty|loading|error|success"`) on the region that has states, or show the states side by side in a "States" section.

## 5. Skeleton

```html
<!DOCTYPE html>
<html lang="en" data-palette="harbour" data-weight="medium" data-state="filled">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Mockup: <project></title>
<style>
  :root { --font-display: "<face>", Georgia, serif; --font-body: "<face>", system-ui, sans-serif;
          --space-4: 16px; --radius-md: 10px; }
  [data-palette="harbour"] { --color-bg:#f6f3ec; --color-text:#13263a; --color-accent:#13263a;
                             --color-accent-contrast:#f6f3ec; --color-spark:#e8893a; --color-focus:#1d5fd1; }
  [data-palette="ember"]   { /* the second direction's roles */ }
  body { background: var(--color-bg); color: var(--color-text); font-family: var(--font-body); }
  :focus-visible { outline: 2px solid var(--color-focus); outline-offset: 2px; }
  .mockup-tag { position: fixed; inset: auto auto 12px 12px; font: 600 13px/1 var(--font-body); }
  [data-state]:not([data-state="loading"]) .when-loading,
  [data-state]:not([data-state="empty"]) .when-empty { display: none; }   /* one rule per state */
  @media (prefers-reduced-motion: reduce) { * { animation: none !important; transition: none !important; } }
</style></head>
<body>
  <p class="mockup-tag">Mockup</p>
  <div class="switcher" role="group" aria-label="Mockup controls">
    <button type="button" data-set="palette" data-value="harbour" aria-pressed="true">Harbour</button>
    <button type="button" data-set="palette" data-value="ember" aria-pressed="false">Ember</button>
    <button type="button" data-set="weight" data-value="light" aria-pressed="false">Light</button>
    <button type="button" data-set="weight" data-value="medium" aria-pressed="true">Medium</button>
  </div>
  <main><!-- hero first; sections after the hero review --></main>
<script>
  document.querySelector('.switcher').addEventListener('click', (e) => {
    const b = e.target.closest('button[data-set]'); if (!b) return;
    document.documentElement.dataset[b.dataset.set] = b.dataset.value;
    b.parentElement.querySelectorAll(`[data-set="${b.dataset.set}"]`)
      .forEach((x) => x.setAttribute('aria-pressed', String(x === b)));
  });
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) document.documentElement.dataset.weight = 'light';
</script>
</body></html>
```
(The blanket reduced-motion rule is a mockup shortcut; the real build uses the designed reduced-motion version of each effect from motion-design.)

## 6. Publish and check

1. Run the contrast script on every palette in the mockup (`--palettes`) and fix failing text pairs.
2. Run `python3 <skill>/scripts/tells-scan.py <mockup.html>` and act on Floor hits.
3. Publish with the session's artifact tool (read its guide before the first publish in a session); without one, save `.studio/design/mockup.html` and give the path. Title it "Mockup: <project>".
4. Ask browser-qa for shots at 375 and 1280 (or the owner looks), then the finish review.
5. Present in one message: 5 to 8 lines of summary, the link, the decisions with a recommendation, open assumptions with defaults, 3 to 5 possible improvements with trade-offs, and "Is this the idea?". Iterate until agreed.
6. After agreement: the handoff spec for ui-build (`tokens-and-design-md.md` §6) when someone else builds it.
