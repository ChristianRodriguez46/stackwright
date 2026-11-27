# Intensity, weight, tokens and the motion spec

Load for `spec`, for `add` (to confirm the weight), and whenever a token or budget is in question. Source: the plugin's motion house rules.

## Contents
1. Two dials: intensity and weight
2. Rules for weights
3. Motion tokens
4. The motion spec table
5. Product-UI token set (optional, sharper)

## 1. Two dials: intensity and weight

Every design-led area gets two settings, recorded in DESIGN.md (visual-design sets intensity per area; this skill applies it and does not re-decide it).

**Intensity** is a design choice: how much motion and depth an area uses.

| Intensity | Use for | Motion | Depth |
|---|---|---|---|
| Quiet | App screens, forms, dashboards, docs | Only motion that answers a user action (open, expand, confirm) and loading states | Flat surfaces, one shadow scale |
| Expressive | Landing pages, portfolios, product and marketing sites | One signature moment per view, choreographed reveals, pointer effects | Glass, glow, layered parallax, pre-rendered 3D |
| Immersive | Launch, showcase and storytelling pages | Scroll-driven sequences, interactive scenes | Real-time 3D, shaders |

One site can mix them: an Immersive hero, Expressive service sections and a Quiet contact form.

**Weight** (also called the tier) is an engineering choice: how much the same look costs to run. Every signature effect is specified at three weights with the same markup.

| Weight | Ships | Budget (gzip, starting point) | Good for |
|---|---|---|---|
| Light | CSS only, no JavaScript | at most 30 KB of CSS for the whole kit | Professional and business sites where speed and Core Web Vitals come first |
| Medium | Light + one small vanilla ES module with no dependencies | + at most 20 KB of JS | Portfolios, product sites, most marketing pages |
| Full | Medium + heavy modules (WebGL, 3D models, refraction, a timeline library), loaded on demand | Declared per module in the design plan; nothing on pages that don't use them | Showcase pages, one hero scene |

The budgets are starting points. The design plan can change them, and the reviewer checks them. When no weight is given, `add` defaults to Medium for Expressive areas and Light for Quiet ones, and says so.

## 2. Rules for weights

- **Same markup, different files.** A site changes weight by loading a different file or setting `data-<prefix>-weight` on `<html>`. The HTML does not change.
- **Keep the signature.** Each effect names its signature: the part that must survive at every weight (colors, placement, silhouette, the feel of its light). Light keeps the signature still, Medium adds cheap motion, Full adds real-time rendering. A Light version that loses the signature is a bug.
- **Light is the poster for Full.** Full modules render on top of the Light version and fade in once their first frame is ready. Nothing is blank while loading, and a failure leaves the Light look in place.
- **Step down automatically.** Drop to a lower weight when the visitor prefers reduced motion (no movement at all), turns on the site's "Reduce effects" switch, has Save-Data on, the device reports little memory or few cores, WebGL2 is missing, or a frame-time probe finds sustained dropped frames. Save-Data, device memory and core count are Chromium-only hints; when they are missing, do not step down. Never step up past what the page asked for.
- **Pause when unseen.** Nothing animates offscreen or in a hidden tab: IntersectionObserver for elements, `visibilitychange` for the page.
- **Parity check.** For every signature effect, tile Light, Medium and a still frame of Full side by side at 375 and 1280 px. All three should read as the same design (browser-qa `motion` produces the tiles).

## 3. Motion tokens

```css
:root {
  --dur-instant: 90ms;    /* press, toggle */
  --dur-fast: 160ms;      /* hover, focus, small state changes */
  --dur-base: 240ms;      /* open, close, expand */
  --dur-slow: 420ms;      /* section entrances */
  --dur-hero: 900ms;      /* the one signature moment */
  --dur-ambient: 24s;     /* background drift: alive, not busy */

  --ease-out: cubic-bezier(.2, .8, .2, 1);        /* entering */
  --ease-in: cubic-bezier(.4, 0, 1, 1);           /* leaving */
  --ease-in-out: cubic-bezier(.65, 0, .35, 1);    /* moving between places */
  --ease-spring: linear(0, .18 6%, .6 18%, .92 32%, 1.04 44%, 1.02 58%, 1);  /* settles with a small overshoot */

  --distance-sm: 8px;  --distance-md: 24px;  --distance-lg: 64px;
  --stagger: 60ms;
}
```

Tokens are named by purpose, not by number, so a change of feel is one edit. If the project already has motion tokens, map to them instead of adding these. Per area, pick the tokens in the spec and never write raw durations in components. Distance scales with ceremony and shrinks as frequency rises: long travel reads as sluggish.

## 4. The motion spec table

A table in DESIGN.md (or `.studio/design/MOTION.md`), one row per moving element. Fill every column; "Reduced motion" is a designed alternative, not "off".

| Element | Trigger | What moves | Duration / easing | Light | Medium | Full | Reduced motion |
|---|---|---|---|---|---|---|---|

Row rules: name the purpose in the "What moves" cell (feedback, spatial continuity, state change, explanation, or delight); an element with no nameable purpose gets no row. The delight purpose is only for rare or first-run moments. Reduced motion keeps opacity and color cues and drops travel, parallax and loops.

## 5. Product-UI token set (optional, sharper)

For Quiet areas (dashboards, settings, tools) the defaults above are fine. Where interaction feel matters most, these stronger curves read crisper; use them only through the tokens, so the project still has one set:

```css
--ease-out-strong: cubic-bezier(0.23, 1, 0.32, 1);
--ease-in-out-strong: cubic-bezier(0.77, 0, 0.175, 1);
--ease-drawer: cubic-bezier(0.32, 0.72, 0, 1);   /* sheets, about 500ms */
```

Built-in `ease-out` is mild; a stronger curve makes a 200ms motion feel quicker without being shorter. Adapted from Emil Kowalski's skills (MIT).
