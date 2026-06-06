---
id: "2023291148580872429"
author: "Michael Aubry"
username: "@michaelaubry"
scraped_date: 2026-06-06
url: "https://x.com/michaelaubry/status/2023291148580872429"
tags: [twitter, bookmark]
---

# Tweet by Michael Aubry (@michaelaubry)

Fixed it. Two-tier memory:                                                                                                             
                                                                                                                                         
1. https://t.co/MlZpf8DiDv + https://t.co/sJ3td7fOIi load into context every message (always-on working memory)                                                      
  
2. Everything else goes into vector search — OpenClaw chunks your memory files, embeds them, and the agent pulls relevant fragments on 
  demand via memory_search

The key most people miss: enable compaction memoryFlush so conversations auto-persist to daily logs. Then vector search indexes those logs. Your agent remembers last Tuesday's conversation without you doing anything.

For surviving reboots we sync memory/ to S3 every 5 min. On restart, files restore → vector index rebuilds automatically.

qmd is solid if you're self-hosting on beefy hardware — it adds reranking and runs fully local. We're on Fargate so the built-in SQLite + remote embeddings makes more sense. Less overhead, same result at our scale.

[View on X](https://x.com/michaelaubry/status/2023291148580872429) | [Open in Obsidian Webview](obsidian://x-bookmarks?url=https%3A%2F%2Fx.com%2Fmichaelaubry%2Fstatus%2F2023291148580872429)
