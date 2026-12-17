# Meta Winning Ads (EU DSA Reach) -> MX-Verified B2B Leads Starter Kit

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-bryanphandhy-meta-ads-b2b-leads-n8n-mcp-starter-68a59031/badge.svg)](https://www.tensorblock.co/mcp/servers/github-bryanphandhy-meta-ads-b2b-leads-n8n-mcp-starter-68a59031)
[![Free Live Sandbox](https://img.shields.io/badge/ApexFetch.cv-Free%20Live%20Sandbox-38bdf8?style=flat-square)](https://apexfetch.cv/tools/ad-spy.html)

> **Try Live (No Login):** Test Meta Ad Library, Google Ads Transparency, YouTube transcripts, and DNS MX email checks in your browser at **[https://apexfetch.cv](https://apexfetch.cv/)** ([Free Ad Spy Tool](https://apexfetch.cv/tools/ad-spy.html) | [Free B2B MX Checker](https://apexfetch.cv/tools/b2b-mx-checker.html) | [API Comparison Guide](https://apexfetch.cv/alternatives/meta-google-ads-api.html)).

> **1-Command AI Agent Plugin (Claude Code, Cursor, Gemini CLI & `skills.sh`):** Install all ApexFetch Actors at once via [`bryanphandhy/apexfetch-agent-tools`](https://github.com/bryanphandhy/apexfetch-agent-tools) (`npx skills add bryanphandhy/apexfetch-agent-tools` or `gemini extensions install https://github.com/bryanphandhy/apexfetch-agent-tools`).

> **MIT-licensed n8n workflow, Claude/Cursor MCP config, standalone Python FastMCP server, Python chaining script & real Apify Cloud benchmark dataset** by **ApexFetch Studio** linking **[Facebook Ads & Meta Ad Library Scraper](https://apify.com/apexfetch/meta-ad-library-winning-ads-scraper)** directly into **[Website Email Scraper & B2B Contact Extractor](https://apify.com/apexfetch/b2b-website-leads-contact-enricher)** (plus **[Google Ads Transparency Center Scraper & API](https://apify.com/apexfetch/google-ads-transparency-scraper)**).

> **Prefer Standard REST APIs?** All ApexFetch tools — including **Meta Ad Library**, **Facebook Video Ads Transcript & 3s Hooks**, **B2B Email MX Enricher**, **Google Ads Transparency**, **Instagram Reels Transcript**, and **TikTok Transcript** — are also live on **[RapidAPI](https://rapidapi.com/search?term=ApexFetch&sortBy=ByRelevance)**, **[ZylaLabs (+ MCP)](https://zylalabs.com/api-marketplace/social+media+%26+networking/meta+ad+library+winning+ads+eu+reach+api/16714)**, and **[api.market](https://api.market/store/apexfetch)**.

<p align="center">
  <img src="https://apify-image-uploads-prod.s3.us-east-1.amazonaws.com/xsn96UgvWXEabNl0M-actor-ZjDVb8cvn9SX3CHcu-bFbCLhaPxI-winning_ads_preview.png" alt="Meta Winning Ads & EU DSA Reach Preview" width="49%" />
  <img src="https://apify-image-uploads-prod.s3.us-east-1.amazonaws.com/xsn96UgvWXEabNl0M-actor-co6odmD5CTgnovU5m-QvAfDP8ydc-b2b_leads_preview.png" alt="B2B Website Leads & MX Verification Preview" width="49%" />
</p>

## Why Agencies & Growth Engineers Chain These 256 MB Actors

Most outbound teams struggle with two broken workflows:
1. **Raw Meta Ad Library scrapers** overshoot `maxAds`, bill for inactive ads, return `euTotalReach: null` on EU advertisers, and lack longevity/winner scoring.
2. **Generic B2B email scrapers** burn credits on dead domains, miss obfuscated emails, return unverified addresses without MX/SPF/DMARC checks, and trigger false-positive tech stack labels.

This starter kit chains lightweight **256 MB Apify Actors** (zero login required, strict hard caps, `$0` charged on filtered/inactive items):

| Pipeline Stage | Actor / API | Measured Cloud Benchmark | Pricing (6-Tier PPE) |
| :--- | :--- | :--- | :--- |
| **1. Winning Ads + EU Reach** | [Facebook Ads & Meta Ad Library Scraper](https://apify.com/apexfetch/meta-ad-library-winning-ads-scraper) | `45` active ads, **`45/45` EU DSA Reach** (`2.03M` peak reach), `35` landing pages in `46.6s` (`82.5 MB` RAM) | `$0.60` → `$0.42` / 1K ads (`$0` on inactive) |
| **2. MX-Verified B2B Leads** | [Website Email Scraper & B2B Contact Extractor](https://apify.com/apexfetch/b2b-website-leads-contact-enricher) | `8` chained advertisers in **`9.8s`** (`77.3 MB` RAM); `11` SaaS/E-Com domains in `19.2s` (`86.1 MB` RAM) | `$2.50` → `$1.75` / 1K domains + `$2.00` ONLY when verified email found |
| **3. Google & YouTube Ads** | [Google Ads Transparency Center Scraper & API](https://apify.com/apexfetch/google-ads-transparency-scraper) | `20` EU ads + full Search/YouTube/Shopping reach & targeting in **`5.5s`** (`68 MB` RAM) | `$1.50` → `$1.00` / 1K ads (`$0` on filtered) |
| **4. Video Ad Spoken Hooks** | [Facebook Video Ads Transcript API on RapidAPI](https://rapidapi.com/Tr%C3%ADPhanMinh/api/apexfetch-facebook-video-ads-transcript-api) | Transcribes active Meta video ads + 3s hooks & EU DSA reach in JSON | Freemium (`20` free/mo → Pro/Ultra) |

## What's Inside This Repo

- **[`mcp/apify_meta_b2b_mcp.py`](mcp/apify_meta_b2b_mcp.py)** — Standalone MIT Python FastMCP server (`compare_meta_brands`, `search_meta_winning_ads`, `enrich_b2b_domain`, `chain_meta_ads_to_b2b_leads`).
- **[`n8n/meta_ads_to_b2b_verified_leads.json`](n8n/meta_ads_to_b2b_verified_leads.json)** — 1-click importable n8n automation: weekly schedule -> discover new winning Meta ads (`onlyNewSinceLastRun: true`) -> enrich advertiser domains into MX-verified outreach rows.
- **[`mcp/claude_cursor_mcp.json`](mcp/claude_cursor_mcp.json)** — Paste directly into Claude Desktop, Cursor, or Antigravity to query live Meta/Google competitor ads & enrich B2B websites from chat.
- **[`examples/meta_ads_to_b2b_leads.py`](examples/meta_ads_to_b2b_leads.py)** — Zero-dependency Python 3 script demonstrating 1-click signed Dataset chaining from Actor #2 -> Actor #3.
- **[`reports/META_ADS_TO_B2B_LEADS_BENCHMARK_REPORT.md`](reports/META_ADS_TO_B2B_LEADS_BENCHMARK_REPORT.md)** — Full empirical benchmark report from live Apify Cloud runs (`60,334,100` combined EU reach across `45` ads + `19` enriched B2B domains).
- **[`data/`](data/)** — Clean flat JSONL benchmark files (`meta_winning_ads_benchmark.jsonl` & `b2b_advertiser_enrichment_benchmark.jsonl`), also mirrored on Hugging Face (`bryanphandhy/meta-winning-ads-eu-reach-b2b-benchmark`).

## 1-Line Live Standby API Examples (AI Agents & `curl`)

```bash
# Compare Nike vs Adidas active Meta ads & live EU DSA Reach in Markdown
curl -H "Authorization: Bearer $APIFY_TOKEN" \
  "https://apexfetch--meta-ad-library-winning-ads-scraper.apify.actor/compare?brands=Nike,Adidas&country=DE&maxAds=5&format=md"

# Pull Google Ads Transparency EU Reach & Winning Ads in Markdown
curl -H "Authorization: Bearer $APIFY_TOKEN" \
  "https://apexfetch--google-ads-transparency-scraper.apify.actor/?query=nike.com&region=DE&maxAds=5&format=md"

# Enrich any B2B domain with live MX/SPF/DMARC + 36 tech/ad-pixel signals in Markdown
curl -H "Authorization: Bearer $APIFY_TOKEN" \
  "https://apexfetch--b2b-website-leads-contact-enricher.apify.actor/enrich?domain=apify.com&format=md"
```

## Pre-Configured 1-Click Apify Showcase Tasks

- [Meta Winning Ads Finder (30+ Days Active)](https://apify.com/apexfetch/meta-ad-library-winning-ads-scraper/tasks/meta-winning-ads-finder)
- [EU Facebook Ads Reach Tracker (DSA Transparency)](https://apify.com/apexfetch/meta-ad-library-winning-ads-scraper/tasks/eu-facebook-ads-reach-tracker)
- [Shopify Competitor Ads Spy](https://apify.com/apexfetch/meta-ad-library-winning-ads-scraper/tasks/shopify-competitor-ads-spy)
- [B2B Verified Email Finder & MX Checker](https://apify.com/apexfetch/b2b-website-leads-contact-enricher/tasks/b2b-verified-email-finder)
- [Shopify & E-Commerce Brand Leads Enricher](https://apify.com/apexfetch/b2b-website-leads-contact-enricher/tasks/shopify-ecommerce-leads-enricher)
- [Paid Advertisers B2B Lead Filter (Meta/Google Pixels)](https://apify.com/apexfetch/b2b-website-leads-contact-enricher/tasks/paid-advertisers-b2b-lead-filter)
- [Google Winning Ads Finder (30+ Days Active)](https://apify.com/apexfetch/google-ads-transparency-scraper/tasks/google-winning-ads-finder)
- [EU Google Ads Reach & Targeting Tracker](https://apify.com/apexfetch/google-ads-transparency-scraper/tasks/eu-google-ads-reach-tracker)
- [YouTube Video Ads Transparency Spy](https://apify.com/apexfetch/google-ads-transparency-scraper/tasks/youtube-video-ads-spy)

> **Free Tier Note:** Try the live no-login sandbox at [https://apexfetch.cv](https://apexfetch.cv/). Apify provides `$5/month` in free platform credits, and all APIs are also available on [RapidAPI](https://rapidapi.com/search?term=ApexFetch&sortBy=ByRelevance), [ZylaLabs](https://zylalabs.com/api-marketplace/social+media+%26+networking/meta+ad+library+winning+ads+eu+reach+api/16714), and [api.market](https://api.market/store/apexfetch) with free starter tiers.
