# Marketing Pulse Playbook

This folder is a company-neutral playbook for building a **continuous marketing & communications KPI dashboard** for a company's management. It was distilled from a first build (Sep–Oct 2026) in a B2B fintech. It contains methods, rules and lessons learned. It contains **no data, credentials or IDs** from that company, and none should be added from it.

Read this file fully before starting. Then work through it with the user step by step, because each data source has to be connected in the new environment.

## Who you work with

- The user is a senior marketing & communications lead. In the original setting she was the only person in that function, with no team, so solutions must run with little manual upkeep.
- **Chat with her in German.** Write the dashboard itself in **English** when it is visible company-wide or externally. Ask her if that applies here.
- She prefers automation over manual upkeep and accepts more setup effort up front to get it.
- She proofreads results and corrects the data at the source (sheets, Jira, CRM). Verify what she changed instead of assuming.

## Goal and approach

Replace a once-a-year slide-deck report with a dashboard that shows progress continuously, links spend to results and links marketing touchpoints to the sales pipeline.

Work in phases and don't skip ahead:

0. **Alignment.** Write a short one-pager with management on what they want to see, instead of guessing.
1. **Core KPIs.** Pick 5–8 executive KPIs across reach, visibility, engagement, list quality, efficiency and sales contribution. Reuse the metrics the user already reports.
2. **Efficiency.** Add budget plan vs. actual, and investment vs. value for paid partnerships and events.
3. **Automation.** Connect the sources that are cheap to automate first: web analytics, newsletter tool, project tracker, CRM.
4. **CRM foundation.** Get source-channel tagging on deals going, and track the tagging rate monthly.
5. **Later**, after 6–12 months of clean data: marketing-influenced pipeline and multi-touch analysis.

## Dashboard architecture (proven)

- **One self-contained HTML page**, published as a claude.ai Artifact and shared with the organization. Keep the source file in a git repo (`dashboard/<name>.html`) so git history is the change log: edit, publish to the same artifact URL, commit and push.
- Start from `template/dashboard-template.html`. All figures live in one `DATA` object per year, plus a year switcher with the current year shown YTD and year-over-year deltas.
- **Two tiers:**
  1. **Executive tiles**, about 8.
  2. **"Details" sections**, collapsible and closed by default, in the same order as the tiles.
- **Lean tiles.** Each tile has a value, a delta, one secondary line and a one-line footer. Explanations and methodology go in "i" info boxes inside the Details, never in tile footers.
- **"As of" date.** Show it in the header and in the footer. Bump both by hand on every refresh, and never use a live JavaScript date, because viewers would read stale numbers as current.
- Year-over-year deltas compare YTD with the full prior year, so early in the year they look negative. Consider comparing with the same period of the prior year, or hide the delta until mid-year.
- The template uses a neutral teal/amber example palette. Replace the color tokens on `:root` (light and dark) with the new brand.
- Avoid adding new chart colors. Reuse one accent hue, with an amber "over plan" warning.
- Follow the new company's brand (colors, logo, font) if a brand guide or design system is available.

## Standing rules (agreed with the user, keep them)

- **The dashboard reflects today.** Future bookings (events, speaker slots) count only once they have happened.
- **Never fabricate values.** If something is unknown, show "–" or "not tracked" and say why. In investment-vs-value cards, price only the items with a known price and present the result as a conservative floor.
- **Don't splice series** from different methods (e.g. Search Console vs. GA4) without saying so. Footnote the method change.
- **Don't sum incompatible units**, such as paid impressions with organic reach.
- **Show each year's native budget categories.** Don't retroactively reclassify old line items.
- **Count per event, not per attendee.** Sending two people instead of one must not inflate visibility.
- **Rebuild from the newest full export** when a platform revises history (LinkedIn does). Never stitch months together from different exports.
- **Archive raw exports** in the repo (`data/<source>/YYYY-MM_*.xls`) and keep the project root tidy.

## Monthly update routine

Set up one recurring calendar event, "Dashboard monthly update", on the first weekday on or after the 2nd of the month, because LinkedIn data lags about 2 days. Put the steps in its description:

- **A) User prep:**
  - budget actuals in the sheet
  - LinkedIn exports (content + followers, Jan 1 to the end of the previous month) dropped into the repo root
  - press-review sheet complete
  - tracker tickets tagged and dated
