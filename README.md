# Meta Winning Ads (EU DSA Reach) -> MX-Verified B2B Leads Starter Kit

> **MIT-licensed n8n workflow, Claude/Cursor MCP config, Python chaining script & real Apify Cloud benchmark dataset** linking **[Meta Ad Library & Winning Ads Scraper](https://apify.com/contemporary_bluesky/meta-ad-library-winning-ads-scraper)** directly into **[B2B Website Leads, Verified Emails & Tech Stack Enricher](https://apify.com/contemporary_bluesky/b2b-website-leads-contact-enricher)**.

<p align="center">
  <img src="https://apify-image-uploads-prod.s3.us-east-1.amazonaws.com/xsn96UgvWXEabNl0M-actor-ZjDVb8cvn9SX3CHcu-bFbCLhaPxI-winning_ads_preview.png" alt="Meta Winning Ads & EU DSA Reach Preview" width="49%" />
  <img src="https://apify-image-uploads-prod.s3.us-east-1.amazonaws.com/xsn96UgvWXEabNl0M-actor-co6odmD5CTgnovU5m-QvAfDP8ydc-b2b_leads_preview.png" alt="B2B Website Leads & MX Verification Preview" width="49%" />
</p>

## Why Agencies & Growth Engineers Chain These Two 256 MB Actors

Most outbound teams struggle with two broken workflows:
1. **Raw Meta Ad Library scrapers** overshoot `maxAds`, bill for inactive ads, return `euTotalReach: null` on EU advertisers, and lack longevity/winner scoring.
2. **Generic B2B email scrapers** burn credits on dead domains, miss obfuscated emails, return unverified addresses without MX/SPF/DMARC checks, and trigger false-positive tech stack labels.

This starter kit chains two lightweight **256 MB Apify Actors** (zero login required, strict hard caps, `$0` charged on filtered/inactive items):

| Pipeline Stage | Actor / Showcase Task | Measured Cloud Benchmark | Pricing (6-Tier PPE) |
| :--- | :--- | :--- | :--- |
| **1. Winning Ads + EU Reach** | [Meta Ad Library & Winning Ads Scraper](https://apify.com/contemporary_bluesky/meta-ad-library-winning-ads-scraper) | `45` active ads, **`45/45` EU DSA Reach** (`60.3M` combined reach, `38/45` running 30+ days), `35` landing pages in `46.6s` (`82.5 MB` RAM) | `$0.60` → `$0.42` / 1K ads (`$0` on inactive) |
| **2. MX-Verified B2B Leads** | [B2B Website Leads & Tech Stack Enricher](https://apify.com/contemporary_bluesky/b2b-website-leads-contact-enricher) | `8` chained advertisers in **`9.8s`** (`77.3 MB` RAM); `11` SaaS/E-Com domains in `19.2s` (`86.1 MB` RAM) | `$2.50` → `$1.75` / 1K domains + `$2.00` ONLY when verified email found |

## What's Inside This Repo

- **[`n8n/meta_ads_to_b2b_verified_leads.json`](n8n/meta_ads_to_b2b_verified_leads.json)** — 1-click importable n8n automation: weekly schedule -> discover new winning Meta ads (`onlyNewSinceLastRun: true`) -> enrich advertiser domains into MX-verified outreach rows.
- **[`mcp/claude_cursor_mcp.json`](mcp/claude_cursor_mcp.json)** — Paste directly into Claude Desktop, Cursor, or Antigravity to query live Meta competitor ads & enrich B2B websites from chat.
- **[`examples/meta_ads_to_b2b_leads.py`](examples/meta_ads_to_b2b_leads.py)** — Zero-dependency Python 3 script demonstrating 1-click signed Dataset chaining from Actor #2 -> Actor #3.
- **[`reports/META_ADS_TO_B2B_LEADS_BENCHMARK_REPORT.md`](reports/META_ADS_TO_B2B_LEADS_BENCHMARK_REPORT.md)** — Full empirical benchmark report from live Apify Cloud runs (`60,334,100` combined EU reach across `45` ads + `19` enriched B2B domains).
- **Open Hugging Face Dataset (MIT):** https://huggingface.co/datasets/bryanphandhy/meta-winning-ads-eu-reach-b2b-benchmark

## 1-Line Live Standby API Examples (AI Agents & `curl`)

```bash
# Compare Nike vs Adidas active ads & live EU DSA Reach in Markdown
curl -H "Authorization: Bearer $APIFY_TOKEN" \
  "https://contemporary-bluesky--meta-ad-library-winning-ads-scraper.apify.actor/compare?brands=Nike,Adidas&country=DE&maxAds=5&format=md"

# Enrich any B2B domain with live MX/SPF/DMARC + 36 tech/ad-pixel signals in Markdown
curl -H "Authorization: Bearer $APIFY_TOKEN" \
  "https://contemporary-bluesky--b2b-website-leads-contact-enricher.apify.actor/enrich?domain=apify.com&format=md"
```

## Pre-Configured 1-Click Apify Showcase Tasks

- [Meta Winning Ads Finder (30+ Days Active)](https://apify.com/contemporary_bluesky/meta-ad-library-winning-ads-scraper/tasks/meta-winning-ads-finder)
- [EU Facebook Ads Reach Tracker (DSA Transparency)](https://apify.com/contemporary_bluesky/meta-ad-library-winning-ads-scraper/tasks/eu-facebook-ads-reach-tracker)
- [Shopify Competitor Ads Spy](https://apify.com/contemporary_bluesky/meta-ad-library-winning-ads-scraper/tasks/shopify-competitor-ads-spy)
- [B2B Verified Email Finder & MX Checker](https://apify.com/contemporary_bluesky/b2b-website-leads-contact-enricher/tasks/b2b-verified-email-finder)
- [Shopify & E-Commerce Brand Leads Enricher](https://apify.com/contemporary_bluesky/b2b-website-leads-contact-enricher/tasks/shopify-ecommerce-leads-enricher)
- [Paid Advertisers B2B Lead Filter (Meta/Google Pixels)](https://apify.com/contemporary_bluesky/b2b-website-leads-contact-enricher/tasks/paid-advertisers-b2b-lead-filter)

> **Free Tier Note:** Apify provides `$5/month` in free platform credits — enough to test thousands of Meta ads and B2B domains before spending anything.
