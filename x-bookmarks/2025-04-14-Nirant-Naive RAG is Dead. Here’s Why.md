---
id: "1911637287907238013"
author: "Nirant"
username: "@NirantK"
scraped_date: 2026-06-06
url: "https://x.com/NirantK/status/1911637287907238013"
tags: [twitter, bookmark]
---

# Tweet by Nirant (@NirantK)

Naive RAG is Dead. Here’s Why:

Dumping PDFs into a vector DB is not building a search system. It’s building a dumpster fire

You just shipped your first RAG prototype. It works in demo land. But in prod?

• Users complain about irrelevant answers
• Hallucinations creep in
• Latency is trash

Why? Because naive RAG is just vibes-based engineering.

Here’s what breaks:

🧠 Embeddings ≠ Understanding
“Yes” and “No” have 0.9 cosine similarity in some models. Don’t rely on embeddings alone. Use BM25 + re-ranker at the very least please 🙏

🤯 Context overload = Confusion
LLMs treat unrelated chunks like shiny objects. The longer the context window, the higher the risk of derailment.

📑 Order matters
Like humans, LLMs care about where a chunk appears. Beginning and end get more weight. Bad ordering = bad answers.

🔥 Real story:
An HR chatbot started surfacing sales team’s leave policy—because the word “leave” showed up more there.
Fix: Role-based filtering + source validation + query routing.

If you’re building real-world RAG systems, stop thinking like a prompt engineer. Start thinking like a 𝑠𝑒𝑎𝑟𝑐ℎ 𝑒𝑛𝑔𝑖𝑛𝑒𝑒𝑟.

If you’re stuck — and want to have an audit of your LLM powered product — DM me. Always happy to help builders in the trenches!

[View on X](https://x.com/NirantK/status/1911637287907238013) | [Open in Obsidian Webview](obsidian://x-bookmarks?url=https%3A%2F%2Fx.com%2FNirantK%2Fstatus%2F1911637287907238013)
