---
id: "1990946901974274052"
author: "Manling Li"
username: "@ManlingLi_"
scraped_date: 2026-06-06
url: "https://x.com/ManlingLi_/status/1990946901974274052"
tags: [twitter, bookmark]
---

# Tweet by Manling Li (@ManlingLi_)

While discussing spatial intelligence of "VLMs", wanted to share an interesting finding we have in ICML25 paper:

We actually opens the black box of why VLMs fail at even the simplest spatial question "where is A to B"

- 90% of tokens are visual, yet they get only ~10% of the attention!!
also, there's classic "attention sink" but for vision tokens

- Just giving vision more attention? → Doesn't help

- Sharpening attention to excite the correct part works: seeing more → seeing more on "right" part

- Adaptive sharpening (sharpen when model is confident, smooth when unsure): controlled_A on What's Up benchmark: 48.2 → 98.2%

This simple intervention is not a robust method, but more a close look to the attention behavior of VLMs in Spatial Reasoning from a mechanism interpretability lens (1/n):

1. What causes these failures?
2. How do these failures manifest through internal patterns?
3. Can we mitigate these errors by leveraging the identified signals

Work done with @shiqi_chen17 @tongyao_zhu @ruochenz1018 @jinghan23  @jcniebles @megamor2 @junxian_he @jiajunwu_cs Siyang Gao.

![](https://pbs.twimg.com/media/G6FCQAlXUAA5Ipb.jpg?format=jpg&name=large)

[View on X](https://x.com/ManlingLi_/status/1990946901974274052) | [Open in Obsidian Webview](obsidian://x-bookmarks?url=https%3A%2F%2Fx.com%2FManlingLi_%2Fstatus%2F1990946901974274052)
