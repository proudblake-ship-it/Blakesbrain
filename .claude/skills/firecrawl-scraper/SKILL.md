---
name: firecrawl-scraper
description: Deep web scraping, crawling, structured data extraction, and website analysis using Firecrawl. Use when the user says "scrape", "crawl", "extract data from website", "get content from URL", "analyze this website", "pull data from", "research this company's site", or needs to read/parse web pages at scale.
---

# Firecrawl Web Scraper

Scrape, crawl, map, and extract structured data from any website using the Firecrawl API.

## When to Use

- **Scrape a single page** — get clean markdown content from any URL
- **Crawl an entire site** — follow links and scrape all pages under a domain
- **Map a site** — discover all URLs on a domain without scraping content
- **Extract structured data** — pull specific fields (prices, reviews, contacts) from pages using a schema
- **Competitive research** — analyze competitor websites, pricing pages, service listings
- **Lead research** — scrape a prospect's website before outreach
- **Content gathering** — pull blog posts, documentation, or product data

## Available Tools

Uses the Firecrawl MCP server. Available operations:

| Tool | Purpose | When to Use |
|------|---------|-------------|
| `firecrawl_scrape` | Scrape a single URL → clean markdown | Reading one page, getting page content |
| `firecrawl_crawl` | Crawl entire site → all pages as markdown | Full site analysis, content audit |
| `firecrawl_map` | Map all URLs on a domain | Discovering site structure, finding specific pages |
| `firecrawl_extract` | Extract structured JSON from URLs using a schema | Pulling specific data points (prices, names, contacts) |
| `firecrawl_search` | Search the web and scrape results | Finding pages about a topic, then reading them |

## Usage Patterns

### 1. Scrape a Single Page

Best for reading a specific URL — blog post, about page, pricing page.

```
Use firecrawl_scrape on https://example.com/about
```

Returns clean markdown with the page content, stripped of navigation, ads, and boilerplate.

**Options:**
- `formats: ["markdown"]` — default, clean text
- `formats: ["html"]` — raw HTML
- `formats: ["screenshot"]` — capture a screenshot
- `onlyMainContent: true` — strip headers/footers (default)

### 2. Crawl an Entire Website

Best for comprehensive site analysis — pulls all pages.

```
Use firecrawl_crawl on https://example.com with limit: 20
```

**Options:**
- `limit` — max pages to crawl (default 10, set higher for full sites)
- `maxDepth` — how many links deep to follow
- `includePaths` — only crawl matching paths (e.g., ["/blog/*"])
- `excludePaths` — skip matching paths (e.g., ["/admin/*"])

### 3. Map a Website

Best for discovering what's on a site before deciding what to scrape.

```
Use firecrawl_map on https://example.com
```

Returns a list of all discoverable URLs. Use this first, then scrape specific pages of interest.

### 4. Extract Structured Data

Best for pulling specific data points from one or more URLs using a JSON schema.

```
Use firecrawl_extract on these URLs with this schema:
{
  "business_name": "string",
  "phone": "string",
  "email": "string",
  "services": ["string"],
  "address": "string"
}
```

**Use cases:**
- Extract business contact info from a website
- Pull product data (name, price, reviews) from e-commerce pages
- Gather competitor pricing from multiple sites
- Extract team member info from about pages

### 5. Search + Scrape

Best for finding relevant pages on a topic, then reading them.

```
Use firecrawl_search for "best plumbers in Auckland" with limit: 5
```

Returns search results with scraped content from each result page.

## Workflow Examples

### Prospect Research (Before Outreach)
1. `firecrawl_map` the prospect's domain → find all pages
2. `firecrawl_scrape` their homepage, about, and services pages
3. Summarize: what they do, who they serve, what's missing from their site
4. Use insights to personalize outreach

### Competitive Analysis
1. `firecrawl_extract` competitor pricing pages with a schema for plans/prices
2. Compare pricing, features, positioning
3. Generate a comparison table or report

### Content Research
1. `firecrawl_search` for a topic
2. `firecrawl_scrape` the top 5 results
3. Synthesize findings into a summary or brief

### Website Audit
1. `firecrawl_map` the site → get all URLs
2. `firecrawl_crawl` with `limit: 50` → get all content
3. Analyze: missing pages, thin content, broken structure, SEO issues

## Setup

Requires a Firecrawl API key. Add to `.env`:

```
FIRECRAWL_API_KEY=fc-your-key-here
```

And configure in `.mcp.json`:

```json
{
  "mcpServers": {
    "firecrawl": {
      "command": "npx",
      "args": ["-y", "firecrawl-mcp"],
      "env": {
        "FIRECRAWL_API_KEY": "${FIRECRAWL_API_KEY}"
      }
    }
  }
}
```

**Free tier:** 500 credits/month (1 credit = 1 page scrape). Paid plans from $19/mo for 3,000 credits.

## Best Practices

- **Map first, scrape second** — don't blindly crawl. Map the site, identify the pages you need, then scrape those specifically.
- **Use extract for structured data** — don't scrape and parse manually. Define a JSON schema and let Firecrawl extract the fields.
- **Set crawl limits** — always set a `limit` when crawling to avoid burning credits on large sites.
- **Use `onlyMainContent: true`** — strips nav, footer, sidebar noise. Cleaner results.
- **Cache results** — save scraped content to `data/` or `reference/` so you don't re-scrape the same pages.

## Output

Save scraped/extracted data to:
- `data/scrapes/` — raw scraped content
- `data/extracts/` — structured JSON extractions
- `reference/research/` — research summaries and competitive analysis
