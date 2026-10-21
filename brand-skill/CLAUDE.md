# Brand & Communications Skill Playbook

This playbook builds a **Claude skill that creates and reviews communications material according to a company's brand and Tone of Voice (TOV)**. Colleagues use it for presentations, one-pagers, LinkedIn posts, blog articles, newsletters and press releases. It was distilled from a first build (May 2026) in a B2B fintech. It contains the method, the questionnaire and the templates, but **no content from that company**.

Read this file fully, then follow the three phases strictly in order. **Do not write any skill file before the questionnaire is answered.**

## Who you work with

- The user is a senior marketing & communications lead. Chat with her in **German**. The skill language is decided in the questionnaire (Block 0).
- She knows the brand, but the answers are often spread across documents. Ask her for source files before asking her to type long answers.

## Phase 1 – TOV discovery (questionnaire)

1. Open `tov-questionnaire.md`. Work through it **block by block**: ask one block, wait for the answers, then move on. Never dump all questions at once.
2. Before Block 1, collect the sources listed in Block 0: brand guide, strategy, slogan/vision/mission document, good and bad example texts, website. Read them and **pre-fill answers from the sources**. Then only ask her to confirm, correct or complete them. That saves her the most time.
3. Record every answer in `work/tov-answers.md`, under the same block and question numbers as the questionnaire. Mark each answer:
   - **[bestätigt]**: she said or approved it
   - **[aus Quelle: <Datei>]**: taken from a document and not yet confirmed
   - **[offen]**: not answered yet
4. Example sentences (Block 5) must be real or realistic sentences in the company's own domain. Draft them yourself from the sources and let her approve or rewrite them.
5. Phase 1 is done only when every question marked **(Pflicht)** is [bestätigt] and she has confirmed the summary of Blocks 1–3. Optional fields can stay [open]; the template then gets a "to be specified" note, never an invented value.

## Phase 2 – Visual brand (Part B of the questionnaire)

1. Ask for the **original files**: logo SVGs for every variant, brand colours with hex values, font name and source, graphic elements as SVG, and slide templates (pptx).
2. **Never reconstruct a logo or graphic element from shapes, screenshots or memory.** Embed the original SVG code in `brand.md` exactly as provided. If there is no SVG, write "SVG pending" and tell her.
3. Write down only confirmed hex values and tokens. If intermediate colour scales aren't specified, say so in `brand.md` instead of inventing them.

## Phase 3 – Build, test, package

1. Create `work/<skill-name>/` with:
   - `SKILL.md`, from `templates/SKILL.template.md`
   - `references/tov.md`, from `templates/references/tov.template.md`
   - `references/brand.md`, from `templates/references/brand.template.md`
2. Replace every `{{placeholder}}` with the answer from `work/tov-answers.md`. The `<!-- Q… -->` comments show which question feeds each spot; remove them once filled. Delete optional sections that have no content, and keep no empty headings. The packaging script refuses to package while any `{{` or `<!-- Q` remains.
3. **Keep the skill description sharp.** It decides when the skill triggers. Name the company, the material types, typical phrases ("Does this match our brand?", "Is this compliant?") and file uploads (PowerPoint, PDF, image).
4. **Keep SKILL.md short:** workflow, checklists and non-negotiable rules. Long reference material (full TOV, SVG code, type scale) goes in `references/`.
5. **Test** in a fresh session with the skill installed, running the three tests in `tests.md`. Fix the skill and repeat until all three pass, and show her the results.
6. **Package** with `python scripts/package_skill.py work/<skill-name>`. It validates the frontmatter and writes `YYYYMMDD_<skill-name>.skill` (a zip file). Keep every dated version in the project repo, because a new date means a new version.
7. Tell her how to install it: upload the `.skill` file in claude.ai under the skills settings. For the whole organization, an admin shares it there.

## Rules that proved important

- **Ask first.** Before any work, the skill asks: "Should I check/adjust the design only, the copy only, or both?" It skips the question only if the request already answers it.
- **Three scenarios:** Create (from scratch), Review (file or text uploaded), Revise (review, then rewrite).
- **Review output format:** a fixed structure with ✅ / ❌ / ⚠️ per check item. Each ❌ comes with a concrete rewrite suggestion. End with recommendations.
- **Logo:** inline SVG from `brand.md` only, the correct variant for the background, fixed position (as specified), never recoloured or distorted.
- **PPTX:** complex SVG background graphics render as opaque blocks in LibreOffice and some PowerPoint pipelines, so rasterize them to PNG first (e.g. with `cairosvg`). Logos can stay vector if they render correctly. Test it.
- **Sales exception:** sales material may be more persuasive and address the client more directly. Unsupported superlatives, competitor mentions and false claims stay forbidden.
- **Non-negotiables:**
  - never name competitors, not even in examples
  - only numbers from verified sources
  - no client data without approval
  - plus the company's own off-limits topics (Block 8)
- **Slogan, vision and mission:** quote them verbatim from the authoritative document, in every language. Note the document name and version date in `tov.md`.
- **LinkedIn:** the company post comes with 2–3 comment drafts from named team members. Store each person's role and topics in `tov.md`, and only for people who agreed.
- **Common misunderstandings** about the company (B2B vs. B2C, founding year, legal entities) go in their own section, because they come up again and again.
- **Maintenance:** name an owner and a review cadence (e.g. after every strategy update). Every change produces a new dated `.skill` file.

## Start here

Say (in German) what the playbook will do in three phases, then begin with Block 0 of `tov-questionnaire.md`.
