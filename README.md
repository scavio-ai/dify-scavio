# Scavio

Real-time search for your Dify apps and agents. [Scavio](https://scavio.dev) is a single
search API over Google, YouTube, Amazon, Walmart, Reddit, TikTok, TikTok Shop, Instagram,
X (formerly Twitter), and LinkedIn — structured web, shopping, video, and social data with
one API key.

This plugin exposes **97 tools, one per live Scavio endpoint**, ready to drop into Chatflow,
Workflow, or Agent nodes. Nothing is held back: every billable endpoint on the API has a tool
here. The only endpoint deliberately left out is `/api/v1/youtube/metadata`, a deprecated
alias of `/api/v1/youtube/video` — use the YouTube Video tool.

## Setup

1. Get a Scavio API key from the [Scavio Dashboard](https://dashboard.scavio.dev). The free
   plan gives you 50 one-time credits, no credit card and no monthly refill.
2. Install this plugin, open its settings, and paste your API key into **Scavio API Key**.
3. Add any Scavio tool node to your app, or let an Agent call them automatically.

## Tools

| Provider | Tools | What you get |
|----------|------:|--------------|
| Google | 14 | Search, AI Mode, Maps (search, place, reviews), Shopping (search, product, product stores), Flights, Hotels, Hotels Detail, News, Trends, Trending Now |
| YouTube | 15 | Search, Shorts Search, Suggestions, Video, Comments, Comment Replies, Transcript, Related, Channel Search, Channel, Channel Videos, Channel Shorts, Channel Community, Channel Resolve, Streams |
| Amazon | 3 | Search, Product, Offers |
| Walmart | 2 | Search, Product |
| Reddit | 12 | Search, Search Suggestions, Post, Post Comments, Comment Replies, Subreddit, Subreddit Posts, User, User Posts, User Comments, Popular, Trending |
| TikTok | 11 | Profile, User Posts, Video, Video Comments, Comment Replies, Search Videos, Search Users, Hashtag, Hashtag Videos, User Followers, User Followings |
| TikTok Shop | 8 | Search, Search Suggestions, Product, Product Reviews, Categories, Category Products, Shop Products, Resolve |
| Instagram | 12 | Profile, User Posts, User Reels, User Tagged, User Stories, Post, Post Comments, Comment Replies, Search Users, Search Hashtags, User Followers, User Followings |
| X | 11 | Search, Tweet, Tweet Comments, Tweet Retweeters, User, User Tweets, User Replies, User Media, User Followers, User Followings, Trending |
| LinkedIn | 9 | Person, Person About, Person Posts, Company, Company Posts, Job Search, Job, Post, Post Comments |

Each tool returns structured JSON you can use in downstream nodes. Identifying fields
(queries, ids, handles, URLs) are LLM-fillable so Agents can call tools on their own;
tuning parameters (locale, count, filters, cursors) are set on the node.

## Credits

Most calls cost **1 credit**. The exceptions:

| Tools | Credits |
|-------|--------:|
| YouTube Search, YouTube Shorts Search | 2 |
| YouTube Streams | 3 |
| YouTube Transcript | 8 |
| Instagram User Posts | 2 |
| Instagram Post, Instagram Comment Replies | 8 |
| All other Instagram tools | 10 |
| LinkedIn Person Posts, Company Posts, Job Search, Post Comments | 10 |
| LinkedIn Job | 30 |

Everything else — all Google, Amazon, Walmart, Reddit, TikTok, TikTok Shop, and X tools —
is 1 credit per call. See [scavio.dev/docs](https://scavio.dev/docs).

## Breaking changes in 0.3.0

**Google is now the v2 API.** `/api/v1/google` was retired on 2026-08-04 and returns 410.
The Google Search tool targets `/api/v2/google`, which means new parameters: `gl` (country),
`hl` (interface language) and `start` (a result offset, where 0 is page 1 and 10 is page 2).
The old `country_code`, `language`, `page`, `search_type` and `light_request` parameters are
gone, and `light_request` pricing is gone with them — every Google call is a flat 1 credit.
Results now arrive as `organic_results` with `link` and `snippet`, not v1's `results` with
`url` and `content`.

**Amazon moved providers.** `domain` is replaced by `country`, a two-letter marketplace code
(`us`, `gb` — the UK is `gb`, not `uk` — `de`, `jp`, ...), and `sort_by`, `pages`,
`category_id`, `merchant_id`, `language`, `currency`, `device`, `zip_code` and
`autoselect_variant` are gone. The marketplace ignores all of them (`sort_by` returns the
identical unordered set for every value), so they are removed rather than kept as silent
no-ops. Rank and filter results yourself.

**Reddit Search lost its `type` and `sort` controls.** The API accepts only `query` and
`cursor`; anything else was being stripped server-side, so the controls did nothing. Reddit
also costs 1 credit per call, not 2. Reddit Post returns a flat post object with **no**
comments — use Reddit Post Comments for the thread.

**YouTube Metadata was removed** as a tool. It was a deprecated alias of YouTube Video.

## Privacy

Tool inputs and your API key are sent to the Scavio API (`api.scavio.dev`) to return results.
The plugin stores nothing. See [PRIVACY.md](./PRIVACY.md).

## Links

- Website: https://scavio.dev
- Docs: https://scavio.dev/docs/dify
- Dashboard: https://dashboard.scavio.dev
- Hosted MCP server (same endpoints, for MCP clients): https://mcp.scavio.dev/mcp
- Source: https://github.com/scavio-ai/dify-scavio
- Contact: support@scavio.dev
