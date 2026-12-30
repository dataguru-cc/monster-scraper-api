# Monster Scraper API

Scrape Monster with a JSON API. This repo has working Python examples for DataGuru's Monster scraper APIs: Monster Job Search and Monster Job Details.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0018 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Monster APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Monster Job Search](#monster-job-search) | Search Monster.com job listings by keyword and location and get matching jobs with titles, companies, locations, salaries, employment types, posting dates, summaries and apply links. | $0.0018 | [https://dataguru.cc/apis/monster-job-search/](https://dataguru.cc/apis/monster-job-search/) |
| [Monster Job Details](#monster-job-details) | Get the full details of a Monster.com job posting from its URL, including the job description, company, locations, salary, employment type, posting and expiry dates, and apply link. | $0.0018 | [https://dataguru.cc/apis/monster-job-details/](https://dataguru.cc/apis/monster-job-details/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/monster-scraper-api.git
cd monster-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py monster-job-search
```

## Examples

Every example covers all 2 Monster APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O monster.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Monster Job Search

Search Monster.com job listings by keyword and location and get matching jobs with titles, companies, locations, salaries, employment types, posting dates, summaries and apply links.

- Endpoint: `POST https://api.dataguru.cc/api/v1/monster/jobs/search`
- Price: $0.0018 per successful request ($1.80 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/monster-job-search/
- Documentation: https://dataguru.cc/documentation/monster-job-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of jobs to return (up to 20). Default: `20`. |
| `location` | string | no | US city, state or ZIP code to search around, e.g. "New York, NY". Leave empty to search all of the US. |
| `query` | string | yes | Job title, skill or keywords, e.g. "product manager" |

**Response fields:** `query`, `location`, `search_url`, `total_results`, `returned_results`, `results`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/monster/jobs/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "product manager"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "query": "product manager",
  "location": "United States",
  "search_url": "https://www.monster.com/jobs/search?q=product+manager&page=1",
  "total_results": 187597,
  "returned_results": 20,
  "results": [
    {
      "job_id": "ec2283ab-ae09-4b1b-ae5b-47e1f8757442",
      "title": "Product Manager - Category Merchandise (Truck-Jeep/Hot Rod Accessories/ Oil-Chemicals)",
      "url": "https://www.monster.com/job-openings/product-manager-category-merchandise-truck-jeep-hot-rod-accessories-oil-chemicals-watervliet-mi--ec2283ab-ae09-4b1b-ae5b-47e1f8757442",
      "company": "Lane Automotive",
      "location": "Watervliet, MI",
      "locations": [
        {
          "city": "Watervliet",
          "region": "MI",
          "country": "US",
          "display": "Watervliet, MI"
        }
      ],
      "employment_types": [
        "other"
      ],
      "date_posted": "2026-12-08T05:48:18.988Z",
      "date_recency": "7 days ago",
      "short_description": "Determine stocking levels for new and current SKUs and brands, using trend analysis, vendor input, and category insights to ensure the right products are available for customers. Lane Automotive Values: Integrity : Be g",
      "apply_url": "https://www.monster.com/job-openings/product-manager-category-merchandise-truck-jeep-hot-rod-accessories-oil-chemicals-watervliet-mi--ec2283ab-ae09-4b1b-ae5b-47e1f8757442"
    },
    {
      "job_id": "e7259868-d5c6-49f2-87fb-7231f45f6ee8",
      "title": "Technical Product Manager",
      "url": "https://www.monster.com/job-openings/technical-product-manager-weymouth-ma--e7259868-d5c6-49f2-87fb-7231f45f6ee8",
      "company": "Electroswitch Switches & Relays",
      "location": "Weymouth, MA",
      "locations": [
        {
          "city": "Weymouth",
          "region": "MA",
          "country": "US",
          "display": "Weymouth, MA"
        }
      ],
      "workplace_type": "ONSITE",
      "remote": "onsite",
      "employment_types": [
        "full time",
        "other"
      ],
      "date_posted": "2026-07-20T15:50:06.352Z",
      "date_recency": "4 months ago",
      "short_description": "Electroswitch is a leading provider of switching, monitoring, and control solutions for the power industry, serving the utility, industrial power, and defense markets worldwide. This role provides technical and commerci",
      "apply_url": "https://www.monster.com/job-openings/technical-product-manager-weymouth-ma--e7259868-d5c6-49f2-87fb-7231f45f6ee8"
    },
    {
      "job_id": "d764d9cb-bbcd-4a4b-80eb-86b2b5bf427e",
      "title": "Sr Manager Digital Product Management",
      "url": "https://www.monster.com/job-openings/sr-manager-digital-product-management-austin-tx--d764d9cb-bbcd-4a4b-80eb-86b2b5bf427e",
      "company": "Confidential",
      "location": "Austin, TX",
      "locations": [
        {
          "city": "Austin",
          "region": "TX",
          "country": "US",
          "display": "Austin, TX"
        }
      ],
      "workplace_type": "REMOTE",
      "remote": "remote",
      "employment_types": [
        "contract"
      ],
      "date_posted": "2026-12-02T21:45:58.108Z",
      "date_recency": "12 days ago",
      "short_description": "This is a hands-on delivery role: turning an approved offer and roadmap into coordinated, on-time delivery across the account open, money movement, trading, data delivery, statements, and service and operations workstre",
      "apply_url": "https://www.monster.com/job-openings/sr-manager-digital-product-management-austin-tx--d764d9cb-bbcd-4a4b-80eb-86b2b5bf427e"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Monster Job Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Monster Job Details

Get the full details of a Monster.com job posting from its URL, including the job description, company, locations, salary, employment type, posting and expiry dates, and apply link.

- Endpoint: `POST https://api.dataguru.cc/api/v1/monster/jobs/details`
- Price: $0.0018 per successful request ($1.80 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/monster-job-details/
- Documentation: https://dataguru.cc/documentation/monster-job-details/

The examples find the `job_url` with [Monster Job Search](#monster-job-search) first, then pass it to this API. Both calls are billed.

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `job_url` | string | yes | Full Monster job URL (e.g. https://www.monster.com/job-openings/product-manager-new-york-ny--cf3815a4-2c84-4bb4-a180-ae2e8eb7f8f1). |

**Response fields:** `job_id`, `title`, `url`, `company`, `location`, `locations`, `workplace_type`, `remote`, `employment_types`, `date_posted`, `date_recency`, `short_description`, `description`, `apply_url`, `status`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/monster/jobs/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"job_url": "URL_FROM_SEARCH"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "job_id": "ec2283ab-ae09-4b1b-ae5b-47e1f8757442",
  "title": "Product Manager - Category Merchandise (Truck-Jeep/Hot Rod Accessories/ Oil-Chemicals)",
  "url": "https://www.monster.com/job-openings/product-manager-category-merchandise-truck-jeep-hot-rod-accessories-oil-chemicals-watervliet-mi--ec2283ab-ae09-4b1b-ae5b-47e1f8757442",
  "company": "Lane Automotive",
  "location": "Watervliet, MI",
  "locations": [
    {
      "city": "Watervliet",
      "region": "MI",
      "country": "US",
      "display": "Watervliet, MI"
    }
  ],
  "employment_types": [
    "other"
  ],
  "date_posted": "2026-12-08T05:48:18.988Z",
  "date_recency": "7 days ago",
  "short_description": "Determine stocking levels for new and current SKUs and brands, using trend analysis, vendor input, and category insights to ensure the right products are available for customers. Lane Automotive Values: Integrity : Be g",
  "apply_url": "https://www.monster.com/job-openings/product-manager-category-merchandise-truck-jeep-hot-rod-accessories-oil-chemicals-watervliet-mi--ec2283ab-ae09-4b1b-ae5b-47e1f8757442",
  "description": "Determine stocking levels for new and current SKUs and brands, using trend analysis, vendor input, and category insights to ensure the right products are available for customers. Lane Automotive Values: Integrity : Be g",
  "status": "active",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Monster Job Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
