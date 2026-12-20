# Scavio

Real-time search and structured web data for your Dify apps and agents.
[Scavio](https://scavio.dev) is one API key over 31 sites — search engines, marketplaces,
app stores, job boards, property portals, travel sites, software-review sites, company
registries and ad libraries — plus `extract`, which reads any URL as HTML, Markdown or text.

This plugin exposes **191 tools**, ready to drop into Chatflow, Workflow, or Agent nodes:
188 with one node per endpoint of those 31 sites, plus three that reach all 2,400+ Scavio
endpoints on 337 platforms (Costco, Etsy, Zara, IKEA, GitHub, Twitch and the rest).

## Setup

1. Get a Scavio API key from the [Scavio Dashboard](https://dashboard.scavio.dev). The free
   plan gives you 50 one-time credits, no credit card and no monthly refill.
2. Install this plugin, open its settings, and paste your API key into **Scavio API Key**.
3. Add any Scavio tool node to your app, or let an Agent call them automatically.

## Tools

| Provider | Tools | What you get |
|----------|------:|--------------|
| Every endpoint | 3 | `search_tools` finds the tool for a job, `get_tool_details` reads its inputs and cost (both free, no request), `call_tool` runs it with its inputs as a JSON object |
| Extract | 1 | Read any URL as raw HTML, readability Markdown or plain text |
| Google | 14 | Search, AI Mode, Maps (search, place, reviews), Shopping (search, product, product stores), Flights, Hotels, Hotels Detail, News, Trends, Trending Now |
| YouTube | 15 | Search, Shorts Search, Suggestions, Video, Comments, Comment Replies, Transcript, Related, Channel Search, Channel, Channel Videos, Channel Shorts, Channel Community, Channel Resolve, Streams |
| Amazon | 3 | Search, Product, Offers |
| Walmart | 7 | Search, Product, Reviews, Category, Offers, Seller, Seller Products |
| eBay | 3 | Search (live or sold listings), Product, Seller |
| Target | 4 | Search, Category, Product, Reviews |
| Home Depot | 3 | Search, Product, Reviews |
| Reddit | 12 | Search, Search Suggestions, Post, Post Comments, Comment Replies, Subreddit, Subreddit Posts, User, User Posts, User Comments, Popular, Trending |
| TikTok | 11 | Profile, User Posts, Video, Video Comments, Comment Replies, Search Videos, Search Users, Hashtag, Hashtag Videos, User Followers, User Followings |
| TikTok Shop | 8 | Search, Search Suggestions, Product, Product Reviews, Categories, Category Products, Shop Products, Resolve |
| Instagram | 12 | Profile, User Posts, User Reels, User Tagged, User Stories, Post, Post Comments, Comment Replies, Search Users, Search Hashtags, User Followers, User Followings |
| Threads | 6 | Profile, User Posts, User Replies, Post, Post Comments, Search Users |
| Kuaishou | 14 | Profile, User Posts, User Live, User Resolve, Video, Video Comments, Comment Replies, Videos Batch, Search, Search Videos, Search Users, Search Live, Tag Feed, Trending |
| X | 11 | Search, Tweet, Tweet Comments, Tweet Retweeters, User, User Tweets, User Replies, User Media, User Followers, User Followings, Trending |
| LinkedIn | 9 | Person, Person About, Person Posts, Company, Company Posts, Job Search, Job, Post, Post Comments |
| Zillow | 3 | Search, Property, Agent Reviews |
| Redfin | 3 | Search, Property, Market |
| Booking.com | 3 | Search, Hotel, Reviews |
| Tripadvisor | 4 | Locations (name lookup), Search, Location, Reviews |
| Airbnb | 3 | Search, Listing, Reviews |
| Indeed | 4 | Search, Job, Company, Company Reviews |
| Glassdoor | 4 | Companies (name lookup), Company, Reviews, Salaries |
| Yelp | 3 | Search, Business, Reviews |
| App Store | 3 | Search, App, Reviews |
| Google Play | 3 | Search, App, Reviews |
| G2 | 3 | Search, Product, Reviews |
| Capterra | 3 | Search, Product, Reviews |
| Google Ads Transparency | 3 | Advertisers (name lookup), Search, Creative |
| Meta Ad Library | 3 | Search, Advertiser, Ad |
| SEC EDGAR | 6 | Lookup (name/ticker to CIK), Company, Filings, Concept, Facts, Full-text Search |
| Companies House | 4 | Search (name to company number), Company, Officers, Filing History |

Each tool returns structured JSON you can use in downstream nodes. Identifying fields
(queries, ids, handles, URLs) are LLM-fillable so Agents can call tools on their own;
tuning parameters (locale, count, filters, cursors) are set on the node.

Five providers are keyed by an internal id you have to resolve first. Start with
**Tripadvisor Locations**, **Glassdoor Companies**, **SEC EDGAR Lookup**,
**Google Ads Transparency Advertisers** or **Companies House Search**, then feed the id
into that provider's other tools.

Not exposed: `/api/v1/youtube/metadata` (a deprecated alias of `/api/v1/youtube/video` —
use the YouTube Video tool), `/api/v1/amazon/options`, and five LinkedIn endpoints
(`search/people`, `search/posts`, `company/jobs`, `company/people`, `person/contact`).
They are reachable through the [Python SDK](https://pypi.org/project/scavio/) and the
[hosted MCP server](https://mcp.scavio.dev/mcp) in the meantime.

## Credits

Every tool states its own cost in its description. Most calls are **1 credit**. The
exceptions, by provider:

| Tools | Credits |
|-------|--------:|
| Home Depot, Tripadvisor, Indeed, Yelp, Google Play, Capterra (all tools) | 2 |
| G2 (all tools) | 5 |
| YouTube Search, YouTube Shorts Search | 2 |
| YouTube Streams | 3 |
| YouTube Transcript | 8 |
| Instagram User Posts | 2 |
| Instagram Post, Instagram Comment Replies | 8 |
| All other Instagram tools | 10 |
| LinkedIn Person Posts, Company Posts, Job Search, Post Comments | 10 |
| LinkedIn Job | 30 |

Four providers are priced from the request body rather than by a flat per-route number:

- **Extract** — `mode` sets the tier: `normal` and `advanced` cost 1 credit, `ultra` costs 2.
  Only a successful extraction is billed; a dead link, bot wall or timeout costs nothing.
- **Walmart** — `domain` sets the price: `com` and `ca` cost 1 credit, `com.mx` costs 2.
  Only Walmart Search and Walmart Category take a `domain`, so the other five are always 1.
- **Threads** — addressing by `user_id` costs 2 credits, by `username` costs 4. Pass
  `user_id` whenever you have it.
- **Kuaishou** — priced per endpoint, not per platform: 1, 2, 10 or 40 credits. Videos Batch
  is 40; Profile and the four search tools are 10; Video is 2; the rest are 1.

See [scavio.dev/docs](https://scavio.dev/docs).

## What's new in 0.5.0

- `search_tools`, `get_tool_details` and `call_tool` reach every Scavio endpoint, 2,400+ on
  337 platforms, from one Agent node. An input the API refuses comes back with the tool's
  schema, uncharged.
- Requires `scavio>=0.134.0`.

## What's new in 0.4.1

- Glassdoor tools now cost 2 credits per call.

## What's new in 0.4.0

**22 new providers, 91 new tools.** eBay, Target, Home Depot, Threads, Kuaishou, Zillow,
Redfin, Booking.com, Tripadvisor, Airbnb, Indeed, Glassdoor, Yelp, the Apple App Store,
Google Play, G2, Capterra, Google Ads Transparency, the Meta Ad Library, SEC EDGAR and
Companies House, plus the five Walmart endpoints below and the new `extract` core endpoint.

**Extract reads any URL.** One tool that takes a URL and returns the page as raw HTML,
readability Markdown or plain text — the "read this page" primitive an agent reaches for
before anything site-specific.

**Walmart is rewritten, not extended.** `device`, `delivery_zip` and `store_id` were retired
upstream; 0.3.0 still advertised them, so those controls looked functional and did nothing.
They are gone. `domain` is live and is now the price-bearing parameter (`com.mx` costs 2
credits). `sort_by` gained `rating_high` and `new`, `fulfillment_speed` dropped `2_days` and
`anytime` (omit the parameter instead), and `page` replaces the deprecated `start_page`.
Reviews, Category, Offers, Seller and Seller Products are new.

**Every enum is spelled out.** Parameters with a closed set of values now list that set in
the description, so both the operator and the model can see what is accepted.

Requires `scavio>=0.134.0`.

## Privacy

Tool inputs and your API key are sent to the Scavio API (`api.scavio.dev`) to return results.
The plugin stores nothing. See [PRIVACY.md](./PRIVACY.md).

## Links

- Website: https://scavio.dev
- Docs: https://scavio.dev/docs/dify
- Dashboard: https://dashboard.scavio.dev
- Hosted MCP server (same endpoints, for MCP clients): https://mcp.scavio.dev/mcp
- Source: https://github.com/scavio-ai/dify-scavio
- Contact: hello@scavio.dev
