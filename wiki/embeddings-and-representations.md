---
# Embeddings & Representations

**Summary**: How text (and multimodal) data is turned into vectors that capture meaning — from word2vec foundations through the modern zoo of embedding types (dense, sparse, Matryoshka, multi-vector), long-context embedding, the LLM2Vec-Gen paradigm shift, and the indexing/search machinery (HNSW, ANN tuning) that makes vectors usable at scale.

**Sources**: 2024-04-22-Rohan Paul-Brilliant idea in this paper - LongEmbe.md, 2024-12-17-Bo-My favourite 7 @JinaAI_ tech blogs of 20.md, 2025-03-14-Raj Dabre-If you are new to deep learning and are.md, 2025-07-29-Bo-Finally, a 45 page literature review of.md, 2025-07-29-ℏεsam-a few months ago i shared this interacti.md, 2025-08-09-Nirant-Apple just dropped a killer open-source.md, 2025-09-09-Victoria Slocum-Think all embeddings work the same way.md, 2025-09-24-Victoria Slocum-How does HNSW actually work.md, 2025-12-02-Isaac Flath-Q Why is semantic search for code comin.md, 2026-03-12-Siva Reddy-LLM2Vec-Gen represents a major paradigm.md, 2026-03-12-Vaibhav Adlakha-Your LLM already knows the answer. Why i.md, 2026-03-28-Liquidity Goblin-In an effort to try stop seeing so much.md, 2026-04-22-Jo Kristian Bergum-You know me as the BM25 guy, but embeddi.md

**Last updated**: 2026-06-06

---