- **B) Claude refreshes:**
  - web analytics
  - campaign UTMs
  - newsletter
  - LinkedIn
  - PR
  - budget
  - events/speakers
  - CRM tagging rate
  - project deliverables
  - then bump the date, publish, commit and push
- **C) User:** answers open questions and proofreads.

## Data-source playbook and gotchas

### Web analytics (GA4)
- No GA connector exists in claude.ai, so use the GA4 Data API through `scripts/ga4_query.py`. This needs a Google Cloud project, the Analytics Data API, a service account with a JSON key, and the service account added as Viewer in GA4 Property Access Management. Install with `pip install google-analytics-data`.
- **Check for double tracking first.** Split by `streamName` and by `hostName`. At the last company, two WordPress plugins (MonsterInsights and Google Site Kit) each loaded a GA4 tag, which doubled the page views. Fetch the live page with curl and look for every `G-` and `GT-` ID. Keep one tag source, and for past periods report numbers filtered to a single stream.
- Watch for orphaned or duplicate GA4 accounts and properties with the same name.
- A consent banner (Consent Mode) means GA only counts visitors who consent. Say so wherever campaign clicks are compared with a partner's own click counts.
- Without `--dimensions`, the script adds a `date` dimension. Use `--dimensions year` to get deduplicated totals.
- Flag bot spikes and your own test environments (staging referrers) in an info box instead of silently filtering them out. Let the user decide whether to exclude them.

### Campaign tracking (UTM)
- Use one campaign name per paid partnership (e.g. `<partner>-<type>-<year>`) and one `utm_medium` per placement.
- Use medium values that GA4's default channel grouping recognizes: `banner`/`interstitial` → Display, `email` → Email, `referral` → Referral, `audio` → Audio. Custom values land in "Unassigned".
- Check that redirects keep the query string, and test each link. For counting, use session-scoped dimensions (`sessionCampaignName`, `sessionMedium`) and start from an agreed date so test clicks are excluded.
- For podcasts, use a vanity URL that redirects (301) to the UTM link.

### Newsletter (Mailchimp)
- Use `scripts/mailchimp_query.py` (`campaigns`, `signups`, `growth-history`, `list-info`). The key goes in `mailchimp_api_key.json` and is never committed.
- Make the headline the **bot-filtered open rate** (`proxy_excluded_open_rate`), weighted by recipients. Comparisons with older raw rates must use the raw rate.
- Mark issues younger than 14 days as provisional and leave them out of the headline rate.
- `signups` over an event week gives a timing-based (not attributed) "event value" figure.

### LinkedIn (company page)
- There is no practical API, so this works from manual exports. Company Page → Analytics produces a "Content/Updates" export and a "Followers" export. Both are legacy binary `.xls` files, so read them with `xlrd`, not openpyxl.
- In the Followers export, the "Total followers" column is **that day's new followers**, not the running total. Running total = known baseline + cumulative sum.
- Data lags about 2 days, and LinkedIn **revises past months** (impressions were halved retroactively twice). Always rebuild the year from the newest export.

### PR / press review
- Keep a press-review sheet with one row per clipping: date, outlet, headline, sentiment, link, notes, reach.
- **Reach = the outlet's average monthly visits** (Similarweb, mean of the last 3 months) or its print circulation. Never use the article's own views, 3-month totals or unique visitors. Write "outlet reach" on the dashboard.
- **For an article in a section of a huge domain** (corporate blog, MSN and similar), count **1% of the domain's monthly visits**, applied the same way to every such case. Video counts its actual views.
- Partner and association news posts count as publications.
- Sheet pitfalls:
  - Set the file locale to match the number format, e.g. Germany for `1.234`.
  - Imported numbers can be stored as TEXT, which makes `=SUM()` silently ignore them. Use `=SUMPRODUCT(IFERROR(VALUE(range);0))` and always recompute totals instead of trusting static total rows.
- Highlight a few big hits in the Details. Flag syndication bursts (one article on dozens of regional portals) that make year-over-year comparisons misleading.

### Events & speaker slots (Jira or another tracker)
- Tag tickets with a "Content Type" field (`speaker`, `event attendance`). In team-managed Jira, every project gets **its own field ID** for a field with the same name, so look up the IDs per project.
- **Speaker slots:** one panel, talk or keynote = one slot. Count several distinct sessions at one event separately. Count back-to-back segments of one session as one. Side dinners don't count. Ask the user to write the slot count into each ticket.
- **Event participations:** speaker or attendance, counted per ticket. Exclude cancelled, TBC and future-dated tickets. Call booths out separately.
- Watch for wrong due dates, where the summary says March but the due date says September, and ask the user.

