# Google News Scraper API: Python, JavaScript, n8n and MCP examples

Extract Google News headlines, **decoded direct publisher URLs (included free — no extra fee)**, publisher domains,
snippets, ISO-8601 publication timestamps and thumbnails across any country or language. No Google News API key, no
cookies, no 429 rate limits and no proxies to manage.

These examples call [Google News Scraper API (Python & n8n)](https://apify.com/miskic/google-news-scraper) on Apify,
which costs **$0.25 per 1,000 articles** on Starter (vs $2.00–$5.00 on top Google News actors, plus $0.001/search) with
3-route automatic failover. The free Apify plan ($5/month credit) covers ~18,000 articles.

## What you get

One row per news article:

| Field | Example |
|---|---|
| `articleId` | `"496dd7e422478255d066"` (stable dedup hash) |
| `title` | `"OpenAI unveils next-generation reasoning model"` |
| `url` | `"https://www.reuters.com/technology/..."` (decoded direct publisher URL) |
| `source` / `sourceDomain` | `"Reuters"` / `"reuters.com"` |
| `snippet` | Short article summary / lead paragraph excerpt |
| `publishedAt` / `publishedRaw` | `"2026-12-26T16:13:12.883Z"` / `"4 hours ago"` |
| `imageUrl` / `position` | Clean HTTP(S) thumbnail URL (or `null`) and result rank |
| `query` / `country` / `language` | Search metadata |

Real sample rows are in [sample-output.json](sample-output.json).

## Quick start

1. Create a free account at [apify.com](https://apify.com) and copy your API token from **Settings → API & Integrations**.
2. Pick an example:
   - [Python](python/run.py): scrapes past-7-days AI headlines, excludes PR wires and saves `news.csv`.
   - [JavaScript](javascript/run.mjs): runs a deduplicated brand-mention monitor (`onlyNew: true`) and prints new articles as JSON.
   - [n8n](n8n/workflow.json): hourly brand-mention news monitor ready for Slack or Sheets. Import with **Workflows → Import from file**.

### Python

```bash
pip install "apify-client>=3"
APIFY_TOKEN=your_token python python/run.py
```

### JavaScript

```bash
npm install apify-client
APIFY_TOKEN=your_token node javascript/run.mjs
```

### Any language, one HTTP call

```bash
curl -X POST "https://api.apify.com/v2/acts/miskic~google-news-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "queries": ["artificial intelligence"],
    "country": "us",
    "timeframe": "24h",
    "maxArticles": 25
  }'
```

### AI agents (MCP)

Connect Claude, ChatGPT, Cursor or any MCP client directly to this Actor:

```text
https://mcp.apify.com?tools=miskic/google-news-scraper
```

## Input

| Field | What it does | Example |
|---|---|---|
| `queries` / `topics` | Search queries, `site:` operators, or categories (`TECHNOLOGY`, `FINANCE`, `BUSINESS`…) | `["\"Your Brand\""]` / `["TECHNOLOGY"]` |
| `exactPhrase` / `excludeTerms` / `inTitleOnly` | Precision search operators ($0 filtered rows) | `"Series B"` / `["rumor"]` / `true` |
| `country` / `language` | Regional Google News edition (`us`, `gb`, `de`, `fr`, `hr`…) | `"us"` / `"en"` |
| `maxArticles` | Max articles per query (1–300; 50 on Free) | `50` |
| `timeframe` | Freshness window: `any`, `1h`, `24h`, `7d`, `30d`, `1y` | `"24h"` |
| `dateFrom` / `dateTo` | Exact ISO date window ($0 for filtered articles) | `"2026-12-01"` / `"2026-12-26"` |
| `includeSources` / `excludeSources` | Publisher allowlist or denylist ($0 filtered) | `["Reuters"]` / `["PR Newswire"]` |
| `extractFullText` | Optional paid add-on ($1.00/1K): return full article Markdown, word count & author | `true` |
| `onlyNew` / `monitorName` | Return only brand-new articles not seen in previous runs | `true` / `"brand-mentions-daily"` |

## Use cases

- **Real-time brand & PR monitoring:** schedule hourly runs with `onlyNew: true` to send every new headline once to Slack or a CRM.
- **Finance & market intelligence:** track earnings, M&A and regulatory headlines per country without paying $1/1K extra to decode Google News redirect URLs.
- **AI agent grounding (RAG / MCP):** pull clean direct publisher URLs, snippets and timestamps directly inside Claude, ChatGPT or LangGraph.

## FAQ

**Can I migrate from `lhotanova/google-news-scraper` or `data_xplorer/google-news-scraper-fast` without rewriting my input?**
Yes — `query`, `keywords`, `region_language`, `language` (`"DE:de"`), `maxItems`, `maxArticles`, `timeframe`,
`dateFrom` and `dateTo` work out of the box, with decoded publisher URLs included free. See the
[migration guide](https://ivanmiskicc.github.io/switch-from-google-news-scraper.html).

**Do filtered-out articles cost anything?** No — articles dropped by `timeframe`, `dateFrom`/`dateTo`,
`includeSources`, `excludeSources` or `onlyNew` cost $0.

## Links

- [Google News Scraper API on Apify](https://apify.com/miskic/google-news-scraper)
- [Migration guide from other Google News scrapers](https://ivanmiskicc.github.io/switch-from-google-news-scraper.html)
- [Amazon Reviews Scraper examples](https://github.com/ivanmiskicc/amazon-reviews-scraper-examples)
- [Google Shopping Scraper examples](https://github.com/ivanmiskicc/google-shopping-scraper-examples)
- [Telegram Channel Scraper examples](https://github.com/ivanmiskicc/telegram-channel-scraper-examples)
- [All scrapers & docs](https://ivanmiskicc.github.io)

MIT licensed examples. Questions: open an issue.
