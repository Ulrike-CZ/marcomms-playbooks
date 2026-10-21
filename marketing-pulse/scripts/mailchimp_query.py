#!/usr/bin/env python3
"""
Query the Mailchimp API for the company's mailing lists.

Auth: reads the API key + datacenter from mailchimp_api_key.json (same folder
as this script's parent, i.e. the project root) unless --key/--dc are passed
explicitly. Format: {"api_key": "...", "datacenter": "us1"}. Never commit this file.
Mailchimp API keys can expire -- note the expiry date and set a reminder.

Find your list ids with: python mailchimp_query.py list-info (or in Mailchimp: Audience -> Settings).

Usage examples:
  # How many people newly subscribed around an event (event week +/- a few days)?
  python mailchimp_query.py signups --list <LIST_ID> \
      --since 2026-04-10 --before 2026-04-23

  # Monthly list growth history (subscribes/unsubscribes per month)
  python mailchimp_query.py growth-history --list <LIST_ID>

  # Current list size
  python mailchimp_query.py list-info --list <LIST_ID>

  # Per-issue report for all newsletters sent in 2026
  python mailchimp_query.py campaigns --list <LIST_ID> --since 2026-01-01
  # ... as JSON, for feeding the dashboard
  python mailchimp_query.py campaigns --list <LIST_ID> --since 2026-01-01 --json

The "campaigns" report uses Mailchimp's bot-filtered open rate
(proxy_excluded_open_rate, i.e. Apple Mail Privacy Protection opens removed) as the
headline figure -- the same metric the dashboard shows. Issues sent fewer than
--provisional-days days ago (default 14) are flagged "provisional", because opens
are still coming in.
"""
import argparse
import csv
import datetime
import json
import sys
import urllib.request
import urllib.error
import urllib.parse
import os


def load_creds(key_path):
    if not key_path:
        key_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "mailchimp_api_key.json")
    with open(key_path) as f:
        d = json.load(f)
    return d["api_key"], d["datacenter"]


def api_get(dc, api_key, path, params=None):
    base = f"https://{dc}.api.mailchimp.com/3.0{path}"
    if params:
        base += "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(base)
    auth = f"anystring:{api_key}".encode()
    import base64
    req.add_header("Authorization", "Basic " + base64.b64encode(auth).decode())
    try:
        with urllib.request.urlopen(req) as resp:
            return json.load(resp)
    except urllib.error.HTTPError as e:
        body = e.read().decode()
        print(f"HTTP {e.code} error: {body}", file=sys.stderr)
        sys.exit(1)


def cmd_signups(args, dc, api_key):
    """Count + list members whose signup timestamp falls in [since, before)."""
    members = []
    offset = 0
    count = 1000
    while True:
        resp = api_get(dc, api_key, f"/lists/{args.list}/members", {
            "since_timestamp_opt": args.since,
            "before_timestamp_opt": args.before,
            "count": count,
            "offset": offset,
            "fields": "members.email_address,members.timestamp_opt,members.status",
        })
        batch = resp.get("members", [])
        members.extend(batch)
        if len(batch) < count:
            break
        offset += count

    print(f"New signups between {args.since} and {args.before}: {len(members)}")
    if args.verbose:
        for m in members:
            print(f"  {m.get('timestamp_opt')}  {m.get('email_address')}  ({m.get('status')})")


def cmd_growth_history(args, dc, api_key):
    resp = api_get(dc, api_key, f"/lists/{args.list}/growth-history", {"count": 60})
    for row in resp.get("history", []):
        print(f"{row['month']}: existing={row['existing']} imports={row['imports']} optins={row['optins']}")


def cmd_list_info(args, dc, api_key):
    resp = api_get(dc, api_key, f"/lists/{args.list}", {})
    stats = resp.get("stats", {})
    print(f"List: {resp.get('name')}")
    print(f"Member count: {stats.get('member_count')}")
    print(f"Unsubscribe count: {stats.get('unsubscribe_count')}")
    print(f"Avg. open rate: {stats.get('open_rate')}")


