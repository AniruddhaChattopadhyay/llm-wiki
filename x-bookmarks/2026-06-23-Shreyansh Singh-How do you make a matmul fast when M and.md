---
id: "2069126147489898618"
author: "Shreyansh Singh"
username: "@shreyansh_26"
scraped_date: 2026-07-01
url: "https://x.com/shreyansh_26/status/2069126147489898618"
tags: [twitter, bookmark]
---

# Tweet by Shreyansh Singh (@shreyansh_26)

How do you make a matmul fast when M and N are tiny but K is enormous? (MoE routers, small-batch decode.)

Decompose-K: split K, run S partial GEMMs in parallel, sum them, and fold the epilogue into the reduction store.

New post: from torch.compile → custom-op autotuning → a hand-written Triton kernel that beats Inductor on 26/28 shapes.

Based on the PyTorch Conf talk by @pz_ai1 & Elias Ellison.

![](https://pbs.twimg.com/media/HLWvZ-ubwAAAJLC?format=jpg&name=large)

[View on X](https://x.com/shreyansh_26/status/2069126147489898618) | [Open in Obsidian Webview](obsidian://x-bookmarks?url=https%3A%2F%2Fx.com%2Fshreyansh_26%2Fstatus%2F2069126147489898618)