An **embedding** maps a piece of data (a word, a sentence, a document, an image patch, or even an LLM's internal state) to a vector of numbers, such that semantically similar things land near each other in vector space. This page collects the conceptual taxonomy, the long-context and "generative embedding" frontiers, and the indexing infrastructure. For how embeddings are consumed in applications, see [[retrieval-augmented-generation]] and [[vector-search]].

## Where to start: word2vec and the fundamentals

The classic on-ramp to representation learning is **word2vec**. The recommendation is to read the paper (co-authored by Jeff Dean), understand the math behind the CBOW and Skip-gram objectives and **negative sampling**, implement it yourself (bonus for GPU/CPU parallelism), train on a few million to a billion tokens, then retrieve nearest words and inspect the results (source: 2025-03-14-Raj Dabre-If you are new to deep learning and are.md). The claim is that doing this end-to-end gives you a grasp of "the most fundamental parts of deep learning and essentially the building blocks of modern day AI/ML" (source: 2025-03-14-Raj Dabre-If you are new to deep learning and are.md). This connects to [[deep-learning-fundamentals]] and [[learning-resources]].

For a more current and visual treatment, there is an interactive Hugging Face blog post, "LLM embeddings explained," that walks through how embeddings work in modern LLMs (source: 2025-07-29-ℏεsam-a few months ago i shared this interacti.md). For a comprehensive survey, a 45-page literature review covers text embedding models, datasets, evaluation methods, and training methods in one place (source: 2025-07-29-Bo-Finally, a 45 page literature review of.md) — useful background for [[research-reading]].

## The six types of embeddings

A practical taxonomy distinguishes six embedding types, each with distinct trade-offs (source: 2025-09-09-Victoria Slocum-Think all embeddings work the same way.md):

- **Sparse** — keyword-based representations where most values are zero. Strong for exact matching, weak for semantic understanding. (This is the lineage of BM25-style lexical search; see [[vector-search]].)
- **Dense** — the most common type; every dimension carries a value, capturing semantic meaning well. They come in many lengths.
- **Quantized** — compressed dense embeddings using fewer bits per dimension to cut memory. See [[quantization]].
- **Binary** — ultra-compressed (only 0s and 1s); extremely fast similarity computation at the cost of accuracy.
- **Matryoshka (variable-dimension)** — trained so that earlier dimensions carry more information than later ones, letting you truncate a 3072-dim vector down to, say, 512 dims and still get strong performance. This is a training-time property, not a post-hoc trick (source: 2025-09-09-Victoria Slocum-Think all embeddings work the same way.md).
- **Multi-vector (ColBERT)** — instead of one vector per object, you get many vectors representing parts of the object (tokens for text, patches for images). This enables **late interaction**: comparing individual parts of texts rather than whole documents, which is more nuanced than single-vector matching.

Selection guidance: dense for general semantic search; Matryoshka when you need flexible performance/cost trade-offs; multi-vector for precise text matching; quantized/binary when storage and speed dominate (source: 2025-09-09-Victoria Slocum-Think all embeddings work the same way.md). Modern vector databases (Weaviate is cited as an example) support all of these so you can experiment per use case (source: 2025-09-09-Victoria Slocum-Think all embeddings work the same way.md).

## Late interaction, ColBERT, and the multi-vector resurgence

ColBERT and late interaction predate the 2025 taxonomy above — they featured among Jina AI's favorite 2024 technical blogs, alongside posts on DSPy prompt optimization, rephrased labels improving zero-shot text classification by ~30%, **late chunking** for long-context embedding models, the text-image **modality gap** in CLIP, multilingual embeddings via contrastive learning, and scaling test-time compute for embedding models (source: 2024-12-17-Bo-My favourite 7 @JinaAI_ tech blogs of 20.md). Note that scaling test-time compute for embeddings (2024) foreshadows the 2026 generative-embedding work below; the idea that more "thinking" yields better representations has been building for a while.

By late 2025, multi-vector architecture is credited as the reason semantic search for code (used by tools like Cursor and mgrep) is "coming back" (source: 2025-12-02-Isaac Flath-Q Why is semantic search for code comin.md). The mechanism: **token-level (not chunk-level) embeddings combined with extreme quantization**, which yields much lower token usage and better responses when used (source: 2025-12-02-Isaac Flath-Q Why is semantic search for code comin.md). This is a concrete, recent application of the multi-vector + quantization combination described abstractly in the taxonomy. See [[ai-coding-tools]] and [[coding-agents]].

The CLIP modality gap and multilingual contrastive embeddings link this page to [[multimodal-and-vision]].

## Long-context embeddings

A persistent gap: while LLM context windows pushed past 1M tokens, embedding models long stayed confined to narrow windows (often ≤8k tokens), blocking use cases like embedding whole legal contracts (source: 2024-04-22-Rohan Paul-Brilliant idea in this paper - LongEmbe.md). The **LongEmbed** paper showed you can extend existing embedding models' context from as low as 512 tokens up to 32k **without additional training**, by borrowing context-extension tricks: parallel context windows, reorganized position IDs, and position interpolation (source: 2024-04-22-Rohan Paul-Brilliant idea in this paper - LongEmbe.md).

Key nuances (source: 2024-04-22-Rohan Paul-Brilliant idea in this paper - LongEmbe.md):
- Models using **Absolute Position Encoding (APE)** can improve via fine-tuning while preserving original behavior on short inputs.
- **RoPE** models have a clear advantage for context extension, with techniques like **NTK-Aware Interpolation** and **SelfExtend** designed specifically for them.

This is the same positional-encoding machinery that governs LLM context length — see [[long-context-and-positional-encoding]]. A complementary, training-side approach to long documents is **late chunking** (source: 2024-12-17-Bo-My favourite 7 @JinaAI_ tech blogs of 20.md), which embeds chunks while still conditioning on the full-document context rather than chunking blindly first. Caveat: LongEmbed is from April 2024; by 2026 many production embedding models ship with natively long context, so the "embedding models max out at 8k" framing is largely **outdated** as a description of the current model landscape, though the extension techniques remain instructive.

## LLM2Vec-Gen: the generative-embedding paradigm shift

The most recent and conceptually significant entry. **LLM2Vec-Gen** (March 2026) inverts the usual setup: instead of encoding the *query*, a frozen LLM produces an embedding of the *answer* it would generate — in a single forward pass, without ever generating the answer text (sources: 2026-03-12-Siva Reddy-LLM2Vec-Gen represents a major paradigm.md; 2026-03-12-Vaibhav Adlakha-Your LLM already knows the answer. Why i.md).

Core claims (sources: 2026-03-12-Siva Reddy-LLM2Vec-Gen represents a major paradigm.md; 2026-03-12-Vaibhav Adlakha-Your LLM already knows the answer. Why i.md):
- **Self-supervised** and SOTA, achieved while the LLM stays **completely frozen** — so it inherits the base model's instruction-following, safety, and reasoning "for free."
- The embedding captures *reasoning*. The example given: "solve x² + 3x − 4 = 0" has zero reasoning in the query, but the LLM's response does; encoding the response captures that reasoning. Consequently, results **scale with model size** — smarter LLMs automatically yield better embeddings.
- It is framed as the first demonstration of Yann LeCun's **JEPA** for text embeddings: the alignment loss predicts in *representation space* rather than token space, while a reconstruction loss keeps embeddings **decodable** back into text (the frozen LLM can decode the embedding).

Open frontiers it points to: a full JEPA for language with shared teacher/student LLM; LLMs reasoning in *compressed* space without generating text; and agents reasoning in and communicating via "compression tokens" instead of text (source: 2026-03-12-Siva Reddy-LLM2Vec-Gen represents a major paradigm.md). This ties representation learning directly to [[reasoning-models]] and [[model-architectures]], and the agent-communication angle to [[multi-agent-systems]] and [[agent-memory-and-knowledge]].

This is a genuine shift from the older "encode the question, match against encoded documents" mental model implicit in the 2024–2025 sources above: as of March 2026, the leading-edge idea is to embed what the model *knows the answer to be*, not the literal input.

## Indexing and search: HNSW and ANN at scale

Embeddings are only useful if you can find nearest neighbors fast. The dominant algorithm behind most modern vector databases is **HNSW (Hierarchical Navigable Small World)** (source: 2025-09-24-Victoria Slocum-How does HNSW actually work.md):

- **Index structure**: a hierarchy of layers. Top layers hold only long-range connections; the bottom layer holds *all* vectors with dense local connections; each layer down adds more vectors and shorter-range edges (source: 2025-09-24-Victoria Slocum-How does HNSW actually work.md).
- **Search**: analogous to international travel — a long-distance flight (top layer) gets you near the destination, a train (middle layers) reaches the right town, a bike (bottom layer) reaches the exact spot. Each layer's nearest-neighbor list seeds the next layer down, so higher layers let you "jump over" tons of irrelevant data without scoring it (source: 2025-09-24-Victoria Slocum-How does HNSW actually work.md).
- **Key tunable parameters** (source: 2025-09-24-Victoria Slocum-How does HNSW actually work.md): `maxConnections` (graph density; default ~32; more = better accuracy, slower search), `ef`/`efConstruction` (size of the dynamic candidate list during search/indexing; higher = more accurate, slower), and the `distance` metric. Conceptually it is "a high-dimensional skip list," fast even at billion scale.

Tuning these in practice gets hard. A Hornet team post on **ANN (approximate nearest neighbor) tuning at 100M scale** covers **embedding bias, graph connectivity, and the quantization ceiling** for vector search (source: 2026-04-22-Jo Kristian Bergum-You know me as the BM25 guy, but embeddi.md) — the practical upper bound on how far you can compress before recall collapses, which connects the [[quantization]] story directly to the search-quality story. Notably this comes from Jo Kristian Bergum, known as "the BM25 guy," underscoring that strong systems blend lexical (sparse) and dense retrieval. See [[vector-search]] for the database/serving side.

## Visualizing and auditing embeddings

To make sense of large embedding sets, Apple released the open-source **Embedding Atlas**, a tool for visualizing large text+metadata datasets with real-time UMAP projections, multi-million-point rendering via WebGPU (WebGL fallback), automatic clustering with labels, faceted search across metadata, kernel-density contours for spotting clusters/outliers, and cross-linked scatterplot + table views (source: 2025-08-09-Nirant-Apple just dropped a killer open-source.md). You upload a `.jsonl`/`.csv` of text + vector + metadata and it handles clustering, labeling, and layout. It is compared to Nomic's Atlas and pitched as "the LLM-native version of Tableau," useful for RAG evals, search tuning, clustering explainability, and dataset audits (source: 2025-08-09-Nirant-Apple just dropped a killer open-source.md). This supports work in [[llm-evaluation]] and [[datasets-and-data-quality]].

## Embedding geometry as a signal

A side finding worth noting: when training an AI-detection model, LLM-generated text and human-written text turned out to be **largely linearly separable in embedding space**, implying a simple linear classifier can often distinguish AI-generated content (source: 2026-03-28-Liquidity Goblin-In an effort to try stop seeing so much.md). This is an informal single-practitioner observation rather than a peer-reviewed result, so treat the "largely linearly separable" claim with caution and as needing verification. It illustrates a broader point: structure in embedding space carries information well beyond similarity search — relevant to [[ai-safety-and-policy]] and [[datasets-and-data-quality]].

## Related pages

- [[vector-search]]
- [[retrieval-augmented-generation]]
- [[long-context-and-positional-encoding]]
- [[quantization]]
- [[multimodal-and-vision]]
- [[reasoning-models]]
- [[deep-learning-fundamentals]]
- [[llm-evaluation]]
- [[datasets-and-data-quality]]
- [[ai-coding-tools]]
