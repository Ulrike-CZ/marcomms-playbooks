# Marketing Pulse Playbook

A company-neutral template for a continuously updated marketing and communications dashboard for management.

## Contents

- `CLAUDE.md`: the instructions for the AI agent. Method, rules, the monthly routine, and lessons learned per data source (GA4, UTM, Mailchimp, LinkedIn, press review, Jira, CRM, budget). Claude Code reads it automatically when started in this folder.
- `scripts/ga4_query.py`: queries GA4 data through the API.
- `scripts/mailchimp_query.py`: newsletter metrics, sign-ups and list growth.
- `template/dashboard-template.html`: the dashboard skeleton with example figures.

## Getting started in a new organisation

1. Copy this folder into a new project repository.
2. Start Claude Code there and write: "Read CLAUDE.md and let's start with phase 0."
3. Connect the data sources the organisation allows (for example Google Drive, calendar and CRM).
4. Create new credentials (GA4 service account, Mailchimp API key). They live only on the local machine, never in the repository.

Python packages: `pip install google-analytics-data xlrd pypdf openpyxl`.

This folder deliberately contains no figures, credentials or IDs from the organisation where it was first built.
