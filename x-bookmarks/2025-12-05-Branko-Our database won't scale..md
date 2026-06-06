---
id: "1996873680849092811"
author: "Branko"
username: "@brankopetric00"
scraped_date: 2026-06-06
url: "https://x.com/brankopetric00/status/1996873680849092811"
tags: [twitter, bookmark]
---

# Tweet by Branko (@brankopetric00)

"Our database won't scale".

Database:
- 40GB total data
- 12 queries per second
- 0 indexes on query columns
- N+1 queries everywhere
- 200ms average query time

Solution:
- Shard across 12 databases
- Add read replicas
- Implement caching layer
- Switch to "web scale" NoSQL

Actual solution:
- Add 3 indexes
- Fix the N+1 queries
- 5ms query time
- $40/month Postgres

You don't have a scaling problem.
You have a competence problem.

[View on X](https://x.com/brankopetric00/status/1996873680849092811) | [Open in Obsidian Webview](obsidian://x-bookmarks?url=https%3A%2F%2Fx.com%2Fbrankopetric00%2Fstatus%2F1996873680849092811)
