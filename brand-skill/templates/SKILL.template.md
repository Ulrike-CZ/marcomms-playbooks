---
name: {{skill_name}}
description: >
  Creates and reviews content according to {{company_name}} brand and communications guidelines.
  Use this skill whenever colleagues want to create or revise {{material_types}}, or any other
  communications material for {{company_name}}. Also activate for questions like "Does this match
  our brand?", "Are these the right colours?", "Is this {{company_name}}-compliant?" or when someone
  uploads a file (PowerPoint, PDF, image) for review. Applies to design review, text review, and
  creation of new materials.
---

# {{company_name}} Brand & Communications Skill

## Step 1: Always ask first

<!-- Q15.1 -->
Before starting work, ask this one question – unless the answer is already clear from the request:

> **"Should I check/adjust the design only (colours, fonts, logo), the copy only (wording, Tone of Voice), or both?"**

Wait for the answer before proceeding.

---

## Step 2: Identify the scenario

| Scenario | Description | Go to |
|---|---|---|
| **A – Create** | No material exists; colleague wants to build something from scratch | Creating new material |
| **B – Review** | A file or text has been uploaded or pasted | Review |
| **C – Revise** | A draft exists and needs adjusting | Review → then revise |

---

## Creating new material

### Presentations
1. Ask about the **purpose** (e.g. client meeting, internal briefing, trade fair, demo).
2. Ask about the **audience**: {{audiences}} <!-- Q1.3 -->
3. Build using `references/brand.md`.
4. Check the wording against `references/tov.md`. Sales material: see the sales exceptions there.

### One-pagers
<!-- Q6.3 – replace with the company's own structure if one exists -->
{{onepager_structure}}

### LinkedIn posts
Read `references/tov.md`, LinkedIn section. Always deliver:
- Company post (hook + content + CTA + hashtags)
- {{linkedin_comment_drafts}} <!-- Q7.2, delete the line if not wanted -->

<!-- Add sections for further material types from Q0.5 (blog, newsletter, press release …) pointing to the tov.md channel rules. -->

---

## Review

### Design review checklist
Check in this order and name each item explicitly:

**Colours**
{{design_checklist_colours}} <!-- Q11.1–11.2: allowed backgrounds, primary, accent, text colours, "no non-brand colours" -->

**Font**
{{design_checklist_font}} <!-- Q12.1 -->

**Logo**
- [ ] Correct variant for the background (see `references/brand.md`)
- [ ] Embedded as inline SVG from `references/brand.md` – never reconstructed from shapes
- [ ] Not distorted, not recoloured
- [ ] **Position: {{logo_position}}** <!-- Q13.2 -->

**Graphic elements**
{{design_checklist_graphics}} <!-- Q14.1, delete if none -->

**Layout**
- [ ] Sufficient white space
- [ ] Contact / URL at the bottom

### Copy review checklist
Read `references/tov.md` and check:

**Must be corrected:**
{{copy_must_fix}} <!-- Q3.3, Q3.4, Q4.1, Q4.3, Q5.2, Q8.1: jargon, superlatives, competitors, wrong company name, wrong terms, passive voice, B2C/B2B phrasing -->

**Allowed in sales material (do not correct):**
{{sales_allowed}} <!-- Q6.1 -->

### Review output format
<!-- Q15.2 -->
Always structure feedback as follows:

```
## Design Review
✅ Colours: compliant
❌ Font: <found> – please replace with <brand font>
⚠️  Logo: <issue>

## Copy Review
❌ "<original sentence>" → e.g. "<rewrite in brand voice>"
✅ <check>: correct

## Recommendations
[Concrete next steps]
```

---

## Embedding the logo – non-negotiable rule

**Never reconstruct the logo from shapes, text elements, or rectangles.**

1. Read `references/brand.md`, section "SVG Source Code".
2. Copy the SVG of the correct variant **exactly and in full**.
3. Embed it inline – never reference an external file.
4. Scale only via `width`/`height` – never modify colours or paths.
5. Position: **{{logo_position}}**.

---

## Non-negotiable rules

{{non_negotiables}} <!-- Q8.1–8.3, Q13.2: e.g. logo position, competitors never named, no client data without approval, numbers from verified sources only, company-specific taboos -->

---

## Reference files

- `references/tov.md` – Tone of Voice rules, do/don't lists, channel-specific formats
- `references/brand.md` – Colours, typography, logo variants with SVG source code, graphic elements
