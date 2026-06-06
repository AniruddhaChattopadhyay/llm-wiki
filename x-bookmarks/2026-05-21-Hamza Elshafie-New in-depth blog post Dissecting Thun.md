---
id: "2057510791159406856"
author: "Hamza Elshafie"
username: "@hamzaelshafie"
scraped_date: 2026-06-06
url: "https://x.com/hamzaelshafie/status/2057510791159406856"
tags: [twitter, bookmark]
---

# Tweet by Hamza Elshafie (@hamzaelshafie)

New in-depth blog post: "Dissecting ThunderKittens: Anatomy of a Compact DSL for High-Performance AI Kernels"

This post is my attempt to dissect ThunderKittens from the bottom up. I approached TK by asking what each abstraction is really buying us: which hardware detail it corresponds to, how it maps onto the underlying layouts the GPU actually wants, what boilerplate it removes, and which parts of the GPU programming model still remain visible to us as kernel authors.

The post walks through the tile abstractions TK provides: register, shared, and tensor memory tiles, global layouts, vector abstractions, warp/warpgroup compute, TMA, swizzling, Hopper WGMMA, Blackwell tcgen05, 2xSM MMA, tensor memory, Cluster Launch Control, TK’s pipeline templates, and static persistent tile scheduling.

At the end, I demonstrate TK’s lcf pipeline template by implementing a non-causal attention prefill kernel and benchmarking it against FlashAttention-2 and FlashAttention-3 on an H100 PCIe across different sequence lengths. The kernel beats FA2 across the sweep by ~1.55x on average, and closely tracks FA3, where FA3 is only ~1.05x-1.17x faster on the longer sequence lengths.

Blog link: https://t.co/t29Z6jVF87
Repo: https://t.co/3gsRd25QwL

I also put an extensive list of resources at the end, which I found very useful for interested readers.

Please note: this is my own independent writeup. I’m not affiliated with @HazyResearch, and any mistakes in the post are mine. If you spot any please reach out!

1 / xx

![](https://pbs.twimg.com/media/HI2-_BRXQAIb4vx.jpg?format=jpg&name=large)
![](https://pbs.twimg.com/media/HI2-_ErWIAASXa6.jpg?format=jpg&name=large)
![](https://pbs.twimg.com/media/HI2-_CYWEAA3tNO.jpg?format=jpg&name=large)
![](https://pbs.twimg.com/media/HI2-_BYXYAEF-as.jpg?format=jpg&name=large)

[View on X](https://x.com/hamzaelshafie/status/2057510791159406856) | [Open in Obsidian Webview](obsidian://x-bookmarks?url=https%3A%2F%2Fx.com%2Fhamzaelshafie%2Fstatus%2F2057510791159406856)
