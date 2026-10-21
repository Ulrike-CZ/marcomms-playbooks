# {{Company}} Website – User Guide & Handover Documentation

<!--
Template for the internal user guide / handover page (e.g. in Confluence or Notion).
Replace {{placeholders}}, "xx" (section prefix) and the example slugs. Keep it in sync with
the repo's CLAUDE.md and the section skill. Those stay the source of truth for the rules.
-->

This page is the complete handover documentation for the {{Company}} website project. It covers architecture, day-to-day workflows, deployment, and everything a successor needs to run the project independently.

# What is this project?

The {{Company}} website is a WordPress site. Its technical core is a **small custom WordPress plugin** that renders individual, visually rich sections as standalone HTML files, without touching theme code or PHP.

New sections are generated with **Claude Code** from Claude Design handoffs. Claude knows the design system and produces ready-to-use HTML files, which are then uploaded to WordPress.

### What's included
- WordPress plugin `ai-landing-sections`
- {{n}} live sections, each in DE + EN ({{2n}} HTML files, as of {{date}}), organised in page folders: {{Page folders}}
- Design token system (colours, radii, shadows, motion)
- Claude Code skill for AI-assisted section authoring
- Git repository as the versioning source

### What's not included
- {{No page builder / page builder X is used for: …}}
- No headless setup
- No database for section metadata
- No automatic preview or staging environment (only the local preview)

# Access & prerequisites

| System | Purpose | Access via |
|---|---|---|
| WordPress wp-admin | Upload sections, edit pages | {{domain}}/wp-admin |
| Git repository | Source code, version control | {{repo URL}} |
| Claude Code | Generate new sections | CLI or IDE extension |
| SFTP / hosting | Direct file access (optional) | Hosting provider credentials |

# Architecture in one minute

Two completely independent parts:

## 1. The WordPress plugin
Located at `wp-content/plugins/ai-landing-sections/`. It does exactly five things:
1. Scans `wp-content/ai-sections/` recursively for `*.html`. The filename without `.html` is the slug, and folders starting with `_` (e.g. `_archive/`) are skipped.
2. Renders `[ai_landing section="<slug>"]` by reading that file.
3. Wraps each section in isolation, so one broken file never breaks the others.
4. Loads `tokens.css` and the web font only on pages that use the shortcode.
5. Provides **Settings → AI Landing Sections** in wp-admin for uploading, editing and deleting sections.

## 2. The Claude Code skill
Located at `.claude/skills/xx-sections/`. It tells Claude which design tokens exist, how CSS scoping works, how to apply HTML5 semantics and accessibility, and what a new section must look like.

**Key insight:** plugin and skill share no code. The plugin is a pure renderer, and all design knowledge lives in the skill. A new section never requires a plugin change.

# Workflow: creating a new section

## Step 1 – Design handoff (Claude Design)
Once the design is final and approved, hand it off to Claude Code from Claude Design (e.g. "Handoff version X to Claude"). Each handoff goes into `designs/<Page>/<section>/`. Cross-page widgets sit directly under `designs/`. A handoff contains:
- `README.md`: semantics, components, responsive behaviour
- `*.html`: the visual prototype. It may contain review chrome, so it is a spec and not production code.
- optionally `assets/`

## Step 2 – Ask Claude Code to build it
In the project directory: `Generate/Implement the <feature> section`. The skill activates, and Claude:
1. reads the design spec
2. checks the existing tokens
3. picks a slug `<page>-<section>`
4. writes `wp-content/ai-sections/<Page>/<slug>.html`
5. lists any new tokens

**Always get two files:** `<slug>.html` (DE) and `<slug>-en.html` (EN). Upload both. Only the DE shortcode goes on pages. The plugin serves the EN file on English pages through WPML (Step 5).

**Never overwrite.** Variants get a new slug. An existing slug is replaced only through Edit, or by deleting and re-uploading.

## Step 3 – Upload to WordPress
1. wp-admin → **Settings → AI Landing Sections**
2. Upload both files (DE + EN), singly or in bulk
3. Done. A plugin update is needed only if Claude says the plugin or `tokens.css` changed.

**Updating an existing section:** click **Edit**, paste the complete new HTML and click **Save**. The cache invalidates automatically.

## Step 4 – Add it to a page
1. Open the **German** page in the editor.
2. Add a **text block** (never a "content" block, which breaks the design) and paste `[ai_landing section="<slug>"]`. Always use the DE slug, never `-en`.
3. Set the row to **full width** and all four custom padding values to **0**.
4. Mix freely with native blocks and forms.
5. Publish.

