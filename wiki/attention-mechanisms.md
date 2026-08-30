---
# Attention Mechanisms

**Summary**: The attention mechanism — Query/Key/Value dot-product weighting — is the computational core of the Transformer, and this page traces it from first principles through multi-head attention, the modern efficiency-driven variant zoo (GQA, MLA, SWA, DSA), the systems-level innovations that make it fast (Flash Attention, paged attention, custom Triton/CUDA kernels), and observed phenomena like attention sinks.

**Sources**: 2023-07-31-Benjamin Warner-I've written up my study group lectures.md, 2025-04-30-Raj Dabre-Here's a simple exercise which you can t.md, 2025-05-02-Shiqi Chen-🚀🔥 Thrilled to announce our ICML25 pap.md, 2025-06-28-Pramod Goyal-It is insane how underrated these blogs.md, 2025-09-12-Yacine Mahdid-the emergence of attention sinks in LLMs.md, 2025-09-12-λux-solid in-depth explanation of paged atte.md, 2025-09-24-nathan chen-(16) triton kernels are a great way to.md, 2025-10-04-Peyman Milanfar-How Kernel Regression is related to Atte.md, 2025-10-05-Rishabh Anand (in SF)-This is a super cool topic! I did a clas.md, 2025-10-09-Probability and Statistics-The math behind self-attention powers mo.md, 2025-10-28-krupa-I spent months illustrating how Transfor.md, 2025-11-19-Manling Li-While discussing spatial intelligence of.md, 2025-11-25-merve-this blog also has neat illustrations on.md, 2025-12-01-Jonathan Whitaker-This video by @jbhuang0604 manages to cr.md, 2026-02-12-Casper Hansen-welcome to the mistral interview process.md, 2026-03-22-AVB-Go check out this incredible blog guys..md, 2026-03-22-Sebastian Raschka-A visual guide to modern LLM attention v.md, 2026-04-16-Piotr Mazurek-deepdive into the economics of DeepSeek.md, 2026-04-18-Vyom-bookmark this!!!.md, 2026-04-19-Esteban-left my pi-autoresearch all night long.md, 2026-05-21-Hamza Elshafie-New in-depth blog post Dissecting Thun.md, 2026-07-23-Karthik Sathish-One of the most asked questions during AI Engineering Interview is about Attention..md, 2026-07-27-prasanna-PagedAttention & RadixAttention.md

**Last updated**: 2026-08-30

---

Attention is the operation that lets a Transformer let every token "look at" every other token and decide how much each one matters. It is the heart of the [[transformers-architecture]] and underlies essentially every modern LLM. This page distills how it works, how it has been made cheaper, and the variants and phenomena practitioners care about as of 2026.

## The core math: Query, Key, Value

For each input token, self-attention produces three vectors: a Query (Q), a Key (K), and a Value (V) (source: 2025-10-09-Probability and Statistics-The math behind self-attention powers mo.md). The dot product of queries and keys, QK^T, scores how much attention each element should pay to every other element in the sequence; those scores (after softmax) weight the value vectors to produce the output (source: 2025-10-09-Probability and Statistics-The math behind self-attention powers mo.md). This is what allows a Transformer to model contextual relationships rather than treating tokens in isolation (source: 2025-10-09-Probability and Statistics-The math behind self-attention powers mo.md). The softmax over QK^T scores is also the operation that the high-performance kernel work below is optimizing (source: 2025-09-24-nathan chen-(16) triton kernels are a great way to.md).

Attention did not appear in a vacuum: a useful way to understand it is as the design successor to RNNs, motivated by the need to remove sequential bottlenecks and let the model attend directly across a sequence (source: 2025-10-28-krupa-I spent months illustrating how Transfor.md). The progression RNN → attention → multi-head → FFN → positional encoding captures the historical reasoning behind each layer of the architecture (source: 2025-10-28-krupa-I spent months illustrating how Transfor.md). Positional encoding in particular is a separate, deep topic covered in [[long-context-and-positional-encoding]].

