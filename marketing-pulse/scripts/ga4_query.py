#!/usr/bin/env python3
"""
Query the GA4 Data API for the company website.

Setup (one-time, see chat for full steps):
  1. GCP project with the "Google Analytics Data API" enabled.
  2. A service account in that project, with a downloaded JSON key.
  3. That service account added as a Viewer on the GA4 property in
     GA4 Admin -> Property Access Management.
  4. Either set the environment variable GOOGLE_APPLICATION_CREDENTIALS
     to the key file's path, or pass --key <path> on every call.

Usage examples:
  # Monthly unique visitors for the whole of 2026 so far
  python ga4_query.py --property 123456789 \
      --start 2026-01-01 --end today \
      --dimensions "yearMonth" --metrics "activeUsers,sessions,screenPageViews"

  # Traffic by source/medium for a specific date range (e.g. around an event)
  python ga4_query.py --property 123456789 \
      --start 2026-06-20 --end 2026-06-27 \
      --dimensions "date,sessionSource,sessionMedium" \
      --metrics "sessions,activeUsers"

  # Traffic attributed to a tagged campaign (e.g. the Payment & Banking partnership)
  python ga4_query.py --property 123456789 \
      --start 2026-01-01 --end today \
      --dimensions "date,sessionCampaignName" \
      --metrics "sessions,activeUsers" \
      --filter "sessionCampaignName==pnb-contentpartnership-2026"

Notes:
  - --start/--end accept YYYY-MM-DD, or GA4's relative keywords
    (today, yesterday, NdaysAgo).
  - --filter is a simple `dimension==value` string filter (exact match)
    on the first dimension it matches; for anything more complex, ask
    Claude to extend this script rather than hand-editing the request
    JSON, since the API's filter expression objects are verbose.
  - Output is CSV to stdout by default; pass --json for raw JSON instead.
"""
import argparse
import csv
import json
import sys

from google.analytics.data_v1beta import BetaAnalyticsDataClient
from google.analytics.data_v1beta.types import (
    DateRange,
    Dimension,
    Metric,
    RunReportRequest,
    Filter,
    FilterExpression,
)
from google.oauth2 import service_account


def build_client(key_path):
    if key_path:
        creds = service_account.Credentials.from_service_account_file(key_path)
        return BetaAnalyticsDataClient(credentials=creds)
    # Falls back to GOOGLE_APPLICATION_CREDENTIALS env var if --key omitted.
    return BetaAnalyticsDataClient()


def build_filter(filter_str):
    if not filter_str:
        return None
    if "==" not in filter_str:
        raise ValueError('--filter must look like dimensionName==value')
    dim, value = filter_str.split("==", 1)
    return FilterExpression(
        filter=Filter(
            field_name=dim.strip(),
            string_filter=Filter.StringFilter(value=value.strip()),
        )
    )


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--property", required=True, help="Numeric GA4 property id (no 'properties/' prefix)")
    ap.add_argument("--start", required=True, help="Start date: YYYY-MM-DD, 'today', 'yesterday', or 'NdaysAgo'")
    ap.add_argument("--end", required=True, help="End date: same formats as --start")
    ap.add_argument("--dimensions", default="date", help="Comma-separated GA4 dimension names")
    ap.add_argument("--metrics", default="activeUsers,sessions,screenPageViews", help="Comma-separated GA4 metric names")
    ap.add_argument("--filter", default=None, help="Optional simple 'dimension==value' filter")
    ap.add_argument("--key", default=None, help="Path to the service-account JSON key (else uses GOOGLE_APPLICATION_CREDENTIALS)")
    ap.add_argument("--json", action="store_true", help="Print raw JSON instead of CSV")
    args = ap.parse_args()

    client = build_client(args.key)

    dims = [Dimension(name=d.strip()) for d in args.dimensions.split(",") if d.strip()]
    mets = [Metric(name=m.strip()) for m in args.metrics.split(",") if m.strip()]

    request = RunReportRequest(
        property=f"properties/{args.property}",
        date_ranges=[DateRange(start_date=args.start, end_date=args.end)],
        dimensions=dims,
        metrics=mets,
        dimension_filter=build_filter(args.filter),
        limit=100000,
    )

    response = client.run_report(request)

    dim_names = [h.name for h in response.dimension_headers]
    met_names = [h.name for h in response.metric_headers]
    rows = []
    for row in response.rows:
        record = {}
        for i, dv in enumerate(row.dimension_values):
            record[dim_names[i]] = dv.value
        for i, mv in enumerate(row.metric_values):
            record[met_names[i]] = mv.value
        rows.append(record)

    if args.json:
        json.dump(rows, sys.stdout, indent=2)
        print()
        return

    if not rows:
        print("(no rows returned)", file=sys.stderr)
        return

    writer = csv.DictWriter(sys.stdout, fieldnames=dim_names + met_names)
    writer.writeheader()
    writer.writerows(rows)


if __name__ == "__main__":
    main()
