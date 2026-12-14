#!/usr/bin/env python3
"""Standalone MIT MCP Server for Meta Winning Ads (EU DSA Reach) & MX-Verified B2B Website Leads.

Connects Claude Desktop, Cursor, Windsurf, or any MCP client to lightweight 256 MB ApexFetch Apify Actors
via Apify's public Standby & REST APIs (requires APIFY_TOKEN env var; free $5/mo Apify credit supported).

Install:
    pip install mcp httpx
Run:
    export APIFY_TOKEN="your_apify_token"
    python mcp/apify_meta_b2b_mcp.py
"""
from __future__ import annotations

import json
import os
import time
import urllib.parse

import httpx
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("apify-meta-ads-b2b-leads")

META_ACTOR = "apexfetch~meta-ad-library-winning-ads-scraper"
B2B_ACTOR = "apexfetch~b2b-website-leads-contact-enricher"
GOOGLE_ADS_ACTOR = "apexfetch~google-ads-transparency-scraper"
META_STANDBY = "https://apexfetch--meta-ad-library-winning-ads-scraper.apify.actor"
B2B_STANDBY = "https://apexfetch--b2b-website-leads-contact-enricher.apify.actor"
GOOGLE_ADS_STANDBY = "https://apexfetch--google-ads-transparency-scraper.apify.actor"


def _token() -> str:
    tok = os.environ.get("APIFY_TOKEN", "").strip()
    if not tok:
        raise ValueError("Missing APIFY_TOKEN environment variable (get $5/mo free at https://apify.com).")
    return tok


def _headers() -> dict[str, str]:
    return {"Authorization": f"Bearer {_token()}", "Content-Type": "application/json"}


@mcp.tool()
def compare_meta_brands(brands: str = "Nike,Adidas", country: str = "DE", max_ads: int = 5) -> str:
    """Compare active Meta Ad Library creatives, longevity, and live EU DSA Reach across comma-separated brands."""
    qs = urllib.parse.urlencode({"brands": brands, "country": country, "maxAds": max(1, min(30, max_ads)), "format": "md"})
    with httpx.Client(timeout=60) as client:
        r = client.get(f"{META_STANDBY}/compare?{qs}", headers=_headers())
        r.raise_for_status()
        return r.text


@mcp.tool()
def search_meta_winning_ads(
    query: str,
    country: str = "DE",
    min_days_running: int = 14,
    max_ads: int = 15,
    enrich_landing_pages: bool = False,
) -> str:
    """Search active Meta Ad Library ads filtered by longevity (winning ads), live EU DSA Reach, and optional landing-page tech."""
    payload = {
        "query": query,
        "country": country,
        "activeStatus": "active",
        "minDaysRunning": max(0, min_days_running),
        "maxAds": max(1, min(200, max_ads)),
        "includeEuTransparency": True,
        "enrichLandingPages": enrich_landing_pages,
    }
    with httpx.Client(timeout=180) as client:
        r = client.post(
            f"https://api.apify.com/v2/acts/{META_ACTOR}/run-sync-get-dataset-items?memory=256",
            headers=_headers(),
            json=payload,
        )
        r.raise_for_status()
        return json.dumps(r.json(), indent=2, ensure_ascii=False)


@mcp.tool()
def search_google_ads_transparency(
    query: str = "nike.com",
    region: str = "DE",
    ad_format: str = "ALL",
    min_days_running: int = 0,
    max_ads: int = 10,
) -> str:
    """Pull active Google Search, YouTube & Shopping ads with official EU/EEA impression reach, surface breakdown & Winning Ad scores."""
    qs = urllib.parse.urlencode({
        "query": query.strip(),
        "region": region.upper(),
        "adFormat": ad_format.upper(),
        "minDaysRunning": max(0, min_days_running),
        "maxAds": max(1, min(50, max_ads)),
        "format": "md",
    })
    with httpx.Client(timeout=60) as client:
        r = client.get(f"{GOOGLE_ADS_STANDBY}/?{qs}", headers=_headers())
        r.raise_for_status()
        return r.text


@mcp.tool()
def enrich_b2b_domain(domain: str) -> str:
    """Enrich any company domain with role-ranked B2B emails, live DNS MX/SPF/DMARC verification, and 36 ad-pixel/tech signals."""
    qs = urllib.parse.urlencode({"domain": domain.strip(), "format": "md"})
    with httpx.Client(timeout=45) as client:
        r = client.get(f"{B2B_STANDBY}/enrich?{qs}", headers=_headers())
        r.raise_for_status()
        return r.text


@mcp.tool()
def chain_meta_ads_to_b2b_leads(
    query: str = "Shopify",
    country: str = "DE",
    min_days_running: int = 14,
    max_ads: int = 20,
    only_with_emails: bool = False,
) -> str:
    """End-to-end B2B lead pipeline: find active Meta advertisers running winning ads, then enrich their domains with MX-verified emails & pixels."""
    with httpx.Client(timeout=180) as client:
        run_resp = client.post(
            f"https://api.apify.com/v2/acts/{META_ACTOR}/runs?memory=256",
            headers=_headers(),
            json={
                "query": query,
                "country": country,
                "activeStatus": "active",
                "minDaysRunning": max(0, min_days_running),
                "maxAds": max(1, min(100, max_ads)),
                "includeEuTransparency": True,
                "enrichLandingPages": False,
            },
        )
        run_resp.raise_for_status()
        run_data = run_resp.json()["data"]
        rid = run_data["id"]
        while run_data["status"] not in ("SUCCEEDED", "FAILED", "ABORTED", "TIMED-OUT"):
            time.sleep(3)
            run_data = client.get(f"https://api.apify.com/v2/actor-runs/{rid}", headers=_headers()).json()["data"]
        if run_data["status"] != "SUCCEEDED":
            return json.dumps({"ok": False, "error": f"Meta Ads run ended with status {run_data['status']}"})
        signed_url = (run_data.get("output") or {}).get("winningAds") or ""
        if not signed_url:
            return json.dumps({"ok": False, "error": "No signed dataset output URL available."})

        leads_resp = client.post(
            f"https://api.apify.com/v2/acts/{B2B_ACTOR}/run-sync-get-dataset-items?memory=256",
            headers=_headers(),
            json={
                "inputDatasetId": signed_url,
                "maxDomains": max(1, min(100, max_ads)),
                "verifyMxRecords": True,
                "detectTechAndPixels": True,
                "onlyWithEmails": only_with_emails,
            },
        )
        leads_resp.raise_for_status()
        return json.dumps(leads_resp.json(), indent=2, ensure_ascii=False)


if __name__ == "__main__":
    mcp.run()