def cmd_campaigns(args, dc, api_key):
    """One row per sent campaign on a list, with open/click stats from /reports."""
    campaigns = []
    offset = 0
    count = 100
    while True:
        params = {
            "list_id": args.list,
            "status": "sent",
            "count": count,
            "offset": offset,
            "sort_field": "send_time",
            "sort_dir": "ASC",
            "fields": "campaigns.id,campaigns.send_time,campaigns.settings.title,campaigns.settings.subject_line",
        }
        if args.since:
            params["since_send_time"] = args.since
        if args.before:
            params["before_send_time"] = args.before
        batch = api_get(dc, api_key, "/campaigns", params).get("campaigns", [])
        campaigns.extend(batch)
        if len(batch) < count:
            break
        offset += count

    now = datetime.datetime.now(datetime.timezone.utc)
    rows = []
    for c in campaigns:
        r = api_get(dc, api_key, f"/reports/{c['id']}", {
            "fields": "emails_sent,opens,clicks,unsubscribed,bounces",
        })
        opens = r.get("opens", {})
        clicks = r.get("clicks", {})
        bounces = r.get("bounces", {})
        sent_at = datetime.datetime.fromisoformat(c["send_time"].replace("Z", "+00:00"))
        rows.append({
            "id": c["id"],
            "send_date": sent_at.date().isoformat(),
            "title": c.get("settings", {}).get("title", ""),
            "subject": c.get("settings", {}).get("subject_line", ""),
            "emails_sent": r.get("emails_sent", 0),
            "open_rate_botfiltered": round(opens.get("proxy_excluded_open_rate", 0) * 100, 1),
            "open_rate_raw": round(opens.get("open_rate", 0) * 100, 1),
            "unique_opens_botfiltered": opens.get("proxy_excluded_unique_opens", 0),
            "click_rate": round(clicks.get("click_rate", 0) * 100, 1),
            "unsubscribed": r.get("unsubscribed", 0),
            "bounces": bounces.get("hard_bounces", 0) + bounces.get("soft_bounces", 0),
            "provisional": (now - sent_at).days < args.provisional_days,
        })

    sent = sum(x["emails_sent"] for x in rows)
    weighted = round(sum(x["open_rate_botfiltered"] * x["emails_sent"] for x in rows) / sent, 1) if sent else None
    summary = {"issues": len(rows), "emails_sent": sent, "open_rate_botfiltered_weighted": weighted}

    if args.json:
        print(json.dumps({"summary": summary, "campaigns": rows}, ensure_ascii=False, indent=2))
        return
    if not rows:
        print("No sent campaigns in this range.")
        return
    w = csv.DictWriter(sys.stdout, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)
    print(f"\n{summary['issues']} issues, {sent} emails sent, "
          f"weighted bot-filtered open rate: {weighted}%", file=sys.stderr)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--key", default=None, help="Path to mailchimp_api_key.json (default: project root)")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p1 = sub.add_parser("signups", help="Count new list signups in a date range")
    p1.add_argument("--list", required=True, help="Mailchimp list id")
    p1.add_argument("--since", required=True, help="ISO date/time, e.g. 2026-04-10 (inclusive)")
    p1.add_argument("--before", required=True, help="ISO date/time, e.g. 2026-04-23 (exclusive)")
    p1.add_argument("--verbose", action="store_true", help="List each matching member")
    p1.set_defaults(func=cmd_signups)

    p2 = sub.add_parser("growth-history", help="Monthly subscribe/unsubscribe history for a list")
    p2.add_argument("--list", required=True)
    p2.set_defaults(func=cmd_growth_history)

    p3 = sub.add_parser("list-info", help="Basic stats for a list")
    p3.add_argument("--list", required=True)
    p3.set_defaults(func=cmd_list_info)

    p4 = sub.add_parser("campaigns", help="Per-issue report (sent campaigns) for a list")
    p4.add_argument("--list", required=True)
    p4.add_argument("--since", default=None, help="Only campaigns sent on/after this ISO date, e.g. 2026-01-01")
    p4.add_argument("--before", default=None, help="Only campaigns sent before this ISO date")
    p4.add_argument("--provisional-days", type=int, default=14,
                    help="Flag issues sent fewer than N days ago as provisional (default 14)")
    p4.add_argument("--json", action="store_true", help="Output JSON instead of CSV")
    p4.set_defaults(func=cmd_campaigns)

    args = ap.parse_args()
    api_key, dc = load_creds(args.key)
    args.func(args, dc, api_key)


if __name__ == "__main__":
    main()
