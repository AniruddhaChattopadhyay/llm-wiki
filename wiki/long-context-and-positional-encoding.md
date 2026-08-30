---
# Long Context & Positional Encoding

**Summary**: How models handle long inputs — from positional-encoding tricks (RoPE, NTK-Aware Interpolation, position interpolation) that extend context windows without retraining, to the discovery that long context degrades quality ("Context Rot"), to the 2026 shift toward treating long context as an external environment via Recursive Language Models rather than stuffing tokens into one prompt.

**Sources**: 2024-04-22-Rohan Paul-Brilliant idea in this paper - LongEmbe.md, 2025-07-15-Chroma-Introducing our latest technical report.md, 2025-10-24-Harveen Singh Chadha-Yes, even with long articles kimi is ext.md, 2026-01-12-Mohammed Alshehri-My implementation of the Recursive Langu.md, 2026-04-18-Sam Hogan-RLMs pretty much solved context btw.md, 2026-06-22-sumit-this was very nice.md, 2026-06-22-sumit-Arcee’s blog section is crazy good man.md

**Last updated**: 2026-06-15

---

This page tracks how the field thinks about long inputs. The arc across the sources is striking: in 2024 the problem was framed as *extending* context windows through clever positional-encoding math; by mid-2025 the framing shifted to *distrusting* long context because performance degrades inside it; and by 2026 the dominant idea became *not putting everything in the window at all* — instead treating the corpus as an external environment an agent navigates.

## Positional encoding and context-window extension (2024)

The core obstacle to long context is positional encoding — how a model knows the order of tokens. As of April 2024, while LLM context limits had been pushed beyond 1 million tokens, embedding models were still confined to a narrow window not exceeding 8k tokens, blocking applications like long legal contracts (source: 2024-04-22-Rohan Paul-Brilliant idea in this paper - LongEmbe.md). The **LongEmbed** paper ("Extending Embedding Models for Long Context Retrieval") showed you can push existing embedding models from as low as 512 tokens up to 32k *without additional training* (source: 2024-04-22-Rohan Paul-Brilliant idea in this paper - LongEmbe.md). This is directly relevant to [[embeddings-and-representations]] and the retrieval pipelines in [[retrieval-augmented-generation]].

The extension strategies fall into a few families (source: 2024-04-22-Rohan Paul-Brilliant idea in this paper - LongEmbe.md):

- **Parallel context windows** — process chunks in parallel rather than one long sequence.
- **Reorganized / interpolated position IDs** — rescale where positions land so the model's learned positional behavior still applies over a longer range (position interpolation).
- **Fine-tuning for APE models** — models using **Absolute Position Encoding (APE)** can be improved by fine-tuning while preserving original behavior on short inputs, giving a dynamic range without breaking short-text handling (source: 2024-04-22-Rohan Paul-Brilliant idea in this paper - LongEmbe.md).

The most important finding for the broader field is that **Rotary Position Embedding (RoPE)** models have considerable advantages over APE models for context extension (source: 2024-04-22-Rohan Paul-Brilliant idea in this paper - LongEmbe.md). RoPE encodes position as a rotation applied inside attention, which makes it amenable to two interpolation tricks:

- **NTK-Aware Interpolation** — scales RoPE frequencies (a Neural Tangent Kernel-inspired adjustment) so high-frequency detail is preserved while the effective range is stretched.
- **SelfExtend** — extends context at inference time by grouping/remapping positions, no retraining needed.

Both are designed specifically for RoPE and significantly improve performance across extended contexts (source: 2024-04-22-Rohan Paul-Brilliant idea in this paper - LongEmbe.md). RoPE is now the default positional scheme in most frontier open models; for how it sits inside the attention computation see [[attention-mechanisms]] and [[transformers-architecture]].

A concrete 2026 case study of this kind of window extension is Arcee AI's writeup (by @chargoddard) on **extending their AFM-4.5B model to 64k context length** — a worked account of taking a base model well past its original window, from a blog praised as excellent (sources: 2026-06-22-sumit-this was very nice.md; 2026-06-22-sumit-Arcee’s blog section is crazy good man.md). It sits alongside the [[open-models]] context and shows the positional-encoding-extension playbook is still applied work at the frontier, not just a 2024 idea.

## "Context Rot": longer context is not free (2025)

By mid-2025 the optimism about ever-larger windows met a sharp empirical correction. Chroma's technical report **"Context Rot: How Increasing Input Tokens Impacts LLM Performance"** showed that **LLM performance degrades as input context length increases**, and crucially that **models do not use their context uniformly** (source: 2025-07-15-Chroma-Introducing our latest technical report.md). In other words, a model advertising a 1M-token window does not attend evenly across those tokens — information buried in certain positions is effectively lost.

