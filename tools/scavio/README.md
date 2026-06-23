# Scavio

**Author:** scavio
**Type:** tool

## Description

[Scavio](https://scavio.dev) is a unified, real-time search API for AI agents. This plugin exposes
Scavio's search across multiple sources as Dify tools:

- **Scavio Web Search** — Google web search (`scavio_search`)
- **Scavio YouTube Search** — YouTube video search (`scavio_youtube_search`)
- **Scavio Reddit Search** — Reddit posts/communities (`scavio_reddit_search`, costs 2 credits)
- **Scavio Amazon Search** — Amazon product search (`scavio_amazon_search`)
- **Scavio Walmart Search** — Walmart product search (`scavio_walmart_search`)

Each tool returns structured JSON plus a readable text summary.

## Setup

1. Get a Scavio API key from [dashboard.scavio.dev](https://dashboard.scavio.dev).
2. Install the Scavio plugin in Dify.
3. Add your **Scavio API key** in the plugin credentials. The key is validated by running a minimal
   search.

## Usage

Add any Scavio tool to an Agent or Workflow node, then provide a `query` (and optional parameters such
as `country_code`, `language`, `sort`, or `domain` depending on the tool). The tool returns the search
results as JSON for downstream nodes.

## Credits

Most calls cost 1 credit; Reddit costs 2. See [scavio.dev](https://scavio.dev) for plan details.
