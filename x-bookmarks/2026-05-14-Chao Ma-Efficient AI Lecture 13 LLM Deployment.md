---
id: "2054633833417580955"
author: "Chao Ma"
username: "@ickma2311"
scraped_date: 2026-06-06
url: "https://x.com/ickma2311/status/2054633833417580955"
tags: [twitter, bookmark]
---

# Tweet by Chao Ma (@ickma2311)

Efficient AI Lecture 13: LLM Deployment Techniques

The lecture helped me understand AWQ, vLLM, and FlashAttention very well.

They are all about the same systems idea:    
efficient LLM serving = reduce memory movement while preserving quality.

- AWQ: activation-aware INT4 weight quantization   
- vLLM: PagedAttention for KV-cache memory management   
- FlashAttention: tiling + fusion to avoid HBM traffic

LLM deployment is not just fewer FLOPs. It is memory hierarchy +   kernels + scheduling.

My note:
https://t.co/0zwAojQPD1

![](https://pbs.twimg.com/media/HIOGZYgbkAAScf5.jpg?format=jpg&name=large)

[View on X](https://x.com/ickma2311/status/2054633833417580955) | [Open in Obsidian Webview](obsidian://x-bookmarks?url=https%3A%2F%2Fx.com%2Fickma2311%2Fstatus%2F2054633833417580955)
