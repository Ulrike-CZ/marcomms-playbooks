# Marketing & Communications Playbooks

I am Ulrike Czekay, a communications and marketing specialist. For a little over three years I have been the communications and marketing department of a B2B fintech. Not only the head of it. All of it. I build much of my own tooling with AI (Claude Code), without being a developer.

This repository collects the method behind four of those projects. Each playbook is written so that someone else, an AI agent, or I myself in a new organisation could rebuild the project from scratch: the steps, the rules, the quality checks, the mistakes worth avoiding, and the templates.

**All playbooks are company-neutral.** They contain no data, figures, credentials, IDs or content from the organisation where they were first built.

| Playbook | What it is | What it shows |
|---|---|---|
| [marketing-pulse](marketing-pulse/) | A continuously updated marketing and communications KPI dashboard for management, fed directly from GA4, the newsletter tool, the press review, the CRM and the project tracker | Measurement literacy: counting rules, honest handling of gaps and method changes, reporting as an ongoing conversation instead of an annual deck |
| [press-review](press-review/) | Daily media monitoring and a clipping archive, from a manual version (April 2026) to an automated one with Google Alerts, deduplication, a Slack digest and a cloud fallback (September 2026) | Media relations infrastructure, editorial rules for relevance and sentiment, a transparent method for PR reach |
| [brand-skill](brand-skill/) | An AI skill that writes and reviews communications material in a company's brand and tone of voice, built from a structured questionnaire | Brand and tone of voice turned into explicit, testable decisions |
| [ai-website](ai-website/) | A website relaunch with AI-built sections embedded in WordPress: 6 pages and 21 bilingual sections in 6 weeks, without an agency | Content strategy, terminology management across two languages, accessibility and structured-data QA |

## How the playbooks are meant to be used

Each folder has a `README.md` for people and a `CLAUDE.md` for the AI agent. Copy a folder into a new project, start Claude Code there, and the agent follows the `CLAUDE.md` step by step with you.

Some working material is in German (for example the tone-of-voice questionnaire), because the original projects ran in a German-speaking organisation with bilingual output.

Credentials (`*_key.json`, service-account files) never belong in this repository; `.gitignore` excludes them.
