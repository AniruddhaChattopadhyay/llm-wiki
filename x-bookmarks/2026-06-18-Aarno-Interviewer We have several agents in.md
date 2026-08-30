---
id: "2067618197671751783"
author: "Aarno"
username: "@TheGlobalMinima"
scraped_date: 2026-07-01
url: "https://x.com/TheGlobalMinima/status/2067618197671751783"
tags: [twitter, bookmark]
---

# Tweet by Aarno (@TheGlobalMinima)

Interviewer: "We have several agents in a pipeline. The latency adds up. How do you optimise this?"

Here's how to answer this:
First, profile before you optimise. Most people jump to "use a smaller model." But in a multi-agent pipeline, LLM inference is usually 85–90% of total latency. Know which agent, not just which stage.

Three levers to control this:
Parallelism: which agents are sequentially dependent vs. can fan out? Independent sub-agents should run concurrently, not serially.
Model routing : not every agent needs Opus. Route simple classification/extraction steps to a smaller, faster model.
Prompt caching: if agents share a large system prompt or context, cache the KV prefix. Cuts prefill cost dramatically on repeated runs.

What most candidates miss: the DAG structure itself. A pipeline designed as a chain is always slower than one designed as a DAG with parallel branches. Architecture beats optimization every time.

The best answer also mentions speculative execution; draft a likely next action with a small model while the big model verifies. Emerging pattern, high signal for senior roles.

[View on X](https://x.com/TheGlobalMinima/status/2067618197671751783) | [Open in Obsidian Webview](obsidian://x-bookmarks?url=https%3A%2F%2Fx.com%2FTheGlobalMinima%2Fstatus%2F2067618197671751783)
