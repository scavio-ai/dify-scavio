# Scavio

Real-time search for your Dify apps and agents. [Scavio](https://scavio.dev) is a single search API over Google, YouTube, Amazon, Walmart, Reddit, TikTok, and Instagram — structured web, shopping, video, and social data with one API key.

This plugin adds 38 Scavio tools you can drop into Chatflow, Workflow, or Agent nodes.

> **Amazon changed (breaking).** The upstream provider moved in 2026-07:
> `domain` is replaced by `country`, a two-letter marketplace code (`us`, `gb`
> -- the UK is `gb`, not `uk` -- `de`, `jp`, ...), and `sort_by`, `pages`,
> `category_id`, `merchant_id`, `language`, `currency`, `device`, `zip_code`
> and `autoselect_variant` are gone. The marketplace ignores all of them
> (`sort_by` returns the identical unordered set for every value), so they are
> removed rather than kept as silent no-ops. Rank and filter results yourself.

## Setup

1. Get a Scavio API key from the [Scavio Dashboard](https://dashboard.scavio.dev) (50 free credits to start, no credit card).
2. Install this plugin, open its settings, and paste your API key into **Scavio API Key**.
3. Add any Scavio tool node to your app, or let an Agent call them automatically.

## Tools

| Provider | Tools |
|----------|-------|
| Google | Google Search |
| Amazon | Amazon Search, Amazon Product, Amazon Offers |
| Walmart | Walmart Search, Walmart Product |
| YouTube | YouTube Search, YouTube Metadata |
| Reddit | Reddit Search, Reddit Post |
| TikTok | Profile, User Posts, Video, Video Comments, Comment Replies, Search Videos, Search Users, Hashtag, Hashtag Videos, User Followers, User Followings |
| Instagram | Profile, User Posts, User Reels, User Tagged, User Stories, Post, Post Comments, Comment Replies, Search Users, Search Hashtags, User Followers, User Followings |

Each tool returns structured JSON you can use in downstream nodes. The main query field is LLM-fillable so Agents can call tools on their own; tuning parameters (locale, count, filters) are set on the node.

## Credits

Most calls cost 1 credit. Instagram costs 8-10 credits per call (except user posts, which costs 2), and Google costs 2 unless `light_request` is on (1 credit). See [scavio.dev/docs](https://scavio.dev/docs).

## Privacy

Tool inputs and your API key are sent to the Scavio API (`api.scavio.dev`) to return results. The plugin stores nothing. See [PRIVACY.md](./PRIVACY.md).

## Links

- Website: https://scavio.dev
- Docs: https://scavio.dev/docs/dify
- Dashboard: https://dashboard.scavio.dev
- Source: https://github.com/scavio-ai/dify-scavio
- Contact: support@scavio.dev
