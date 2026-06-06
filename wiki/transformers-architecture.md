---
# Transformer Architecture

**Summary**: How transformer models actually work — the flow from tokens through embeddings, attention, feed-forward networks, normalization and residual connections, plus the design history that led there and the modern variants layered on top of the original 2017 design.

**Sources**: 2026-02-12-Andrej Karpathy-New art project..md, 2025-10-28-krupa-I spent months illustrating how Transfor.md, 2025-10-04-Ahmad-- you are.md, 2026-05-25-Raytar-he tested 5760 architectures at Google f.md, 2024-10-12-ℏεsam-here is my list of all the essentials of.md, 2025-10-18-ℏεsam-Stanford just released a new course for.md, 2023-07-31-Benjamin Warner-I've written up my study group lectures.md, 2025-04-10-Sean Welleck-Had a fun time giving the tutorial at.md, 2025-09-12-Yacine Mahdid-the emergence of attention sinks in LLMs.md, 2025-10-08-Jiacheng Liu-Ever wondered what CAN'T be transformed.md, 2025-04-26-François Fleuret-What do you think are the most important.md, 2025-10-25-lucy 🐧-datapoint when i was helping @cis_femal.md, 2024-04-22-Jarek Wilkiewicz-If you're looking to learn about how Tra.md, 2025-08-24-Sumanth-Stanford University released the best ch.md, 2026-05-08-tetsuo-Forty minutes of whiteboard. The full tr.md, 2025-08-12-Dorsa-Awesome that people find the ML from scr.md

**Last updated**: 2026-06-06

---

The transformer is the architecture underneath essentially every modern large language model. This page covers the end-to-end forward pass and the structural design; the [[attention-mechanisms]] page goes deeper on attention specifically, and [[long-context-and-positional-encoding]] covers position information in detail.

## The forward pass, top to bottom

The cleanest mental model of a transformer is a single pipeline that turns text into a probability distribution over the next token. Walking it bottom to top: text is split into tokens, tokens become embeddings ("you are now a floating point number in 4D space"), positional information is added, the embeddings are pushed through stacked attention layers interleaved with normalization and activations, and the top layer emits logits — at which point you have inferred one token (source: 2025-10-04-Ahmad-- you are.md). The same outline shows up in curricula again and again: tokenization → embeddings → attention → architecture, then the surrounding machinery (source: 2025-10-18-ℏεsam-Stanford just released a new course for.md).

The earliest list of "essentials" in this archive already names the core components — token embeddings, positional embeddings, self-attention, transformers, Q/K/V, causal and multi-head attention — and treats the Llama-2 architecture as a capstone recap that ties them together (source: 2024-10-12-ℏεsam-here is my list of all the essentials of.md). See [[tokenization]] for the input stage and [[embeddings-and-representations]] for the embedding stage.

## Karpathy's claim: the irreducible core is small

A useful sanity check on what is essential versus what is just efficiency comes from Andrej Karpathy's February 2026 "art project": train and inference for GPT in 243 lines of pure, dependency-free Python. He claims this is the *full* algorithmic content of a GPT and that he "cannot simplify this any further" — everything beyond it (kernels, parallelism, caching) exists only for efficiency, not correctness (source: 2026-02-12-Andrej Karpathy-New art project..md). This frames a recurring theme in the archive: the transformer's logic is genuinely compact, and the rest of the stack is optimization.

That compactness is why "implement a transformer from scratch" is such a common learning exercise. Benjamin Warner wrote it up as a two-part PyTorch series, "Creating Transformers from Scratch" — Part 1 on the attention mechanism, Part 2 on the rest of the transformer (source: 2023-07-31-Benjamin Warner-I've written up my study group lectures.md). Dorsa's "ML from scratch" GitHub repo added transformer implementations to explore hands-on (source: 2025-08-12-Dorsa-Awesome that people find the ML from scr.md). And the reproductions go down to the metal: one person studied the full architecture on a whiteboard for forty minutes, then implemented it in C in vim (source: 2026-05-08-tetsuo-Forty minutes of whiteboard. The full tr.md), while motivated students with zero background were able to write a performant transformer forward pass in Triton by the end of a 5-day class (source: 2025-10-25-lucy 🐧-datapoint when i was helping @cis_femal.md) — the Triton/kernel angle belongs to [[gpu-cuda-and-kernels]].

## Why it is built this way (the design history)

The architecture did not appear fully formed; it is a sequence of fixes to prior designs. The cleanest narrative path is RNNs → Attention → Multi-Head Attention → Feed-Forward Networks → Positional Encoding, where each step is motivated by the limitations of the one before it (source: 2025-10-28-krupa-I spent months illustrating how Transfor.md). RNNs processed sequences step by step and struggled to carry information across long ranges; attention let every position look directly at every other position; multi-head attention runs that lookup several times in parallel to capture different relationships; the FFN adds per-token nonlinear processing; and because attention is order-agnostic, positional encoding is bolted on to reintroduce sequence order (source: 2025-10-28-krupa-I spent months illustrating how Transfor.md).

The broader framing — how transformers "ate" the other architectures and replaced CNNs/RNNs across domains — is the subject of Lucas Beyer's (Google DeepMind) overview lecture (source: 2024-04-22-Jarek Wilkiewicz-If you're looking to learn about how Tra.md). For what came before and the alternatives still being explored, see [[deep-learning-fundamentals]] and [[model-architectures]].

