---
# Vector Databases & Search

**Summary**: How modern vector search works — the embedding types you can index, the ANN algorithms (chiefly HNSW) and quantization tricks that make billion-scale retrieval fast, and the retrieval-quality techniques that matter more than swapping embedding models. Covers tools (Weaviate, ChromaDB, FAISS, Apple's Embedding Atlas) and the late-interaction / multi-vector revival.

**Sources**: 2025-09-24-Victoria Slocum-How does HNSW actually work.md, 2025-09-09-Victoria Slocum-Think all embeddings work the same way.md, 2025-12-02-Isaac Flath-Q Why is semantic search for code comin.md, 2026-05-21-aditya-“design a RAG pipeline for 10M docs with.md, 2025-06-24-jason-why your rag system feels broken it's s.md, 2025-08-18-Weaviate AI Database-Still struggling with RAG retrieval qual.md, 2025-08-09-Nirant-Apple just dropped a killer open-source.md, 2025-10-02-Ashutosh Maheshwari-Database stuff I’d study if I wanted to.md, 2025-12-03-Antoine Chaffin-The thread is already very cool, but the.md, 2025-12-06-Nirant-I suspect the 70%ile often understimates.md, 2026-04-22-Jo Kristian Bergum-You know me as the BM25 guy, but embeddi.md, 2025-04-26-jason-15 minutes to everything you need to kno.md

**Last updated**: 2026-06-06

---

Vector search is the retrieval substrate underneath most [[retrieval-augmented-generation]] systems and [[agent-memory-and-knowledge]]: you turn objects into vectors (see [[embeddings-and-representations]]), index them, and find nearest neighbors to a query vector. This page covers the vector types you can store, the indexing algorithms that make search fast, and the retrieval-quality techniques that separate working systems from broken ones.

## The embedding types you can index

Not all embeddings are the same vector. There are at least six distinct kinds, each with different storage/speed/accuracy trade-offs (source: 2025-09-09-Victoria Slocum-Think all embeddings work the same way.md):

- **Sparse embeddings** — keyword-style representations where most values are zero; great for exact matching, weak on semantics. This is the family that classic lexical search (BM25) lives in.
- **Dense embeddings** — the common case, every dimension has a value; capture semantic meaning well and come in many lengths.
- **Quantized embeddings** — compressed dense vectors using fewer bits per dimension to save memory (see [[quantization]]).
- **Binary embeddings** — ultra-compressed to 0s and 1s; very fast similarity math (Hamming distance) at reduced accuracy.
- **Matryoshka (variable-dimension) embeddings** — trained so earlier dimensions carry more information; you can truncate a 3072-dim vector to 512 dims and keep most of the performance, giving a tunable performance/cost knob (source: 2025-09-09-Victoria Slocum-Think all embeddings work the same way.md).
- **Multi-vector (ColBERT-style)** — one vector per part of an object (per token for text, per patch for images) instead of one vector per document, enabling **late interaction**: comparing individual parts rather than whole documents.

Rule of thumb from the same source: dense for general semantic search, Matryoshka when you need flexible cost/quality trade-offs, multi-vector for precise text matching, and quantized/binary when storage and speed dominate (source: 2025-09-09-Victoria Slocum-Think all embeddings work the same way.md). Modern vector databases like Weaviate aim to support all of these in one engine so you can experiment (source: 2025-09-09-Victoria Slocum-Think all embeddings work the same way.md).

## HNSW: the workhorse ANN index

Exhaustive nearest-neighbor search doesn't scale, so vector DBs use **approximate nearest neighbor (ANN)** indexes. The dominant one is **HNSW (Hierarchical Navigable Small World)** — the algorithm behind most modern vector databases (source: 2025-09-24-Victoria Slocum-How does HNSW actually work.md).

How the index is built: HNSW is essentially a high-dimensional skip list. It creates a hierarchy of layers — top layers hold only long-range connections, the bottom layer holds *all* vectors with dense local connections, and each layer down adds more vectors and shorter-range links (source: 2025-09-24-Victoria Slocum-How does HNSW actually work.md).

How search works: like planning international travel — take a long-distance flight (top layer) to get near the destination, a train (middle layers) to the right town, then a bike (bottom layer) to the exact spot. Each layer produces a list of nearest neighbors that seeds the search one layer down. Because upper layers are sparse, HNSW jumps over huge amounts of irrelevant data *without ever scoring it*, which is why it stays fast even at billion scale (source: 2025-09-24-Victoria Slocum-How does HNSW actually work.md).

Key parameters to tune (source: 2025-09-24-Victoria Slocum-How does HNSW actually work.md):

- **maxConnections** — graph density (default 32). More connections → better accuracy, slower search.
- **ef / efConstruction** — the size of the dynamic candidate list during search / indexing. Higher → better accuracy, slower.
- **distance** — the metric used to compare vectors (e.g. cosine, dot product, L2).

HNSW and FAISS show up on standard "study this to understand scaling" lists alongside B+ Trees, LSM Trees, write-ahead logging, partitioning, and secondary indexes — i.e. vector indexes are now treated as first-class database infrastructure, not an exotic add-on (source: 2025-10-02-Ashutosh Maheshwari-Database stuff I’d study if I wanted to.md). For deeper systems context see [[distributed-training-and-systems]].

A recurring practitioner complaint: people badly underestimate how much work indexing is and how much it dominates performance. Nirant observes that the 70th-percentile engineer underestimates indexing by at least 5x, and that this misconception persists despite years of education on the topic (source: 2025-12-06-Nirant-I suspect the 70%ile often understimates.md).

## Tuning ANN at scale: quantization and graph connectivity

At 100M-vector scale the tuning problem gets subtle. The Hornet team's writeup (shared by Jo Kristian Bergum, the "BM25 guy") covers three axes specifically: **embedding bias**, **graph connectivity**, and a **quantization ceiling** for vector search (source: 2026-04-22-Jo Kristian Bergum-You know me as the BM25 guy, but embeddi.md). The "quantization ceiling" idea is that there's a limit to how aggressively you can compress vectors before recall degrades — a practical bound on the binary/quantized embedding types described above (sources: 2026-04-22-Jo Kristian Bergum-You know me as the BM25 guy, but embeddi.md; 2025-09-09-Victoria Slocum-Think all embeddings work the same way.md).

## Late interaction: PLAID, Product Quantization, and the semantic-code-search revival

Multi-vector / late-interaction retrieval (ColBERT family) was historically expensive because storing many vectors per document blows up the index. The systems that make it practical are **PLAID** (a late-interaction retrieval architecture) and **Product Quantization (PQ)**, which compresses the per-token vectors. Antoine Chaffin flags a blog post that explains PLAID and PQ more clearly than any prior resource (source: 2025-12-03-Antoine Chaffin-The thread is already very cool, but the.md).

As of late 2025, this is driving a comeback of **semantic search for code** in tools like Cursor and mgrep. Isaac Flath's explanation: the enabling trick is **token-level (not chunk-level) embeddings combined with extreme quantization**, which together yield much lower token usage and better responses than older chunk-embedding approaches (source: 2025-12-02-Isaac Flath-Q Why is semantic search for code comin.md). This is a notable shift — multi-vector retrieval moved from "too expensive" to "the reason a technique is resurging" within the archive's timeline (sources: 2025-09-09-Victoria Slocum-Think all embeddings work the same way.md; 2025-12-02-Isaac Flath-Q Why is semantic search for code comin.md; 2025-12-03-Antoine Chaffin-The thread is already very cool, but the.md). Relevant to [[ai-coding-tools]] and [[coding-agents]].

## Retrieval quality is not "buy a better embedding model"

A consistent theme across sources: swapping in a better embedding model is rarely the fix when retrieval feels broken.

Weaviate's list of techniques that "actually move the needle" beyond a better model (source: 2025-08-18-Weaviate AI Database-Still struggling with RAG retrieval qual.md):

- **Embedding model fine-tuning** (domain adaptation; see [[fine-tuning]])
- **Distance thresholding** — drop results past a similarity cutoff
- **Metadata filtering** — constrain by structured attributes
- **Query routing** — send different queries to different indexes/strategies
- **Query rewriting** and **query expansion** — reshape the user's query before search

Jason makes a sharper structural argument: most RAG systems "see the entire world as strings," which is why they feel broken (source: 2025-06-24-jason-why your rag system feels broken it's s.md). A real query like "popular family-friendly hotels with good wi-fi near Manhattan midtown under $400" mixes numerical bias (popularity), categorical bias (family-friendly), semantic bias (good wi-fi), location bias, and a hard filter (under $400) — but a pure text-embedding toolkit can only handle the semantic part. His critique of the usual patches (source: 2025-06-24-jason-why your rag system feels broken it's s.md):

- Filters are overused to *approximate* biases, applying crude step functions when real preferences are smooth sigmoid curves.
- Re-ranking is a hack that only matters for <1% of data; you wouldn't need it if base retrieval worked.
- Text embeddings don't understand non-text data — stringifying numbers and feeding them to a text model gives noisy, unpredictable results.

His proposed fix is a **mixture of specialized encoders** — native encoders for location, numbers, categories, and interaction graphs whose outputs are combined — which he claims yields ~50% engagement lifts, because the signal lives in behavioral data (often 100TB of clicks sitting unused) rather than the product catalog (source: 2025-06-24-jason-why your rag system feels broken it's s.md). Note this is one practitioner's claim with no benchmark cited; treat the 50% figure as anecdotal.

There's a partial tension here worth naming: Weaviate lists re-ranking-adjacent and filtering techniques as things that "move the needle" (source: 2025-08-18-Weaviate AI Database-Still struggling with RAG retrieval qual.md), while Jason argues re-ranking and filters are band-aids over a deeper representation problem (source: 2025-06-24-jason-why your rag system feels broken it's s.md). Both agree the embedding model itself is usually not the bottleneck.

## Reference architecture: 10M-doc, low-hallucination pipeline

A widely-shared system-design answer (framed as a Google L5 interview question) lays out a full retrieval stack for 10M documents (source: 2026-05-21-aditya-“design a RAG pipeline for 10M docs with.md):

1. **Ingest + normalize** — dedupe, standardize formats, extract metadata, keep version history.
2. **Hybrid retrieval (BM25 + embeddings)** — BM25 for exact keywords, embeddings for semantics; semantic search alone struggles with precision at scale.
3. **ANN retrieval + reranking** — ANN pulls top candidates from millions of chunks, then a reranker rescores query-vs-chunk.
4. **Source confidence scoring** — score each chunk by freshness, trust, overlap, retrieval consistency; low-confidence context shouldn't drive generation.
5. **Constrained generation** — model answers only from retrieved context.
6. **Citation-backed responses** — every claim links to exact chunks/docs/timestamps (see [[structured-outputs]]).
7. **Hallucination fallback** — below a confidence threshold, return "insufficient evidence found."
8. **Continuous evals** — adversarial queries, recall benchmarks, hallucination tests (see [[llm-evaluation]]).
9. **Caching + memory layer** — cache high-frequency queries and retrieval paths.
10. **Observability everywhere** — trace retrieval paths, chunk rankings, token attribution, failure points (see [[llm-observability]]).

The punchline echoes Nirant and Weaviate: at 10M docs, retrieval quality matters more than the frontier model itself (source: 2026-05-21-aditya-“design a RAG pipeline for 10M docs with.md). The hybrid BM25+embeddings recommendation here directly reinforces the "don't treat everything as one vector type" theme from the embeddings and mixture-of-encoders sources (sources: 2026-05-21-aditya-“design a RAG pipeline for 10M docs with.md; 2025-09-09-Victoria Slocum-Think all embeddings work the same way.md; 2025-06-24-jason-why your rag system feels broken it's s.md).

## Chunking still matters

What you embed is as important as how you index. Before vectors exist, source documents are split into chunks. ChromaDB's Anton has research on chunking strategy — recursive text splitters and, crucially, analyzing your own data to choose a chunking approach rather than defaulting (source: 2025-04-26-jason-15 minutes to everything you need to kno.md). Chunking choices feed directly into retrieval quality and overlap with [[context-engineering]] and [[building-llm-applications]].

## Tooling: inspecting and debugging your vector space

Beyond the databases themselves, **Apple's open-source Embedding Atlas** is a visualization tool for large text+metadata embedding datasets (source: 2025-08-09-Nirant-Apple just dropped a killer open-source.md). It provides real-time UMAP projections, multi-million-point rendering via WebGPU (WebGL fallback), automatic clustering with labels, faceted search across metadata, kernel-density contours for spotting clusters/outliers, and embedding-based similarity search — you upload a .jsonl or .csv with text + vector + metadata and it handles the rest (source: 2025-08-09-Nirant-Apple just dropped a killer open-source.md). Nirant compares it to Nomic's Atlas and calls it the "LLM-native Tableau," useful for RAG evals, search tuning, clustering explainability, and dataset audits (source: 2025-08-09-Nirant-Apple just dropped a killer open-source.md). See also [[datasets-and-data-quality]].

## What may be outdated as of 2026-06-06

- HNSW is described as the dominant index as of Sept 2025 (source: 2025-09-24-Victoria Slocum-How does HNSW actually work.md). It remains standard, but the 2026 ANN-tuning discussion (source: 2026-04-22-Jo Kristian Bergum-You know me as the BM25 guy, but embeddi.md) and the late-interaction revival (sources: 2025-12-02-Isaac Flath-Q Why is semantic search for code comin.md; 2025-12-03-Antoine Chaffin-The thread is already very cool, but the.md) suggest the frontier has moved toward quantization-aware and multi-vector indexing — watch for these eclipsing plain dense-HNSW in newer sources.
- Specific quantitative claims (50% engagement lift; 5x indexing underestimate) are practitioner assertions without published benchmarks and should be treated as directional, not measured (sources: 2025-06-24-jason-why your rag system feels broken it's s.md; 2025-12-06-Nirant-I suspect the 70%ile often understimates.md).

## Related pages

- [[retrieval-augmented-generation]]
- [[embeddings-and-representations]]
- [[quantization]]
- [[agent-memory-and-knowledge]]
- [[fine-tuning]]
- [[llm-evaluation]]
- [[llm-observability]]
- [[ai-coding-tools]]
- [[context-engineering]]
- [[building-llm-applications]]
---