### CRM (Pipedrive or similar)
- Use one origin field ("source channel": website form, event, referral, campaign) plus a free-text detail. Track the **tagging rate** monthly and don't backfill old deals.
- Log every event encounter as an activity ("Event: <name>"). Touchpoints per deal = emails + activities, both readable via the API.
- Leave bulk imports (e.g. marketplace lists) out of inbound metrics. Check whether "lost" is a stage or a status.
- Show contact-form leads as two numbers side by side: form submissions (a GA4 event) and deals tagged "website form". Not every submission qualifies, and that is normal in B2B.

### Budget
- Keep one sheet per year, with plan (original ask), approved plan and monitoring (actuals) tabs. Exclude placeholder rows pre-filled for future months from "spent so far".
- Show plan vs. actual per category as paired thin bars.

### Delivery projects (e.g. a website relaunch)
- Count **active working weeks only**. Reconstruct them from the git commit-date histogram and exclude pauses. Compare against the user's own agency estimate and label it as an estimate.

## Claude-side technical notes

- **Google Drive connector:**
  - `read_file_content` returns only one tab.
  - For multi-tab files, use `download_file_content` and parse the result locally.
  - For long sheets, export as PDF and read it with `pypdf`, because large CSV/xlsx exports come back inline.
- Writing sheets via `create_file` with CSV lets Google reparse numbers in its own locale. Recreating a sheet also changes its ID, so never do that to a sheet the user already edits. Let the user type values and verify them afterwards.
- On Windows, set `PYTHONIOENCODING=utf-8` for Python output with special characters.
- Keep project memory in Claude's memory folder **and** back it up into the repo (`docs/claude-memory/`).

## Handover to a new owner

Learned when the first build was handed over (Nov 2026). The dashboard is not an app you install. It is a set of accesses, two scripts, a local working copy and a monthly routine, and all of it runs on the owner's accounts. Plan the handover early and in four parts:

- **0. Successor prepares the terminal:** terminal basics, Git, Python 3, Claude Code CLI with a company Claude login. Ask early whether they use Mac or Windows and give the matching commands (Terminal, `python3` and the Xcode command line tools on Mac; PowerShell and Git for Windows on Windows).
- **A. Previous owner transfers ownership:**
  - the repo into a company Git group, with its history
  - the cloud project behind the analytics service account: give the successor the basic **Owner** role (a product "Admin" role is not enough) and move billing off any personal or free-trial account
  - the sheets (or move them to a shared drive)
  - edit rights on the published dashboard (republishing from another account changes its URL)
  - the recurring calendar events (the successor recreates them from the step list)
- **B. Joint setup session (about 1.5–2 h):** the successor clones the repo, creates their **own** analytics and newsletter keys, connects their **own** connectors, and lets Claude read the README and the memory backup. The previous owner only watches. Never set it up for them with your own accesses.
- **C. First monthly run together.** Afterwards the previous owner revokes their keys and deletes the key files.

Gotchas:
- Require **Claude Code in the terminal** for the monthly run. Other Claude surfaces handle files, credentials and connectors differently and can produce wrong numbers without an obvious error. Once this is agreed, don't offer alternatives.
- Company repos often have a **protected `main` branch** and require approvals. The successor then needs at least Developer access plus someone who approves, or Maintainer access. The monthly routine ends with a merge request instead of "commit and push".
- If the repo becomes a **subfolder of a shared company repo**, keys and exports go into that subfolder, and every path in the user guide changes. Update the guide the same day.
- Before deleting a personal copy of the repo, check that the company copy is identical and that no local clone holds unpushed changes.
- Plan for the handover being cut short: if part B or C can't happen together, the user guide must be enough for the successor to do them alone.
- Write the user guide in the company wiki with a section "Handover: Setup for a New Owner" that follows parts 0–C as checklists.

## Start here (first session in the new company)

1. Ask which tools are in use: web analytics, newsletter, CRM, project tracker, social channels, press monitoring, budget file. Ask where they live and which claude.ai connectors are available or allowed.
2. Draft the Phase 0 one-pager of KPIs with the user.
3. Create the repo (`dashboard/`, `scripts/`, `data/`, `.gitignore` for keys) and copy the template and scripts.
4. Connect one source at a time. Verify every number with the user before it goes on a tile.