## Multi-head attention and learning to implement it

Multi-head attention (MHA) runs several attention computations in parallel, each with its own learned Q/K/V projections, so different "heads" can specialize on different relationships (sources: 2025-10-28-krupa-I spent months illustrating how Transfor.md; 2026-03-22-AVB-Go check out this incredible blog guys..md). For a from-scratch implementation walkthrough in PyTorch, Benjamin Warner's two-part "Creating Transformers from Scratch" series covers the attention mechanism (Part 1) and the rest of the Transformer (Part 2) (source: 2023-07-31-Benjamin Warner-I've written up my study group lectures.md). Note this 2023 series predates most of the efficiency variants below and reflects the "classic" MHA Transformer.

A recommended hands-on learning path: implement basic self-attention in Colab, iteratively refine the code (optionally with help from an LLM) to handle longer sequences faster, then drop to the CUDA level to push performance to the limit (source: 2025-04-30-Raj Dabre-Here's a simple exercise which you can t.md). This mirrors a broader claim that the best way to actually learn how ML models work is to read real, high-performance kernel code rather than scattered tutorials (source: 2025-09-24-nathan chen-(16) triton kernels are a great way to.md). For visual learners, several illustrated/interactive resources are bookmarked: an interactive visualization tool covering attention, RNNs, LSTMs and CNNs (source: 2025-06-28-Pramod Goyal-It is insane how underrated these blogs.md), a months-in-the-making illustrated deep-dive on Transformers (source: 2025-10-28-krupa-I spent months illustrating how Transfor.md), and a blog with illustrations on attention plus KV caching and continuous batching (source: 2025-11-25-merve-this blog also has neat illustrations on.md). These belong with broader [[learning-resources]] and [[deep-learning-fundamentals]].

## Modern attention variants (the efficiency zoo)

Since the original MHA, a family of variants has emerged, almost all motivated by reducing the memory and compute cost of attention (especially the KV cache) without losing quality. By 2026 the canonical list practitioners are expected to know is MHA, GQA, MLA, SWA, and DSA (sources: 2025-12-01-Jonathan Whitaker-This video by @jbhuang0604 manages to cr.md; 2026-03-22-AVB-Go check out this incredible blog guys..md):

- **GQA (Grouped-Query Attention)** — multiple query heads share a smaller number of key/value heads, shrinking the KV cache (source: 2026-03-22-AVB-Go check out this incredible blog guys..md).
- **MLA (Multi-head Latent Attention)** — compresses keys and values into a lower-dimensional latent representation, popularized by DeepSeek (source: 2026-03-22-AVB-Go check out this incredible blog guys..md).
- **SWA (Sliding Window Attention)** — each token only attends to a fixed-size local window rather than the full sequence (source: 2026-03-22-AVB-Go check out this incredible blog guys..md).
- **DSA (DeepSeek Sparse Attention)** — a sparse pattern that attends to a selected subset of tokens (sources: 2026-03-22-AVB-Go check out this incredible blog guys..md; 2026-04-16-Piotr Mazurek-deepdive into the economics of DeepSeek.md).

Sebastian Raschka's "visual guide to modern LLM attention variants" collects all of these figures in one place and is repeatedly cited as the best single reference on the topic (sources: 2026-03-22-Sebastian Raschka-A visual guide to modern LLM attention v.md; 2026-03-22-AVB-Go check out this incredible blog guys..md). A concise video refresher by @jbhuang0604 covers MHA, GQA, MLA and DSA and the differences between them (source: 2025-12-01-Jonathan Whitaker-This video by @jbhuang0604 manages to cr.md).

**Trend over time**: the bookmarks show a clear shift. The 2023 material (source: 2023-07-31-Benjamin Warner-I've written up my study group lectures.md) and 2025 fundamentals (source: 2025-10-09-Probability and Statistics-The math behind self-attention powers mo.md) treat plain MHA as "the" attention. By late 2025–2026, the bookmarked discourse assumes plain MHA is largely superseded in frontier models by GQA/MLA/SWA/DSA for efficiency reasons (sources: 2025-12-01-Jonathan Whitaker-This video by @jbhuang0604 manages to cr.md; 2026-03-22-AVB-Go check out this incredible blog guys..md). Anyone learning from the 2023 series should treat its MHA as foundational but no longer state-of-the-art. These variants connect tightly to [[inference-optimization]] and [[quantization]] because their main payoff is cheaper serving.

### The economics of sparse attention

DSA is not just an architecture choice; it materially changes serving economics. A 2026 deep-dive analyzes how DeepSeek Sparse Attention affects the profit margins of serving Claude-Code-like products at scale (source: 2026-04-16-Piotr Mazurek-deepdive into the economics of DeepSeek.md). This ties attention-variant selection directly to [[inference-optimization]] and [[ai-product-design]] / unit economics rather than pure model quality.

## Flash Attention and high-performance kernels

The other axis of progress is not the math but how attention is executed on the GPU. **Flash Attention** is the canonical IO-aware, fused attention kernel; by 2026 implementing it (or attention) from scratch is a standard live-interview task (more below).

Custom kernels are where much of the real speed lives:

- **Triton kernels** — a blog/thread walks through the design and intuitions behind FLA's softmax attention kernel in Triton, arguing kernel code is the best teacher for ML internals (source: 2025-09-24-nathan chen-(16) triton kernels are a great way to.md).
- **ThunderKittens (TK)** — a compact DSL for high-performance AI GPU kernels. A detailed 2026 writeup dissects its tile abstractions (register/shared/tensor-memory tiles), global layouts, warp/warpgroup compute, TMA, swizzling, Hopper WGMMA, Blackwell tcgen05, 2xSM MMA, Cluster Launch Control, and pipeline templates (source: 2026-05-21-Hamza Elshafie-New in-depth blog post Dissecting Thun.md). As a benchmark, a TK non-causal attention prefill kernel beat **FlashAttention-2 by ~1.55x on average** on an H100 PCIe across sequence lengths, and closely tracked **FlashAttention-3**, where FA3 was only ~1.05x–1.17x faster on the longer sequences (source: 2026-05-21-Hamza Elshafie-New in-depth blog post Dissecting Thun.md). This means that, as of mid-2026, hand-tuned DSL kernels can already exceed FA2 and approach FA3 — useful context for [[gpu-cuda-and-kernels]].
- **dflash (dynamic flash attention) on MLX** — an Apple-Silicon-oriented implementation. One report claims a ~2x throughput boost serving Qwen3.6 (~80 → ~180 tok/sec) on a Raspberry Pi running MLX after porting dflash, though this is a single anecdotal benchmark, not a controlled result (source: 2026-04-19-Esteban-left my pi-autoresearch all night long.md).

The deeper systems context — TMA, swizzling, WGMMA, tensor memory — lives in [[gpu-cuda-and-kernels]] and [[distributed-training-and-systems]].

### Paged attention and the KV cache

Serving-side, **paged attention** manages the KV cache like virtual memory pages to avoid fragmentation and enable high-throughput batched inference; a bookmarked blog gives an illustrated in-depth explanation (source: 2025-09-12-λux-solid in-depth explanation of paged atte.md). It is closely tied to **KV caching** and **continuous batching**, which another illustrated blog walks through end to end (source: 2025-11-25-merve-this blog also has neat illustrations on.md). A later write-up treats PagedAttention and RadixAttention as complementary — virtual-memory paging for intra-request allocation versus prefix-tree caching (source: 2026-07-27-prasanna-PagedAttention & RadixAttention.md). These serving-side attention techniques belong primarily to [[inference-optimization]].

## Attention as kernel regression (the theory connection)

There is a clean mathematical bridge between attention and classical statistics: attention can be viewed as a form of **kernel regression** (a Nadaraya–Watson-style weighted average where softmax(QK^T) plays the role of the kernel weights). Peyman Milanfar lays this out in a 10-slide visual explainer (source: 2025-10-04-Peyman Milanfar-How Kernel Regression is related to Atte.md). A student class project pursued the same kernels↔self-attention connection and found attention can learn periodic functions, producing visually striking learned attention patterns (source: 2025-10-05-Rishabh Anand (in SF)-This is a super cool topic! I did a clas.md). This framing connects attention to [[math-foundations]] and [[embeddings-and-representations]].

## Attention sinks

An empirically observed phenomenon: LLMs develop **attention sinks** — positions (often the first token) that absorb a large share of attention mass. Notably, some of these sinks are functionally useful rather than mere artifacts, which is part of why they are considered fascinating rather than purely a bug (source: 2025-09-12-Yacine Mahdid-the emergence of attention sinks in LLMs.md). The same "sink" pattern recurs in vision tokens (see below). Attention sinks are a recurring topic in mechanistic interpretability and overlap with [[long-context-and-positional-encoding]].

## Attention in Vision-Language Models (spatial reasoning failures)

Two linked ICML 2025 bookmarks open the black box on why VLMs fail at even simple spatial questions like "where is A relative to B." The finding: **~90% of tokens are visual, yet they receive only ~10% of the attention**, and there is a classic "attention sink" effect but for vision tokens (sources: 2025-11-19-Manling Li-While discussing spatial intelligence of.md; 2025-05-02-Shiqi Chen-🚀🔥 Thrilled to announce our ICML25 pap.md). Crucially, simply giving vision tokens more attention does NOT help; what works is **sharpening** attention to excite the correct region (source: 2025-11-19-Manling Li-While discussing spatial intelligence of.md). Their **adaptive sharpening** approach (sharpen when the model is confident, smooth when unsure) lifted controlled accuracy on the What's Up benchmark from **48.2% to 98.2%** (source: 2025-11-19-Manling Li-While discussing spatial intelligence of.md). The authors frame this as a mechanistic-interpretability look at attention behavior rather than a robust deployable method (source: 2025-11-19-Manling Li-While discussing spatial intelligence of.md). This is directly relevant to [[multimodal-and-vision]].

## Attention in interviews

By 2026, implementing attention from scratch had become a standard live-coding interview task at frontier labs. Reports state that Anthropic and OpenAI ask candidates to implement attention mechanisms from scratch in live rounds, with free repos circulating that cover the topic (source: 2026-04-18-Vyom-bookmark this!!!.md). AI-engineering interviews also frequently ask about the variant forms — MLA, MHA, GQA, and MLHA; Karthik Sathish wrote a beginner-to-advanced explainer covering those variants (source: 2026-07-23-Karthik Sathish-One of the most asked questions during AI Engineering Interview is about Attention..md). A (humorous, exaggerated) tweet frames the Mistral process as "implement Flash Attention from scratch, 5-minute timer, no mistakes" — clearly a joke about difficulty rather than a literal spec (source: 2026-02-12-Casper Hansen-welcome to the mistral interview process.md). The practical takeaway for [[career-and-interviews]]: be able to write self-attention (and ideally a Flash-Attention-style fused version) by hand. The hands-on exercise above (basic → optimized → CUDA) is a good preparation path (source: 2025-04-30-Raj Dabre-Here's a simple exercise which you can t.md).

## Related pages

- [[transformers-architecture]]
- [[long-context-and-positional-encoding]]
- [[inference-optimization]]
- [[gpu-cuda-and-kernels]]
- [[multimodal-and-vision]]
- [[math-foundations]]
- [[career-and-interviews]]
- [[model-architectures]]
- [[learning-resources]]
- [[quantization]]
