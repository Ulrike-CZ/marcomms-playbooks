# Option: Version 3 – fully automated with n8n

Use this when the new company has an **n8n** account (cloud or self-hosted). It is the logical next step after Version 2: no laptop, no Claude Code session, no fallback logic. The whole flow runs server-side on a schedule, and Claude is called only for the **classification of each hit** through the Anthropic API.

This describes the architecture of an external n8n brand-monitoring flow that served as a reference for Version 2 in September 2026. It is rewritten in neutral form. It is not a copy, and it contains no IDs, credentials or company content.

## What changes compared to Version 2

| | Version 2 (Claude Code) | Version 3 (n8n) |
|---|---|---|
| Runtime | Local scheduled task plus cloud fallback | n8n schedule trigger on the server, always on |
| Dedup memory | JSON file plus Slack backfill | **Google Sheet log**, a "seen URLs" tab, readable by people too |
| Classification | Claude reads everything in one long agent run | **One small API call per new hit** (fast, cheap model), returning structured JSON |
| Reddit | Not covered | Covered through an **Apify** Reddit scraper (posts and comments) |
| Slack | One digest channel | **Two channels:** an alarm channel (critical/negative, posted only when something is there) and a feed channel (positive/neutral) |
| Outlet crawling, weekly report | Yes | Not part of the flow. Keep those as Claude tasks, or add more nodes |

## Flow (nodes in order)

```
Schedule (daily, e.g. 07:30)
  → Read log sheet (all URLs already reported)
  → in parallel:
       Google Alert RSS read (one node per alert, or one combined alert)  → Normalize alert items
       Apify Reddit comments ─┐
       Apify Reddit posts ────┴→ Merge → Filter "brand name in text" → Normalize Reddit items
  → Merge all sources
  → Code "New mentions"   (dedup + age window)
  → Anthropic node "Classify"   (one call per item)
  → Code "Parse JSON"
  → in parallel:
       Filter "real brand mentions only" → Append to log sheet
       Code "Alarm digest"  → Slack alarm channel
       Code "Feed digest"   → Slack feed channel
```

## Node details and lessons learned

**1. Schedule trigger:** a cron expression, e.g. `30 7 * * *`.

**2. Read log sheet:** a Google Sheets node with service-account authentication. Columns: `date, source, url, author, title, sentiment, is_own_content, summary`. Read before fetching sources, so later nodes can reference it.

**3. Google Alerts RSS:** the RSS Feed Read node. For several monitored people, either add one node per alert or set up one Google Alert with an OR query.

**4. Normalize alert items (Code):**
- Strip HTML tags, decode entities (`&quot; &#39; &nbsp; &amp;`)
- **Unwrap the Google redirect URL** (the `url=` parameter)
- Map every item to one common schema: `{source, url, author, title, text, date}`

**5. Reddit through Apify:** two HTTP Request nodes against an Apify "reddit scraper" actor in run-sync-get-dataset-items mode, one for comments and one for posts. Use header auth with the Apify token as an n8n credential, and query parameters such as `maxItems`, `memory` and `timeout`. Merge both, **filter on the brand name in the text** (case-insensitive) and normalize to the same schema. Google doesn't index Reddit comments, which is why this second source exists.

**6. Merge all sources.**

**7. "New mentions" (Code):**
- Build a set of the URLs from the log sheet and drop those items.
- Keep **a second set for duplicates within the same run**. Two alerts can deliver the same article, and at that point it isn't in the sheet yet.
- Use an **age window**, e.g. 24 hours, so that only fresh items pass.
- If an item's date can't be parsed, **let it through**. Better to check it once too often.

**8. Classify (Anthropic node):** use a small, fast model, e.g. Claude Haiku. The user message carries source, author, URL, title and text. The system prompt contains:
- what the brand is: company, legal entities, products, managing directors, alternative names
- **homonyms**: if the brand name is also an everyday word or a common surname, set the brand flag only when the company is clearly meant
- the **own-content rule**: posts *by* the brand's own channels are `true`, posts by third parties *about* the brand are `false` even on the same platform, and `false` when in doubt
- **sentiment towards the brand**, not the general mood: KRITISCH (allegations, fraud suspicion, legal, warnings), NEGATIV (dissatisfaction), NEUTRAL (mention, comparison), POSITIV (recommendation, praise)
- **output only JSON**, with no code fence and no preamble: `{"is_brand_mention":bool,"is_own_content":bool,"sentiment":"KRITISCH|NEGATIV|NEUTRAL|POSITIV","summary":"max. 2 sentences"}`
- a limit of about 500 tokens

**9. Parse JSON (Code), defensively:** models sometimes still wrap the answer in a json code fence. Remove the fence, cut the text from the first `{` to the last `}`, then `JSON.parse`. If parsing fails, mark the item instead of dropping it silently.

**10. Log only real brand mentions:** filter `is_brand_mention == true`, then append the row to the log sheet. Homonym hits are not logged, so they get re-checked if they appear again. Alternatively, log them with a flag.

**11. Alarm digest (Code) → Slack alarm channel:**
- Take only KRITISCH and NEGATIV.
- **If there are none, return an empty array.** n8n then skips the Slack node. Do **not** set "always output data", because that would post empty messages.
- Format it as a header with the date and count, then one block per hit with emoji, source, summary and link. Add a note like "n more mentions without action needed, see #feed-channel".

**12. Feed digest (Code) → Slack feed channel:**
- POSITIV and NEUTRAL hits.
- Slack collapses long messages, so **split them into several messages instead of truncating**. Return one item per message, and the Slack node runs once per item.

**13. Slack nodes:** turn on mrkdwn, and turn off link unfurling and the workflow link.

## Setup checklist for the new company
1. n8n credentials: Google service account (with edit access to the log sheet), Apify token, Anthropic API key, Slack app/bot.
2. Create the Google Alerts with RSS delivery and put the feed URLs into the RSS nodes.
3. Create the log sheet with the columns from step 2 and share it with the service account.
4. Create two Slack channels (alarm and feed) and invite the bot.
5. Write the classification prompt for the new brand. Homonyms and own channels matter most.
6. Test-run manually, check the log, both channels and the empty-alarm behaviour, then activate the schedule.
7. Optional: keep the weekly industry report and Tier-1 outlet crawling as a Claude routine (Version 2 logic). Writing the PR reach into the press-review sheet stays a manual, methodical step.

## Costs to keep in mind
- n8n plan
- Apify usage, depending on how many Reddit items are pulled
- Anthropic API: a few cents per day with a small model and short texts

Check the current prices when setting it up.