## Core components of a transformer block

Each transformer layer is a repeated block. The recurring components named across these sources are:

- **Self-attention with Q/K/V.** Query, key, and value projections let each token decide "who am I allowed to pay attention to," and multi-head attention does this several times in parallel (source: 2025-10-04-Ahmad-- you are.md). Causal (masked) attention restricts a token to attend only to earlier positions, which is what makes a decoder autoregressive (sources: 2024-10-12-ℏεsam-here is my list of all the essentials of.md; 2025-10-04-Ahmad-- you are.md). Full treatment lives in [[attention-mechanisms]].
- **Feed-forward network (FFN).** A per-position MLP that does the bulk of the nonlinear transformation between attention layers (source: 2025-10-28-krupa-I spent months illustrating how Transfor.md).
- **Normalization and activations.** LayerNorm and RMSNorm keep activations stable; GELU, SiLU, and ReLU are the common nonlinearities — they "make the network stable and smooth" (source: 2025-10-04-Ahmad-- you are.md). The "normalize, activate, repeat" loop is the block's heartbeat (source: 2025-10-04-Ahmad-- you are.md).
- **Positional encoding.** Absolute ("I am position 5"), rotary / RoPE ("I am a sine wave"), and ALiBi (scales attention by distance) are the three families called out (source: 2025-10-04-Ahmad-- you are.md). RoPE in particular is treated as standard in modern stacks (sources: 2024-10-12-ℏεsam-here is my list of all the essentials of.md; 2025-10-18-ℏεsam-Stanford just released a new course for.md). See [[long-context-and-positional-encoding]].

The residual stream — the additive backbone that carries representations through the stack and into which every block writes — is implicit in the "smash inputs through attention layers, normalize, activate, repeat" description (source: 2025-10-04-Ahmad-- you are.md); none of these bookmarks treat the residual stream as an interpretability object in its own right, so that framing is an orphan concept here.

## From logits to the next token (decoding)

Once the top layer produces logits, sampling turns them into a token. The named knobs are temperature (how chaotic), top-k (sample from the top K options), and top-p / nucleus sampling (sample from the smallest set of tokens whose probabilities sum to p); beam search is mentioned only to be waved off (sources: 2025-10-04-Ahmad-- you are.md; 2024-10-12-ℏεsam-here is my list of all the essentials of.md). "Types of decoding" is also flagged as a foundational LLM topic in the Stanford CME295 syllabus (source: 2025-10-18-ℏεsam-Stanford just released a new course for.md).

## Modern variants layered on top of 2017

The original encoder-decoder transformer is rarely shipped unchanged. Across the 2024-2025 sources the standard production additions are:

- **KV cache** — store past keys and values so old tokens are not reprocessed; described as the "cheat code" that turns a large model from unusably slow into real-time (sources: 2025-10-04-Ahmad-- you are.md; 2024-10-12-ℏεsam-here is my list of all the essentials of.md). See [[inference-optimization]].
- **Grouped-query attention (GQA)** — fewer key/value heads than query heads, for faster inference without much quality loss (sources: 2025-10-04-Ahmad-- you are.md; 2024-10-12-ℏεsam-here is my list of all the essentials of.md).
- **Mixture of Experts (MoE)** — route each token to a subset of expert sub-networks so only a fraction of total parameters activate per token (e.g. ~3B of 80B) (source: 2025-10-04-Ahmad-- you are.md). MoE and types of decoding are explicitly part of the modern transformer curriculum (source: 2025-10-18-ℏεsam-Stanford just released a new course for.md).
- **Long-context mechanisms** — sliding-window attention, infini-attention, and memory layers extend the usable context beyond the dense-attention limit (sources: 2025-10-04-Ahmad-- you are.md; 2024-10-12-ℏεsam-here is my list of all the essentials of.md).
- **Flash Attention** — an attention implementation that is now standard cheatsheet material alongside the architecture itself (source: 2025-08-24-Sumanth-Stanford University released the best ch.md).

