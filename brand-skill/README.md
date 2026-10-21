# Brand Skill Playbook

With this playbook, an AI agent builds a skill that creates and reviews communications material according to a company's brand and tone of voice: presentations, one-pagers, LinkedIn posts, blog articles, newsletters and press releases. It is based on a skill I built in May 2026 and deliberately contains no content from that company.

## Process

1. **Tone of voice.** The agent works through `tov-questionnaire.md` (in German) block by block. Where sources exist (brand guide, strategy, sample texts), it pre-fills the answers and you only confirm them.
2. **Visual brand.** Colours, typography, logo and graphic elements are added as original files: SVG and hex values, no recreations.
3. **Build and test.** The skill is built from the answers and the templates in `templates/`. Then the three tests in `tests.md` are run.
4. **Package.** `python scripts/package_skill.py work/<skill-name>` produces `YYYYMMDD_<skill-name>.skill`, which you upload to claude.ai.

## Getting started

Copy this folder into a new project, start Claude Code there and write: "Read CLAUDE.md and let's start with the questionnaire."

Put the organisation's sources into `sources/` first: brand guide, logo SVGs, strategy, slogan document and sample texts. The answers go into `work/` and belong in the organisation's own repository, not in this one.
