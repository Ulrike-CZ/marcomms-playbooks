# Press Review Playbook (media monitoring + clipping sheet)

This playbook sets up **press monitoring** for a company: daily and weekly reports on mentions of the company, its leadership team, its industry topics and its clients and partners. It also covers the **press-review sheet**, the clipping archive that feeds PR reach KPIs. It was distilled from two versions built in a B2B fintech (April 2026 and September 2026, see "Version history"). It contains the method and the templates, but **no company content** such as feed IDs, Slack channels, names or figures.

Read the whole file, then start with "Start here".

## Who you work with

- The user is the senior communications lead. Chat with her in **German**. Reports are usually German, and the language is configurable.
- She wants it automated, but she still checks the clippings herself before they go into the sheet.

---

## Version history (both versions are documented on purpose)

### Version 1 – manual, on demand (April 2026)
*Skill file dated 2026-04-29, used in claude.ai.*

- **Trigger:** the user typed "Pressespiegel", "Tagesmonitor" or "Wochenbericht" in a Claude chat.
- **Sources:** an ad-hoc **web search** with a fixed list of queries (company name, company name + legal form, each person + company/industry), plus **direct crawling** of a curated outlet list. Tier-1 outlets were crawled daily, all outlets weekly.
- **Daily report:** new publications with medium, date, URL, persons mentioned, sentiment (3 levels), summary and *estimated* reach, then an overall assessment.
- **Weekly report:**
  - Block A: company & team, the last 7 days
  - Block B: industry and regulation topics, top 10 articles
  - Block C: client & partner company news (product launches, partnerships, funding, personnel changes; no stock analysis)
  - plus a reach table per block and conclusions & recommendations
- **Reach:** a rough **orientation table** of monthly visitors per outlet. Unknown outlets were estimated.
- **Clipping sheet:** maintained by hand in an Excel file. Reach values were typed in mixed formats, and the year totals were static and went stale.
- **Weaknesses that led to V2:**
  1. nobody runs it, so days get missed
  2. web search is a snapshot, so items get lost or show up again
  3. no memory of what was already reported
  4. results stay in a chat instead of reaching the team
  5. reach numbers were estimates and inconsistent
  6. some outlets block crawlers

### Version 2 – automated & methodical (September 2026)
*Built 11–23 Sep 2026 (monitoring) and 22 Sep – 1 Oct 2026 (sheet & reach methodology).*

**Monitoring:**
- **Google Alerts RSS feeds** are the **primary source**, one alert for the company and one per monitored person, each with RSS delivery. An alert fires when Google indexes something new, which is more reliable than a daily search snapshot. Alerts link through a redirect, so **always unwrap the real URL** from the `url=` parameter. Otherwise dedup only ever sees google.com links.
- **Web search and outlet crawling stay as a supplement.** Some trade media show up late or never in Alerts.
- **Persistent dedup log** `pressespiegel-log.json`: a map of `{url: first-reported date}`. URLs in the log are never reported again in the daily monitor. New URLs are added after each run, and entries older than 60 days are pruned.
- **Own-channel flag** (`is_own_content`): company domain, company LinkedIn page, brand-voice posts. These are flagged, not hidden. A third party writing *about* the company is never own content. When in doubt, treat it as third-party.
- **False-positive rules:**
  - Names that are also place names, first names, chemical elements or brands need an unambiguous company or industry context.
  - **Sidebar/widget false positives:** some portals show an author box or "more articles" box on every page. Alerts then reports the same old guest article through dozens of new container URLs. Open the linked target article, check *its* publication date, and include it only if the target itself is new.
- **4-level sentiment** towards the company: 🔴 critical (allegations, legal, warnings) · 🟠 negative (dissatisfaction) · ⚪ neutral (mention, comparison) · ✅ positive (recommendation, praise).
- **Slack digest:** a compact post in a dedicated channel, one line per hit with sentiment, medium, a one-sentence summary and the link, critical and negative hits first. Own-channel hits are marked.
- **Scheduling with redundancy:**
  - **Primary:** a local scheduled task on a work machine every day at 08:10 (e.g. Windows Task Scheduler running `claude -p "<prompt>"` with a restricted `--allowedTools` list). Local runs have file access, so they can read and write the dedup log, and they have no network egress limits.
  - **Fallback:** a cloud routine every day at 08:45. It runs in a sandbox **without file access**, so it checks the Slack history to see whether the local run already posted today, and only runs if it didn't. It dedups against the Slack history.
  - That is why **the local run always posts, even with 0 hits.** Otherwise the fallback would wrongly fire on quiet days.
  - Before each local run, **backfill the dedup log** from the last ~30 days of the Slack channel, so hits reported by the fallback don't come back as "new".
- **Weekly report** (e.g. every Thursday) as a complete look back over 7 days. It ignores the dedup log, but **applies the same relevance and widget checks**, otherwise widget spam multiplies across 7 days.
- **Outlet maintenance:** remove outlets that block bots (HTTP 403, firewall status 470), and cover them with a `site:` web search instead. Track outlet mergers and renames.
- **Version control:** the skill file and the run prompt live in a small git repo, and every rule change is a commit with the reason. The log file doesn't need committing.

