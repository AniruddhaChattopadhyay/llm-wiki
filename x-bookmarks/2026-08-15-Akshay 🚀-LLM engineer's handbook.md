---
id: "2088351130703339984"
author: "Akshay 🚀"
username: "@akshay_pachaar"
published: 2026-08-15
scraped_date: 2026-08-30
url: "https://x.com/akshay_pachaar/status/2088351130703339984"
tags: [twitter, bookmark]
---

# Tweet by Akshay 🚀 (@akshay_pachaar)

LLM engineer's handbook

(30 minutes a day, 10 weeks, 50 lessons)

a roadmap for llm inference serving where everything points at one service instead of scattering across demos. you get the mental model first, then serve a model, instrument it, load test it past 1000 concurrent requests, and tune it. you finish with a stack you configured yourself and a benchmark worth publishing.

here is what it covers:

→ the roofline model, and why decode waits on memory while prefill waits on compute

→ vLLM internals, PagedAttention and the scheduler, read from the code

→ Prometheus and Grafana for TTFT, inter-token latency, and queue depth

→ SGLang and RadixAttention prefix reuse, benchmarked against vLLM

→ load testing past 1000 concurrent requests

→ quantization across FP16, FP8, and INT4, on quality as well as speed

→ speculative decoding and KV eviction, including where the gains disappear

→ disaggregated prefill and decode, deployed on Kubernetes

→ a cost, latency, and quality router with per-request token budgeting

→ publishing a reproducible benchmark

the roadmap on GitHub: https://github.com/patchy631/time-to-first-token

(don't forget to star 🌟)

i am also writing an article for each major topic. the first one is out, on how a GPU actually works.

the article is quoted below.

![](https://pbs.twimg.com/media/HPtQSSXbkAArm4Y.jpg?format=jpg&name=large)

## Quoted tweet

> **Akshay 🚀** (@akshay_pachaar)
>
> https://x.com/i/article/2083865844082466816
>
> [View on X](https://x.com/akshay_pachaar/status/2087928032904523980)

[View on X](https://x.com/akshay_pachaar/status/2088351130703339984) | [Open in Obsidian Webview](obsidian://x-bookmarks?url=https%3A%2F%2Fx.com%2Fakshay_pachaar%2Fstatus%2F2088351130703339984)