This reframes the 2024 story: extending the *window* (LongEmbed, RoPE interpolation) makes long inputs technically *accepted*, but Context Rot says it does not make them *reliably used* (sources: 2024-04-22-Rohan Paul-Brilliant idea in this paper - LongEmbe.md; 2025-07-15-Chroma-Introducing our latest technical report.md). The practical lesson — pack the context window carefully, don't dump everything in — is the foundation of [[context-engineering]], and it is a strong argument for retrieval-based approaches in [[retrieval-augmented-generation]] over naive long-context stuffing. It also raises the bar for [[llm-evaluation]]: needle-in-a-haystack tests can pass while real long-context reasoning still rots.

A contemporary anecdote pushes the other way: in October 2025, Kimi (Moonshot AI) was praised for staying coherent across a 3,400-word machine-learning article and "never losing the plot" (source: 2025-10-24-Harveen Singh Chadha-Yes, even with long articles kimi is ext.md). Note the scale, though — 3,400 words is only a few thousand tokens, well short of the regime where Context Rot bites, so this is a coherence observation on moderate input rather than evidence against the degradation finding (sources: 2025-10-24-Harveen Singh Chadha-Yes, even with long articles kimi is ext.md; 2025-07-15-Chroma-Introducing our latest technical report.md). Kimi belongs to the broader [[open-models]] / [[frontier-models]] landscape.

## Recursive Language Models: context as an environment (2026)

The 2026 sources represent a paradigm shift. Rather than fight positional encoding or accept Context Rot, the **Recursive Language Model (RLM)** approach — from a paper by Zhang, Kraska, and Khattab (@lateinteraction) — adopts the principle: **"Treat long context as an external environment, not something to stuff into a context window"** (source: 2026-01-12-Mohammed Alshehri-My implementation of the Recursive Langu.md).

Mohammed Alshehri's implementation applied RLM to video understanding. Instead of encoding 38K frames into a prompt, the agent (source: 2026-01-12-Mohammed Alshehri-My implementation of the Recursive Langu.md):

- treats the video as an environment,
- writes code to explore segments, and
- uses recursive LLM sub-calls to analyze each piece.

Reported result: analysis of a 20+ minute video in 7 steps for $0.002 (source: 2026-01-12-Mohammed Alshehri-My implementation of the Recursive Langu.md). This is essentially an [[llm-agents]] / [[agentic-workflows]] pattern — the LLM orchestrates [[tool-use-and-function-calling]] (writing and running code) over an external store rather than holding everything in attention. It overlaps heavily with [[agent-memory-and-knowledge]] and [[context-engineering]], and the recursive sub-call structure connects to [[reasoning-models]] and [[multi-agent-systems]]. The video angle also ties into [[multimodal-and-vision]].

By April 2026 the take had escalated to a hot claim: **"RLMs pretty much solved context"** — you can "shove tens of millions of tokens into a good RLM harness and it just works" (source: 2026-04-18-Sam Hogan-RLMs pretty much solved context btw.md).

**Caveat / contradiction to flag.** This "solved" claim (source: 2026-04-18-Sam Hogan-RLMs pretty much solved context btw.md) is an enthusiastic single-practitioner opinion, not a benchmarked result, and it sits in direct tension with the Context Rot findings (source: 2025-07-15-Chroma-Introducing our latest technical report.md). The two are reconcilable: RLM doesn't make a single 10M-token *attention window* work — it *avoids* one by recursing over an environment, so it sidesteps Context Rot rather than refuting it (sources: 2026-04-18-Sam Hogan-RLMs pretty much solved context btw.md; 2025-07-15-Chroma-Introducing our latest technical report.md; 2026-01-12-Mohammed Alshehri-My implementation of the Recursive Langu.md). Treat "solved" as a directional bet, not a settled fact, as of 2026-06-06.

## What's likely outdated as of 2026-06-06

- The 2024 framing that the long-context problem is fundamentally about *extending the window* via positional-encoding tricks (source: 2024-04-22-Rohan Paul-Brilliant idea in this paper - LongEmbe.md) has been partly superseded. RoPE/NTK/SelfExtend remain real and widely used for embedding models and base-model context extension, but the frontier conversation in 2026 has moved to recursion-over-environment approaches (sources: 2026-01-12-Mohammed Alshehri-My implementation of the Recursive Langu.md; 2026-04-18-Sam Hogan-RLMs pretty much solved context btw.md).
- The implicit "bigger window = better" assumption behind early million-token announcements (source: 2024-04-22-Rohan Paul-Brilliant idea in this paper - LongEmbe.md) is contradicted by Context Rot (source: 2025-07-15-Chroma-Introducing our latest technical report.md). As of 2026, window *size* is no longer treated as a reliable proxy for usable context.

## Related pages

- [[attention-mechanisms]]
- [[transformers-architecture]]
- [[embeddings-and-representations]]
- [[context-engineering]]
- [[retrieval-augmented-generation]]
- [[llm-agents]]
- [[agentic-workflows]]
- [[agent-memory-and-knowledge]]
- [[reasoning-models]]
- [[llm-evaluation]]
- [[multimodal-and-vision]]
- [[open-models]]
