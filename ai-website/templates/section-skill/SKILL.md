---
name: xx-sections
description: Author page sections for the company website (self-contained HTML files in wp-content/ai-sections/) from a design brief – a design folder, MD, HTML reference or screenshot. Trigger on "build/generate/implement sections". Additive only; do not use it to edit existing live sections without explicit confirmation.
---

<!-- Setup: replace "xx" everywhere (file and folder names, classes, tokens) with the company's short prefix. -->

# Authoring website sections

A section is one HTML file in `wp-content/ai-sections/<Page>/`, rendered by `[ai_landing section="<slug>"]`. One file = one slug = one shortcode. This skill writes the files. Uploading them and composing pages happen later, and the user does both.

## Input: design folder

| File | Role | Required? |
|---|---|---|
| `README.md` | Copy, intent, semantics, order | yes |
| any `*.html` | **Visual source of truth**: layout, spacing, type, colour placement | strongly recommended |
| `block-<name>.md` | Deep-dive for one block | optional |
| `assets/` | Icons, illustrations, screenshots | optional |

When HTML and README disagree, the HTML wins on visuals and the README wins on meaning. The HTML is a spec to translate into scoped classes and tokens, not code to copy.

## Hard rules

1. **Strictly additive.** Never edit, rename or overwrite existing sections. A variant gets a new slug.
2. **Tokens only.** Use `var(--xx-*)` for every brand colour, radius, shadow and duration. Never hardcode a brand hex, never declare `:root`, never assign `--xx-*` in a section. If a colour is missing, propose a new additive token instead of the closest existing one.
3. **One `<style>` block**, as the first child of the section root. Every selector descends from `.xx-<slug>`. No `@import`, no `<link>`, no extra fonts.
4. **No inline `style=""`** for layout, colour or spacing. The exceptions are JS-set values and SVG token references.
5. **Semantic HTML5** and ARIA on non-trivial structures.
6. **`tokens.css` is additive only.** A new token means bumping the plugin version.
7. **No binary assets** in the repo or plugin. Images come from the WordPress Media Library by URL, and inline SVG is fine.
8. **Honour `prefers-reduced-motion`.** The static state must carry the same information.
9. **Out-specify the baseline reset.** For `button`, `a`, `h1–h6`, `p`, `ul`, `img`, `em` and `strong`, use the `element.class` form (see DESIGN_SYSTEM.md).
10. **Reinforce against theme overrides** for headings, links, buttons, lists and focus states (see DESIGN_SYSTEM.md).
11. **JSON-LD in every section**, placed just before `</section>`, with the tightest Schema.org type:

    | Purpose | `@type` |
    |---|---|
    | Hero / company identity | `Organization` (once per page) |
    | Product or feature | `Service` or `SoftwareApplication` |
    | Newsletter | `Service` with `serviceType: "Newsletter"` |
    | FAQ | `FAQPage` |
    | Events | `Event` with `startDate`, `endDate`, `eventStatus` |
    | Other | `WebPage` |

12. **Copy:** no em dash (—) in visible text, no full stop at the end of hero headlines, glossary terms from `designs/glossary.md`, and a mandatory umlaut check on every German section.
13. **Always build DE + EN.** The slug is `<page>-<section>`, and the English file adds `-en`.

## Workflow

### Phase 1 – Plan
1. Identify the input:

   | Situation | Action |
   |---|---|
   | One new folder under `designs/` | Use it |
   | Several new folders | Ask which one |
   | Changes inside an existing design folder | **STOP** and ask, because live content would be overwritten |
   | Nothing new | Ask for a brief |

2. Read `DESIGN_SYSTEM.md`.
3. Enumerate the sections, one file per top-level block.
4. Audit every hex value in the brief:
   - it matches a token: use the token
   - no match, but it has a semantic role or is used repeatedly: propose an additive token
   - one-off use: allow it as an SVG literal only
5. Pick the slugs (`[a-z0-9][a-z0-9-]{1,39}`), unique across all folders.

### Phase 2 – Author
For each section:
1. Copy `TEMPLATE.html` to `wp-content/ai-sections/<Page>/<slug>.html`.
2. Write the markup under `.xx-<slug>`, using BEM-like class names: `.xx-<slug>__element--modifier` and `.is-<state>`.
3. Write the `<style>` block in this order: layout, typography, components, animations, theme overrides, responsive (1080 px, 767 px), reduced motion.
4. Add an optional `<script>` in an IIFE: no globals, no libraries, exit early if the root is missing.
5. Add JSON-LD.
6. Run the checklist below.

### Phase 3 – Report, then stop
List the files written, any tokens added (the plugin zip must be rebuilt) and any decisions to review (placeholder numbers, unclear block boundaries). Do not commit, upload or edit pages. Those steps belong to the user.

## Verification checklist
- [ ] The root has `xx-section` and `xx-<slug>`, the filename equals the slug, and there is no collision
- [ ] Exactly one `<style>` block, and every selector descends from `.xx-<slug>`
- [ ] Reset-affected elements use the `element.class` form
- [ ] Theme overrides are present for visible headings, links, buttons and lists
- [ ] No brand hex in the CSS (grep for the main brand colours)
- [ ] Media queries at 1080 and 767 are present, plus reduced motion if the section is animated
- [ ] JSON-LD is present, valid and has the right type
- [ ] The DE version passes the umlaut check, there are no em dashes, and hero headlines have no full stop
- [ ] The EN file exists and its anchors and CTAs match the DE file
