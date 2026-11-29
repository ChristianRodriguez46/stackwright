# Skeletons and loading states

Load for `add skeleton`, `add loader`, and when `review` meets a loading state. Source: the plugin's house rules.

Use a skeleton when content comes from the network and usually takes more than about 300 ms. Static content just renders. A spinner or shimmer on something that resolves in under 300 ms reads as a glitch.

## Timing
- Show the skeleton only after about 200 ms, so fast loads never flash it.
- Once shown, keep it for at least about 400 ms, so it does not flicker.
- Cross-fade to the content over `--dur-base`.
- After about 10 s, replace it with a message and a retry action ("Projects are taking longer than usual. Try again").

## Shape
- The skeleton uses the real content's boxes (same grid, `aspect-ratio` on media, real line heights), so the swap causes no layout shift.
- Text bones vary in width (100%, 92%, 60%); headings are shorter and taller than body lines.
- Avatars are circles, buttons are pills, media keeps its aspect ratio.

## Auto skeleton
Mark the real markup as loading and CSS turns its parts into bones, so there is no second skeleton layout to keep in sync. Placeholder text sets the shape of each line.

```html
<article class="card" data-skeleton aria-busy="true" inert>
  <div class="card-media" data-bone></div>
  <h3>Project title</h3>
  <p>Two lines of placeholder text that set the shape of the description.</p>
  <a class="button" href="/projects/example">View project</a>
</article>
```

```css
[data-skeleton][aria-busy="true"] :is(h1, h2, h3, h4, p, li, a, button, [data-bone]) {
  color: transparent;
  background: var(--bone);
  border-color: transparent;
  border-radius: var(--radius-sm);
  box-shadow: none;
  user-select: none;
}
```

Bone colors come from the theme:

```css
--bone: color-mix(in oklch, var(--color-text) 8%, var(--color-surface));
--bone-sheen: color-mix(in oklch, var(--color-text) 16%, var(--color-surface));
```

## Shimmer by weight
- **Light:** a pulse (opacity 1 to 0.6 over about 1.6 s), or static bones. The cheapest option.
- **Medium:** a shimmer: a gradient on a `::after` overlay moved with `transform: translateX()`, which the compositor handles. Animating `background-position` repaints every frame, so avoid it on large areas.
- **Full:** the same shimmer, tinted with the theme's glow at low chroma on dark themes, followed by a staggered reveal of the real content.
- **Reduced motion:** static bones at every weight.

## Accessibility
- While loading, the container has `aria-busy="true"` and `inert`, so placeholder links and buttons cannot be focused or clicked.
- One visually hidden live region says what is loading ("Loading projects..."). Bones are silent.
- When done, remove `inert`, set `aria-busy="false"`, and move focus only if the user asked for this content.

## Images and long tasks
- Reserve space with `width` and `height` or `aspect-ratio`; show a dominant-color or tiny blurred placeholder until the image decodes.
- Long tasks get a determinate progress bar with the real percentage, and copy that sets expectations ("Importing 1,200 rows... this can take a minute").

## AI and streaming states (our own addition)
For a "thinking" or streaming state: a quiet pulse or shimmer on the status line (Light), words fading in as they stream (Medium), nothing that loops once the answer has started, and a static "working" label under reduced motion. Keep it off the answer text itself so reading is never disturbed.