**Clipping sheet & reach methodology:**
- Move the sheet to a **cleaned working copy** (Google Sheets) with one consistent number format and **set the file locale** to match it. Otherwise "6.649" becomes 6.649 in an en-US file.
- **Reach = the outlet's average monthly visits** (e.g. Similarweb, mean of the last 3 months) or its print circulation. Never use the article's own views, 3-month totals or unique visitors.
- **Rule for articles in one section of a very large domain** (corporate blog on a big tech site, portal sections such as MSN): count **1% of the domain's monthly visits**, the same for every such case. Video counts its actual views. A newspaper counts in full as an outlet in its own right.
- **Partner and association news posts count as publications.** A partner newsletter counts its subscriber number.
- **Totals:** never trust static "TOTAL" rows. Numbers imported as text are silently ignored by `SUM()`, so use `=SUMPRODUCT(IFERROR(VALUE(range);0))` per year.
- Keep outlets without measurable reach in the sheet with an empty reach cell. Never invent a number.
- On the dashboard, show highlights (the biggest hits) and flag **syndication bursts** (one article on dozens of regional portals), because they distort year-over-year comparisons.
- Forgotten clippings are added later, and the dashboard is updated at the same time.

### Option: Version 3 – n8n
If the new company has n8n, see `N8N-OPTION.md` for a fully server-side flow: Alerts + Reddit (Apify) → dedup against a log sheet → one Claude API classification per hit → alarm and feed Slack channels. Ask the user early whether n8n is available, because that decides between V2 and V3.

---

## Setup (new company)

1. **Fill in the config** (`templates/config.template.md`):
   - company description
   - monitored persons with their roles (only people who agreed)
   - clients & partners
   - industry topics
   - outlet list in tiers
   - report language
   - Slack channel
   - sheet location
2. **Google Alerts:** one alert per entity (company plus each person), set to "As-it-happens" with RSS delivery. Collect the feed URLs in the config.
3. **Skill file:** build `<company>-pressespiegel-skill.md` from `templates/SKILL.template.md` and the config. Keep it in a small git repo together with the empty log (`templates/pressespiegel-log.template.json`) and the run prompt (`templates/local-run-prompt.template.txt`).
4. **Slack:** create a channel, note its channel ID, and connect the Slack connector.
5. **Scheduling:**
   - Create the local daily task, e.g. on Windows:
     ```
     schtasks /Create /TN "<Company> Pressespiegel Taeglich" /SC DAILY /ST 08:10 /TR "<path>\claude.cmd -p \"<prompt from local-run-prompt>\" --allowedTools \"Read Write WebFetch WebSearch <slack send/read tools>\" --output-format text"
     ```
     The working directory must be the repo folder.
   - Then create the cloud fallback routine at 08:45 with the "check Slack first" logic, and a weekly routine.
6. **Test run:** run the local prompt by hand. Check the Slack post, the log file, unwrapped URLs, and that own-channel and false-positive handling works.
7. **Clipping sheet:** create it from `templates/press-review-sheet.template.csv` (columns plus formula notes). Set the file locale, and write down the reach method on a "Methodik" tab.
8. **Hand over** before anyone leaves: local scheduled tasks die with the laptop. Document who owns the alerts, the routine, the Slack channel and the sheet.

## Decommissioning & restart

Learned when the monitoring was switched off at the previous company (Dec 2026), because the role was vacated:

- **One end date for all runs:** local task, cloud fallback, weekly report and any extra monitor.
- **Local Windows task:** give the trigger an end date instead of deleting it.
- **Cloud routines have no end date.** Add a date check as the first step of each prompt ("from <date>: exit at once, post nothing"), and set a calendar reminder to switch the routines off by hand. Check that the rest of each prompt stayed unchanged.
- Routines and Google Alerts live in **personal accounts** and disappear when those accounts are closed. Before that, copy every prompt (cloud routines and the local run prompt) and the routine settings (cron schedule in UTC, model, connector tools, built-in tools) into the wiki user guide. Leave the date check out of the documented prompts.
- If the end date moves forward, don't edit the prompts again: disable the routines (they stay restartable with their prompts intact) and disable the local task.
- Keep the Slack channels as an archive of past reports.
- **Restart order:** review the content (people, roles, partners) in the skill **and** in the routine prompts, recreate the alerts and paste the new feed URLs, check the Slack channel IDs, set up the local task, create the cloud routines, test with "Run now" (the fallback must stay silent on a day the local run already posted), then update the user guide.

## Quality rules (all versions)
1. Never invent articles. Rather report "no hits".
2. Every article has a URL.
3. No duplicates, even across searches and feeds.
4. Be transparent about failed searches and blocked outlets (a crawl log at the end of each report).
5. Paraphrase, never quote articles verbatim.
6. The dedup log is binding for the daily monitor, but not for the weekly look back.

## Start here
Ask for the inputs to the config (Setup step 1), one block at a time, then build the skill file and the scheduling, and run the test.
