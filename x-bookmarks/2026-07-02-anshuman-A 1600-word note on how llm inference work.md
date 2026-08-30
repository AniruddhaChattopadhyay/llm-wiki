---
id: "2072674178311057783"
author: "anshuman"
username: "@athletic_coder"
published: 2026-07-02
scraped_date: 2026-08-30
url: "https://x.com/athletic_coder/status/2072674178311057783"
tags: [twitter, bookmark]
---

# Tweet by anshuman (@athletic_coder)

A 1600-word note on how llm inference work:

Covering:

1. Attention - the only place tokens interact

2. KV caching - why decoding is cheap once prefill is done

3. Chunked prefill - handling prompts too big to fit in memory

4. Naive batching - why padding kills throughput
Continuous batching - ragged batching + dynamic scheduling combined

This is the technique quietly powering vLLM, SGLang and every serving stack. Building it up from first principles.

A 🧵👇

![](https://pbs.twimg.com/media/HMOd7ksasAAAJJV.png?format=jpg&name=large)

[View on X](https://x.com/athletic_coder/status/2072674178311057783) | [Open in Obsidian Webview](obsidian://x-bookmarks?url=https%3A%2F%2Fx.com%2Fathletic_coder%2Fstatus%2F2072674178311057783)
