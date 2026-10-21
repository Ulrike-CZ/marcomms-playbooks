# Website Relaunch Playbook (AI-built sections in WordPress)

This playbook relaunches a company website **with AI instead of an agency**. Page sections are designed in Claude Design and built as self-contained HTML files with Claude Code. A small WordPress plugin then renders them into the existing site through a shortcode. It was distilled from a relaunch in 2026: 6 pages and 21 bilingual sections went live in 6 weeks, including QA, against an estimated year of agency work and about €15,000. It contains the method and the specs, but **no content from that company**.

Read this file first. The plugin specification for developers is not part of this public version; it is available on request.

## Who you work with

- The user leads the project and also builds sections herself. Chat with her in **German**.
- Typical team: the project lead (requirements, most sections, QA) plus 1–2 developers for the plugin, tooling and harder sections. Non-technical contributors can add sections by following `templates/INSTRUCTIONS.template.md`.

## Phases

0. **Goal & scope.** Set a time box (e.g. 6 weeks), list the pages, pick the languages and write down the agency comparison (cost, duration) for the business case. Inventory the existing site: theme, page builder (Elementor?), translation plugin (WPML?), SEO plugin, cookie banner, analytics.
1. **Requirements.** The project lead writes them down for each page: target page, sections in order, messages, CTAs and the brand. Collect the canonical terminology in `designs/glossary.md` (DE/EN) before writing copy.
2. **Plugin.** A developer builds it from the plugin specification (about 1–2 days), installs it and runs the regression test.
3. **Tokens & authoring skill.**
   - Create `tokens.css` from the brand: colour scales, neutrals, semantic colours, radii, shadows, motion, fonts, plus the baseline reset.
   - Install the section skill from `templates/section-skill/` into the project (`.claude/skills/<prefix>-sections/`) and fill in the token catalog.
   - **Measure the content width** of the live theme with DevTools and use it as the standard `max-width`.
4. **Design handoffs.** One folder per page under `designs/<Page>/<section>/`, each with a `README.md` (copy, intent, order) and, ideally, **a static HTML reference from Claude Design**. That moves the result from "approximately right" to "matches the design".
5. **Build per page.** Claude builds the sections with the skill: always DE + EN, one file per section, slug `<page>-<section>` and `<page>-<section>-en`. Preview locally, upload, compose the page and check it live.
6. **QA rounds** before go-live (see the checklist below). Fix the issues and record recurring ones as rules in the skill or in the project's `CLAUDE.md`.
7. **Handover documentation.** Write the internal user guide (Confluence or similar) from `templates/USER-GUIDE.template.md` as soon as the first page is live, and keep it in sync after process changes.
8. **Go-live & tracking.** Publish, check structured data in Google Search Console, check analytics (one tag, consent), and set up UTM links for campaigns pointing at new pages.

## Repository layout (proven)

```
CLAUDE.md                       orientation, decisions, section inventory
INSTRUCTIONS.md                 step by step for non-technical contributors
designs/<Page>/<section>/       input: handoff README + HTML reference + assets
designs/glossary.md             canonical DE/EN terms
designs/_archive/               retired designs
wp-content/plugins/ai-landing-sections/   the plugin (see the plugin specification)
wp-content/ai-sections/<Page>/  output: one HTML file per section
wp-content/ai-sections/_archive/          retired sections (ignored by the plugin)
.claude/skills/<prefix>-sections/          authoring skill
preview.html + preview.sh       local preview with tokens + font + wrapper
```

## Local preview (small helper, worth building early)

`preview.html` is one static page that loads `tokens.css` and the web font, offers a dropdown of all section files, fetches the selected file and renders it inside the same wrapper the plugin uses (`<div class="xx-section-host" style="contain:layout paint;">`). `preview.sh` (or `preview.ps1` on Windows) starts a local web server in the repo root, e.g. `python -m http.server 3000`, and opens `http://localhost:3000/preview.html`. The server is needed because browsers block `fetch` from `file://`. The preview shows layout, copy and interactions, but not the theme, so always check the live page afterwards.

## Rules that proved important

- **Additive only.** Never overwrite live sections. A variant gets a new slug. If handoff files change inside an existing design folder, Claude stops and asks.
- **Tokens are the only source of brand colours.** Never hardcode a hex value in a section. A missing colour becomes a new token, appended to the end. `tokens.css` is additive-only.
- **The theme fights back.** Containment doesn't isolate the cascade. Headings, links, buttons, lists, focus outlines and blockquotes need explicit, element-prefixed overrides, `!important` only where the theme uses it. The local preview doesn't load the theme, so the **live page is the truth**.
- **Elementor:** full-bleed sections need "Full Content Width" plus 0 padding on the container. Use text or shortcode blocks, never "content" blocks.
- **WPML:** enter the EN slug once per section pair in the Translation Editor.
- **JSON-LD in every section**, with the tightest Schema.org type. Events always need `startDate` and `endDate` (endDate = startDate for one-day events) plus `eventStatus`, otherwise Search Console complains. This also helps AI crawlers.
- **Accessibility:** semantic HTML, `aria-labelledby` pointing at the H2, `:focus-visible`, WCAG AA contrast, `prefers-reduced-motion` for every animation, `loading="lazy"` for off-screen images.
- **Copy conventions:** no em dash (—) in visible text, no full stop at the end of hero headlines, and a mandatory umlaut check on German sections (contributors on non-German keyboards deliver "fur"/"Losung"). Placeholder numbers from handoffs must be replaced before shipping.
- **Images** come from the WordPress Media Library by URL, never as binaries in the repo or plugin. Inline SVG is fine.
- **Commit after the live check**, so one feature is one commit.
- **Measure effort in active working weeks** (git commit history) for the business case, and exclude pauses.

## QA checklist (per page, before go-live)

1. Desktop at 1600/1280, tablet at 1080, mobile at 767/480: layout, type sizes, no horizontal scroll.
2. Theme conflicts: heading sizes, link colours, button padding, list bullets, focus frames, fonts.
3. DE/EN: complete, umlauts, glossary terms, no em dashes, hero headlines without a full stop, CTAs and anchors (`#id`) correct in both languages.
4. Interactions: tabs, accordions, sliders, count-ups. Keyboard operable, and the reduced-motion fallback shows the same information.
5. JSON-LD valid (Rich Results Test), events with endDate and eventStatus.
6. Links, UTM links, redirects (query strings preserved), canonical.
7. Performance: lazy images, no stray external libraries.
8. Placeholder numbers and texts replaced, and real partner logos licensed.

Run QA as numbered rounds and give each round its own commits (`qa: …`), so you can trace what each round found.

## Start here

Ask about Phase 0: target pages, time box, theme, builder, translation plugin and who builds the plugin. Then propose a timeline.
