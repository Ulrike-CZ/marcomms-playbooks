# Section design system

<!-- Setup: replace "xx" with the company prefix and fill in the token catalog from the new tokens.css. Source of truth is tokens.css; on disagreement, tokens.css wins. -->

## Ground rules
- **One section = one HTML file = one shortcode.** The plugin wraps each section in `<div class="xx-section-host" style="contain:layout paint;">`. Containment isolates layout and paint, but **not** the cascade. Scoping is up to the section.
- **Two classes on the root:** `xx-section`, which gets the baseline reset, and `xx-<slug>`, which is the section's scope.
- **Tokens are global, components are local.** There is no shared component library. Reuse happens through tokens.

## Baseline reset (comes from tokens.css)
`.xx-section, .xx-section *` resets the following:
- `box-sizing` and the font family
- headings: margin 0, weight 700, letter-spacing -0.02em
- `p` margin
- lists (margin, padding, list-style)
- links (colour inherit, no underline)
- buttons (no background, border or padding, font inherit, pointer)
- `img`/`svg` to `display:block; max-width:100%`
- `em` to normal, `b`/`strong` to 700

### Cascade gotcha
The reset selectors have specificity (0,1,1). A class-only selector `.xx-<slug>__chip` has (0,1,0) and silently loses.

| Approach | Example | Beats the reset? |
|---|---|---|
| Class only | `.xx-<slug>__chip` | ❌ |
| Element + class (**use this**) | `button.xx-<slug>__chip` | ✅ |
| Compound | `.xx-<slug> .xx-<slug>__chip` | ✅ |

> The symptom of getting it wrong: the hover state looks right, the resting state is broken.

## Theme override patterns
The local preview doesn't load the theme, so check the live page.

| Symptom on the live page | Fix |
|---|---|
| Headings too large | `h2.xx-<slug>__title { font: 700 32px/1.2 var(--xx-font-sans) !important; }` |
| Links in the theme colour | `.xx-<slug> a { color: var(--xx-primary) !important; }` |
| Buttons cramped or in the wrong colour | `button.xx-<slug>__cta { padding: … !important; background: … !important; }` |
| Section runs edge to edge | `.xx-<slug>__inner { max-width: <measured>px; margin: 0 auto; }` |
| Wrong font | `font-family: var(--xx-font-sans) !important` |
| Black bullets, indented lists | `.xx-<slug> ul, .xx-<slug> ol { list-style:none !important; padding-left:0 !important; margin:0 !important; } .xx-<slug> li { list-style:none !important; margin:0 !important; }` |
| Dark frame on a button after a click | `button.xx-…:focus, button.xx-…:active { border:0 !important; outline:none !important; }`, but keep a `:focus-visible` ring |
| Unreadable text in a blockquote, plus a left bar | `blockquote.xx-…, blockquote.xx-… p { color:…; border:0; font-style:normal; margin/padding … !important }` |

Use `!important` only where the theme does too, never defensively. Put these rules in a commented `/* Theme overrides */` block before the responsive rules.

## Full-bleed sections and content width
- The background goes on the section root, so it spans the full width. The content sits in `__inner` with `max-width: <measured width>px; margin: 0 auto;`.
- **Measure the content width once on the live page with DevTools**, so section edges line up with native blocks. That value is the standard for all sections.
- Page builder: set the container to "Full Content Width" with 0 padding.

## Standard padding (on `__inner`)

| Type | Desktop | ≤1080px | ≤767px |
|---|---|---|---|
| Hero | 96px 48px | 72px 32px | 48px 20px |
| Other | 80px 48px | 64px 32px | 40px 20px |

## Scoping
```
.xx-<slug>                          root
.xx-<slug>__<element>               element
.xx-<slug>__<element>--<modifier>   variant
.xx-<slug>__<element>.is-<state>    runtime state (JS)
@keyframes xx-<slug>-<name>         namespaced animation
```

## Token catalog
<!-- Fill in from tokens.css. In CSS, always write var(--xx-…), never the hex value. -->
- **Quick pick:** primary, secondary accent, ink (primary text), ink-2 (body), muted, bg-1, bg-2, line, success, radius-xl, radius-pill
- **Scales:** primary 50–800, accent 50–700, neutrals 0–1100
- **Semantic:** success, danger, warning, info, each with a `-soft` variant
- **Dark palette:** dark-1, dark-2, dark-3 and accents on dark
- **Shadows** xs–lg, **radii** xs–3xl plus pill, **motion** ease-standard, ease-out, dur-fast 120ms, dur-med 200ms, dur-slow 320ms
- **Typography:** `--xx-font-sans` (globally enqueued), `--xx-font-mono`. Use `font-variant-numeric: tabular-nums` for statistics.

## Allowed / forbidden CSS

| ✅ Allowed | ❌ Forbidden |
|---|---|
| One `<style>` block as the first child | `:root {}` or assigning `--xx-*` |
| Selectors under `.xx-<slug>` | `@import`, `<link>`, extra fonts |
| `@media` 1080/767, `prefers-reduced-motion`, `(hover: hover)` | Raw brand hex values |
| Namespaced `@keyframes`, `@supports` | `style=""` for layout or colour |
| `!important` in reduced-motion rules and theme overrides | `* {}` or `body {}` resets, unscoped selectors |

One-off literal colours are allowed only inside SVG, such as partner logos.

## Accessibility
- Semantic sectioning. One `<h2>` per section, except the hero, which carries the page's `<h1>`.
- `aria-labelledby` on the root, pointing at the H2's id.
- `aria-label` on icon-only buttons, `aria-hidden` on decorative SVG, `loading="lazy"` on off-screen images.
- Keyboard operable with a visible `:focus-visible`. WCAG AA contrast. No scroll traps, no auto-playing audio.

## Responsive
Test at 1600, 1280, 1080, 767 and 480. On tablet, collapse the grids. On mobile, shrink type by about 30% and stack or arrange stat rows 2×2. Keep monospace at 11 px or more.

## Room for creativity
Everything not prescribed is open: layout, density, interaction and illustration. If the tokens don't cover something, extend them additively.
