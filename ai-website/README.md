# Website Relaunch Playbook

How to relaunch a company website with AI instead of an agency. Sections are designed in Claude Design and built in Claude Code as self-contained HTML files. A small WordPress plugin embeds them into the existing site through a shortcode. The playbook is based on a relaunch in 2026: 6 pages and 21 bilingual sections went live in 6 weeks including QA, against my own estimate of roughly a year and about €15,000 for an agency. It contains no content from that company.

## Contents

| File | For whom | Contents |
|---|---|---|
| `CLAUDE.md` | AI agent and project lead | Phases, repository structure, rules, QA checklist |
| `templates/section-skill/` | AI agent | Skill for building sections: rules, design system, HTML skeleton. The prefix `xx` is replaced by the company's short name. |
| `templates/USER-GUIDE.template.md` | Team and successors | User guide and handover documentation: architecture, 6-step workflow including translation, QA checklist per section, deployment matrix, quick reference |
| `templates/INSTRUCTIONS.template.md` | Non-technical colleagues | Step by step from the design folder to the live page |

The detailed plugin specification for developers is not part of this public version.

## Getting started

1. Create a project repository and copy this folder into it as a starting point.
2. Have a developer build the plugin (about 1–2 days including tests).
3. Start Claude Code and write: "Read CLAUDE.md and let's start with phase 0."
