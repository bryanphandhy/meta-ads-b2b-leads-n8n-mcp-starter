#!/usr/bin/env python3
"""Chain Meta Ad Library Winning Ads -> MX-Verified B2B Leads in 25 lines (Apify REST API).

Usage:
    export APIFY_TOKEN="your_apify_token"
    python examples/meta_ads_to_b2b_leads.py "Shopify" DE 30
"""
from __future__ import annotations
import os, sys, time, json, urllib.request

TOKEN = os.environ.get("APIFY_TOKEN", "")
if not TOKEN:
    raise SystemExit("Set APIFY_TOKEN env var first (get $5/mo free at https://apify.com).")

QUERY = sys.argv[1] if len(sys.argv) > 1 else "Shopify"
COUNTRY = sys.argv[2] if len(sys.argv) > 2 else "DE"
MAX_ADS = int(sys.argv[3]) if len(sys.argv) > 3 else 25


def api(method: str, url: str, body: dict | None = None):
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = urllib.request.Request(url, data=data, method=method, headers={
        "Authorization": f"Bearer {TOKEN}",
        "Content-Type": "application/json",
    })
    with urllib.request.urlopen(req, timeout=180) as r:
        return json.loads(r.read().decode("utf-8"))


# Step 1: Discover active Winning Meta Ads with EU DSA Reach (hard-capped, $0 on inactive)
print(f"[1/2] Running Meta Winning Ads Scraper for {QUERY!r} ({COUNTRY}, maxAds={MAX_ADS})...")
run1 = api(
    "POST",
    "https://api.apify.com/v2/acts/contemporary_bluesky~meta-ad-library-winning-ads-scraper/runs?memory=256",
    {
        "query": QUERY,
        "country": COUNTRY,
        "activeOnly": True,
        "minDaysRunning": 14,
        "maxAds": MAX_ADS,
        "fetchEuTransparency": True,
        "enrichLandingPages": True,
    },
)["data"]
while run1["status"] not in ("SUCCEEDED", "FAILED", "ABORTED", "TIMED-OUT"):
    time.sleep(3)
    run1 = api("GET", f"https://api.apify.com/v2/actor-runs/{run1['id']}")["data"]
if run1["status"] != "SUCCEEDED":
    raise SystemExit(f"Meta Ads run failed: {run1['status']}")

signed_url = run1["output"]["winningAds"]
print("    -> Done! Chaining signed dataset into B2B Leads Enricher...")

# Step 2: Chain 1-click into B2B Website Leads & MX Email Enricher
leads = api(
    "POST",
    "https://api.apify.com/v2/acts/contemporary_bluesky~b2b-website-leads-contact-enricher/run-sync-get-dataset-items?memory=256",
    {
        "inputDatasetId": signed_url,
        "maxDomains": 25,
        "verifyMxRecords": True,
        "detectTechAndPixels": True,
        "onlyWithEmails": False,
    },
)
print(f"[2/2] Enriched {len(leads)} active Meta advertiser domains:")
for row in sorted(leads, key=lambda x: -int(x.get("b2bLeadQualityScore") or 0))[:10]:
    print(
        f"  - {row.get('domain'):<24} | Score {row.get('b2bLeadQualityScore', 0):>3}/100 | "
        f"Email: {row.get('primaryEmail') or '-':<28} | MX: {row.get('emailProvider') or '-':<18} | "
        f"Store: {row.get('ecommercePlatform') or '-'}"
    )
