# Press Review Playbook

Media monitoring for an organisation: a daily press review and a weekly report on the organisation, its leadership team, its industry and its clients and partners, plus the clipping sheet that serves as the archive for PR reach. The playbook contains no content from the organisation where it was first built.

## Two versions

| | **Version 1 – manual (April 2026)** | **Version 2 – automated (September 2026)** |
|---|---|---|
| Trigger | By hand in the Claude chat ("press review") | Scheduled locally at 08:10 daily, cloud fallback at 08:45, plus a weekly run |
| Sources | Web search with a fixed list and outlet crawling | **Google Alerts via RSS** (per organisation and person) as the main source, plus web search and crawling |
| Repeats | No memory of what was already reported | **Deduplication log** (JSON) and a check against the Slack history |
| False positives | General relevance check | Rules for namesakes and sidebar widgets, owned channels flagged |
| Sentiment | 3 levels | 4 levels (critical, negative, neutral, positive) |
| Output | Report in the chat | **Slack digest** in the team channel; on quiet days a "no hits" message |
| Reach | Estimated from a reference table | Average monthly visits (Similarweb, 3 months), 1% rule for sections of very large domains |
| Clipping sheet | Excel, mixed formats, outdated total rows | Cleaned Google Sheets working copy, correct locale, totals via `SUMPRODUCT(IFERROR(VALUE()))` |
| Maintenance | One file | Git repository with skill, run prompt and log. Every rule change is a commit with its reason. |

Details on both versions are in `CLAUDE.md` under "Version history".

**Outlook – Version 3 with n8n:** `N8N-OPTION.md` describes a fully automated variant that runs server-side without a laptop. Sources are Google Alerts and Reddit (via Apify). A short Claude API call per hit classifies brand relevance, owned channel and sentiment. The log lives in a Google Sheet, and results go to two Slack channels, one for alerts and one for the running feed.

## Contents
- `CLAUDE.md`: instructions for the AI agent, with version history, method, setup and quality rules.
- `N8N-OPTION.md`: Version 3 as an n8n flow with all nodes, prompt pattern, pitfalls and a setup checklist.
- `templates/config.template.md`: filled in once (organisation, people, alerts, outlets, Slack, schedule, sheet).
- `templates/SKILL.template.md`: the skill in the structure of Version 2.
- `templates/local-run-prompt.template.txt`: the prompt for the scheduled local run.
- `templates/pressespiegel-log.template.json`: the empty deduplication log.
- `templates/press-review-sheet.template.csv`: columns, example rows and the total formula for the clipping sheet.

## Getting started
Copy the folder into a new repository, start Claude Code and write: "Read CLAUDE.md and let's fill in the configuration."
You can also start with Version 1, the skill with manual triggering only, and add the automation later.