Note the shift over time: the 2024 "essentials" list (source: 2024-10-12-ℏεsam-here is my list of all the essentials of.md) already includes RoPE, KV cache, infini-attention, MoE and GQA, and by the 2025 Stanford CME295 syllabus these are baseline rather than advanced (source: 2025-10-18-ℏεsam-Stanford just released a new course for.md). Treat any "vanilla transformer" description that stops at the 2017 design (e.g. absolute positional encoding, standard multi-head attention, no KV cache) as a teaching simplification, not what frontier [[open-models]] and [[frontier-models]] actually run as of 2026.

## "What's the most important improvement since 2017?" — and a contrarian answer

In April 2025 François Fleuret openly asked the community what the most important improvements to the 2017 transformer architecture are (source: 2025-04-26-François Fleuret-What do you think are the most important.md) — a sign that even practitioners treat the post-2017 additions (RoPE, MoE, GQA, Flash Attention, long-context tricks) as the substance of progress.

There is a sharp contradiction with that view in the archive. A May 2026 bookmark relays Hyung Won Chung's MIT talk: he tested 5760 neural architectures at Google for a full year, and the winner was still the original 2017 Transformer; he reportedly told MIT that 99% of AI research is "theater" (source: 2026-05-25-Raytar-he tested 5760 architectures at Google f.md). So two defensible positions coexist as of 2026-06-06: (a) the meaningful gains are the incremental architectural improvements stacked on top (the Fleuret-thread framing, source: 2025-04-26-François Fleuret-What do you think are the most important.md), versus (b) the 2017 core has proven remarkably hard to beat and most "new architecture" work does not survive contact with scale (the Chung framing, source: 2026-05-25-Raytar-he tested 5760 architectures at Google f.md). The honest synthesis: the *block structure* of 2017 has held up, while the *details* (positions, attention sparsity, expert routing, KV handling) are where real improvement happened — these are not actually in conflict, just emphasizing different layers. Note also that the Chung claim arrives secondhand via a promotional tweet, so the "5760 architectures / 99% theater" specifics should be verified against the talk itself.

## Failure modes and curiosities

Two phenomena worth knowing about:

- **Attention sinks.** LLMs tend to dump excess attention onto a few tokens (often the first), and — counterintuitively — some of these sinks turn out to be functionally useful rather than pure artifacts (source: 2025-09-12-Yacine Mahdid-the emergence of attention sinks in LLMs.md).
- **Fixed points / repetition.** Some input token sequences are "fixed points": prompt the model with one and it will decode that same token forever, which connects to the broader repetition problem in language models (source: 2025-10-08-Jiacheng Liu-Ever wondered what CAN'T be transformed.md).

## Transformers beyond language

The architecture is not limited to text. Sean Welleck gave a "Transformers for Mathematics" tutorial at the Simons Institute, with public slides and code/exercises, applying transformers to mathematical reasoning (source: 2025-04-10-Sean Welleck-Had a fun time giving the tutorial at.md) — connecting to [[reasoning-models]]. Vision and audio transformers are likewise treated as direct descendants of the same design ([[multimodal-and-vision]], [[speech-and-audio]]).

## Where to learn it

The recurring high-quality study resources in this archive: Stanford's CME295 "Transformers & Large Language Models" by the Amidi brothers, with free YouTube videos and a syllabus running from tokenization through agentic workflows (source: 2025-10-18-ℏεsam-Stanford just released a new course for.md); Stanford's free LLM/transformer cheatsheets covering self-attention through MoE and quantization (source: 2025-08-24-Sumanth-Stanford University released the best ch.md); Lucas Beyer's overview lecture (source: 2024-04-22-Jarek Wilkiewicz-If you're looking to learn about how Tra.md); Benjamin Warner's from-scratch PyTorch series (source: 2023-07-31-Benjamin Warner-I've written up my study group lectures.md); Dorsa's "ML from scratch" repo (source: 2025-08-12-Dorsa-Awesome that people find the ML from scr.md); and Karpathy's 243-line GPT for the irreducible core (source: 2026-02-12-Andrej Karpathy-New art project..md). More collected in [[learning-resources]].

## Related pages

- [[attention-mechanisms]]
- [[long-context-and-positional-encoding]]
- [[tokenization]]
- [[embeddings-and-representations]]
- [[model-architectures]]
- [[inference-optimization]]
- [[gpu-cuda-and-kernels]]
- [[deep-learning-fundamentals]]
- [[learning-resources]]
- [[reasoning-models]]
- [[frontier-models]]
- [[open-models]]
