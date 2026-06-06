---
id: "1782151860641493495"
author: "Rohan Paul"
username: "@rohanpaul_ai"
scraped_date: 2026-06-06
url: "https://x.com/rohanpaul_ai/status/1782151860641493495"
tags: [twitter, bookmark]
---

# Tweet by Rohan Paul (@rohanpaul_ai)

Brilliant idea in this paper - "LongEmbed: Extending Embedding Models for Long Context Retrieval" 🔥

✨ While the context limit of LLMs has been pushed beyond 1 million tokens, embedding models are still confined to a narrow context window not exceeding 8k tokens, refrained from application scenarios requiring long inputs such as legal contracts.

🔥 This paper explores context window extension of existing embedding models, pushing the limit to 32k without requiring additional training.

📌 Context window extension strategies such as parallel context windows, reorganized position IDs, and position interpolation are explored. These methods have shown promise in significantly expanding the operational range of embedding models from as low as 512 tokens to up to 32k tokens. The strategies are particularly effective without requiring extensive retraining, leveraging existing model structures and training setups.

📌 For models utilizing Absolute Position Encoding (APE), the research demonstrates the potential for performance improvements through fine-tuning, while preserving the models' original behavior for shorter inputs. This dual capability is essential for applications needing a dynamic range of input lengths without compromising the integrity of shorter text handling.

📌 Rotary Position Embedding (RoPE) models exhibit considerable advantages over APE models in context extension tasks. Techniques like NTK-Aware Interpolation and SelfExtend, specifically designed for RoPE, significantly enhance the model's performance across extended contexts, as highlighted in the benchmark results.

![](https://pbs.twimg.com/media/GLt5cgtWgAA85NM.png?format=jpg&name=large)

[View on X](https://x.com/rohanpaul_ai/status/1782151860641493495) | [Open in Obsidian Webview](obsidian://x-bookmarks?url=https%3A%2F%2Fx.com%2Frohanpaul_ai%2Fstatus%2F1782151860641493495)