## Step 5 – Register the EN slug in WPML (once per slug)
After uploading, open any page that uses the shortcode once. The plugin then registers the DE slug as the string `section:<slug>`.
1. wp-admin → **WPML → Translations → Strings** (formerly "String Translation")
2. Filter by the domain **AI Landing Sections**
3. Find `section:<slug>`. Only DE slugs are listed.
4. Click the **pencil icon** in the EN column. Not the globe icon, which starts automatic translation. Enter the EN filename without `.html`, e.g. `<slug>-en`. A typo silently falls back to DE.
5. Save with status **complete**, because WPML ignores incomplete translations.
6. Wait a few minutes or clear the page cache. The EN page may briefly still show DE.

## Step 6 – QA checklist before you ship
Every item has caused a silent failure at least once.
- [ ] Both files uploaded (DE `<slug>.html`, EN `<slug>-en.html`)
- [ ] EN slug registered in WPML and saved as **complete**
- [ ] Shortcode on the **correct page** in a **text block**, page URL double-checked
- [ ] Row set to full width with 0 padding
- [ ] Shortcode slug copied from the admin table, not typed
- [ ] **Site cache cleared** after the upload (caching plugin → clear all)
- [ ] DE visual check: renders, widths correct, nothing overlaps
- [ ] EN visual check: same
- [ ] Mobile check DE + EN (≤ 480 px)
- [ ] No fallback comment in the page source (search for `ai_landing:`)
- [ ] No JavaScript errors in the console
- [ ] Interactive elements work in DE and EN (tabs, sliders, animations)
- [ ] Final changes committed, pushed and merged to `main`

**Most common mistake:** pasting new HTML into the Edit box of the wrong section, or adding the shortcode to the wrong page. Check the slug and the page URL before saving.

# Deployment: what requires what?

| Change | What to do | Plugin update? |
|---|---|---|
| New or updated HTML section | Upload via wp-admin (or SFTP) | No |
| Plugin PHP code changed | Rebuild the zip, then Plugins → Upload → Replace → Activate | Yes |
| New tokens in `tokens.css` | Same as above | Yes |

Rebuild the zip with Claude Code ("Rebuild the plugin ZIP"), or manually:
`cd wp-content/plugins && zip -r ../../ai-landing-sections.zip ai-landing-sections -x '*.DS_Store'`
The zip must contain the plugin **folder**, not loose files. If WordPress can't replace the plugin, delete the plugin folder via SFTP and upload again. Sections are not affected.

# Design system – key rules (summary)
The full rules live in `.claude/skills/xx-sections/DESIGN_SYSTEM.md`.
- **Colours** only through CSS variables (`var(--xx-…)`), never hex values.
- **Font:** {{font}} through `var(--xx-font-sans)`. Headlines usually use `clamp()`, and figures use `tabular-nums`.
- **Spacing:** hero 96px, other sections 80px (tablet 72/64, mobile 48/40). Horizontal 48 → 32 → 20px. Content max-width {{measured width}}px.
- **Scoping:** one `<style>` per section, and every selector under `.xx-<slug>`. No global selectors.
- **Breakpoints** 1080 and 767px. Test at 1600 / 1280 / 1080 / 767 / 480.
- `prefers-reduced-motion` fallback, semantic HTML5, ARIA, JSON-LD in every section.

# Key files

| File | Purpose |
|---|---|
| `CLAUDE.md` | Orientation, decisions, plugin spec, section inventory |
| `README.md` | Overview, deployment, repo structure |
| `designs/glossary.md` | Canonical DE/EN terminology |
| `.claude/skills/xx-sections/SKILL.md` | Authoring workflow |
| `.claude/skills/xx-sections/DESIGN_SYSTEM.md` | Tokens, scoping, cascade gotchas, theme overrides |
| `.claude/skills/xx-sections/TEMPLATE.html` | Starting template |
| `wp-content/plugins/ai-landing-sections/…` | Plugin (runtime, admin, WPML config, `tokens.css`) |
| `wp-content/ai-sections/<Page>/*.html` | Live section files |

# Architecture decisions (background)
Don't change these without discussion. See `CLAUDE.md` → Decisions:
- custom shortcode plugin
- filesystem as the registry
- the plugin doesn't enforce design rules
- hybrid assets
- variants get new slugs
- `tokens.css` is additive-only
- slug convention `<page>-<section>[-en]`

# Quick reference: common tasks

**Update a section:** Settings → AI Landing Sections → **Edit** → paste the new HTML → **Save**. The cache invalidates automatically. Alternatively, edit the file via SFTP, which takes effect on the next request.

**Delete a section:** Settings → AI Landing Sections → **Delete** → confirm. Pages still using the slug show an HTML comment instead.

**Bulk upload:** Settings → AI Landing Sections → Bulk upload → select files. Each file is reported as saved or skipped with a reason. Existing slugs are never overwritten.

**After any plugin code change**, run the regression test from the plugin specification.
