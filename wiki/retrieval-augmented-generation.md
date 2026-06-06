---
# Retrieval-Augmented Generation (RAG)

**Summary**: RAG supplies an LLM with relevant external documents at inference time so it can answer grounded in retrieved evidence rather than parametric memory alone. This page covers the evolution from "naive RAG" to production search systems — chunking, hybrid retrieval, reranking, graph and multimodal RAG — and the 2026 debate over whether agentic filesystem search makes RAG obsolete for some use cases.

**Sources**: 2024-04-25-Zain-Can we finetune our LLM and retriever to.md, 2024-04-26-Daniel San-If you're working with LLM, it's mandato.md, 2024-09-28-Adithya S K-Vision-based(Colapli) RAG is becoming po.md, 2024-12-17-Bo-My favourite 7 @JinaAI_ tech blogs of 20.md, 2025-04-14-Nirant-Naive RAG is Dead. Here's Why.md, 2025-06-24-jason-why your rag system feels broken it's s.md, 2025-07-11-pdawg-Some interesting blogs I read this week.md, 2025-07-29-jason-How do you approach chunking very long d.md, 2025-08-07-Hamel Husain-TOC for the open book Beyond Naive RAG.md, 2025-08-09-Nirant-Apple just dropped a killer open-source.md, 2025-08-16-LlamaIndex 🦙-Transform unstructured legal documents i.md, 2025-08-17-Jerry Liu-Build a knowledge graph over any legal d.md, 2025-08-18-Weaviate AI Database-Still struggling with RAG retrieval qual.md, 2025-08-19-Rohan Paul-👨‍🔧 Github The all-in-one 100% open-s.md, 2025-08-28-Andrej Karpathy-Transforming human knowledge, sensors an.md, 2025-09-30-anshuman-Techniques I'd master if building RAG sy.md, 2025-11-06-Tom Yeh-Here's my beginner's lecture series for.md, 2025-11-29-Aarno-Many people I've spoken to consider cach.md, 2025-12-03-Antoine Chaffin-The thread is already very cool, but the.md, 2025-12-30-Jerry Liu-Giving coding agents access to filesyste.md, 2026-01-23-Shivang Raina-Most AI chatbots break the moment you as.md, 2026-02-01-Boris Cherny-@EthanLipnik 👋 Early versions of Claude.md, 2026-02-04-Daniel San-We saw exactly this in my previous start.md, 2026-03-12-Siva Reddy-LLM2Vec-Gen represents a major paradigm.md, 2026-03-12-Vaibhav Adlakha-Your LLM already knows the answer. Why i.md, 2026-03-25-AK-HF Papers is the biggest infra for AI ag.md, 2026-05-21-aditya-"design a RAG pipeline for 10M docs with.md

**Last updated**: 2026-06-06

---

Retrieval-Augmented Generation (RAG) is the pattern of supplying an LLM with relevant external documents at prompt time. The canonical loop: a separate retrieval model computes the probability of each text chunk being relevant to the query, hands the top chunks to the LLM, and the LLM generates tokens conditioned on those chunks plus the prompt and prior tokens (source: 2024-04-25-Zain-Can we finetune our LLM and retriever to.md). RAG leans heavily on [[embeddings-and-representations]] and [[vector-search]], but the strong lesson of the 2024–2026 bookmarks is that good RAG is a *search engineering* problem, not a vector-database problem.

## Naive RAG is not enough

The most cited critique here is that "naive RAG" — dumping PDFs into a vector DB and doing top-k cosine similarity — works in a demo but breaks in production with irrelevant answers, hallucinations, and bad latency (source: 2025-04-14-Nirant-Naive RAG is Dead. Here's Why.md). The specific failure modes named:

- **Embeddings are not understanding.** In some models "Yes" and "No" have ~0.9 cosine similarity; you should not rely on dense embeddings alone, and should add BM25 plus a reranker at minimum (source: 2025-04-14-Nirant-Naive RAG is Dead. Here's Why.md).
- **Context overload.** LLMs treat unrelated chunks as distractions; longer context windows raise (not lower) the risk of derailment — a tie-in to the "lost in the middle" problem discussed under [[long-context-and-positional-encoding]] (source: 2025-04-14-Nirant-Naive RAG is Dead. Here's Why.md).
- **Order matters.** Like humans, LLMs weight the beginning and end of context more; bad chunk ordering produces bad answers (source: 2025-04-14-Nirant-Naive RAG is Dead. Here's Why.md).
- **No query routing.** A real example: an HR chatbot surfaced the sales team's leave policy because the word "leave" appeared more often there. The fix was role-based filtering, source validation, and query routing (source: 2025-04-14-Nirant-Naive RAG is Dead. Here's Why.md).

The recurring prescription across sources is to "stop thinking like a prompt engineer and start thinking like a search engineer" (source: 2025-04-14-Nirant-Naive RAG is Dead. Here's Why.md). Weaviate makes the same point more bluntly: throwing a better embedding model at the problem is rarely the answer (source: 2025-08-18-Weaviate AI Database-Still struggling with RAG retrieval qual.md). The community even has a canonical open book on this, "Beyond Naive RAG: Practical Advanced Methods," which condenses ~5 hours of instruction (from bclavie and collaborators) into a ~30-minute read (source: 2025-08-07-Hamel Husain-TOC for the open book Beyond Naive RAG.md).

## A reference production pipeline

A widely-shared system-design answer (framed as a Google L5 interview question — "design a RAG pipeline for 10M docs with zero hallucination") lays out a full production architecture (source: 2026-05-21-aditya-"design a RAG pipeline for 10M docs with.md):

1. **Ingest + normalize** — dedupe, standardize formats, extract metadata, keep version history.
2. **Hybrid retrieval (BM25 + embeddings)** — BM25 for exact keyword matching, embeddings for semantics; semantic search alone struggles with precision at scale.
3. **ANN + reranking** — approximate nearest neighbor pulls candidates from millions of chunks fast, then a reranker rescores query-vs-chunk for relevance.
4. **Source confidence scoring** — score each chunk on freshness, trust, overlap, retrieval consistency; low-confidence context must not dominate generation.
5. **Constrained generation** — the model may only answer from retrieved context, inventing nothing outside it.
6. **Citation-backed responses** — every claim links to exact chunks/documents/timestamps.
7. **Hallucination fallback** — below a confidence threshold, return "insufficient evidence found."
8. **Continuous evals** — adversarial queries, recall benchmarks, hallucination tests on an ongoing basis.
9. **Caching + memory layer** — cache high-frequency queries and retrieval paths.
10. **Observability everywhere** — trace retrieval paths, chunk rankings, token attribution, failure points (see [[llm-observability]]).

The punchline: at 10M docs, retrieval quality matters more than the frontier model itself (source: 2026-05-21-aditya-"design a RAG pipeline for 10M docs with.md). This pipeline overlaps heavily with [[building-llm-applications]] and [[llm-evaluation]].

## Chunking

Chunking — how source documents are split before embedding — is treated as a first-class problem. Strategies named across sources include sliding-window chunking, semantic chunking, document hierarchies, sentence-window retrieval, and auto-merging retrieval (source: 2025-09-30-anshuman-Techniques I'd master if building RAG sy.md). An early evaluation effort (CodeGPT's "Evaluating a RAG System") used the RAGAS framework to compare document-splitting approaches across LangChain, LlamaIndex, and James Briggs's semantic-router, with the explicit caveat that you should run your own evals per use case (source: 2024-04-26-Daniel San-If you're working with LLM, it's mandato.md). ChromaDB's Anton has published chunking research covering recursive text splitters and how to analyze your data before choosing a strategy (source: 2025-04-26-jason discussed in archive; see chunking talks). Chunking *very* long documents (1,500–2,000 pages) is still treated as an open question worth asking the community about (source: 2025-07-29-jason-How do you approach chunking very long d.md).

A notable advance from Jina AI is **late chunking** for long-context embedding models — embed the full document first, then chunk, so each chunk's vector carries surrounding context (source: 2024-12-17-Bo-My favourite 7 @JinaAI_ tech blogs of 20.md).

## Retrieval, reranking, and hybrid search

Beyond chunking, the production toolkit is large. A frequently-bookmarked list enumerates 23 techniques: metadata enrichment, query expansion, hybrid search, reranking models, context-window packing, handling the lost-in-the-middle problem, HyDE (Hypothetical Document Embeddings), multi-query retrieval, contextual compression, cross-encoder rescoring, temporal context decay, negative sampling, MMR (Maximal Marginal Relevance), graph-based retrieval, recursive retrieval, citation tracking, context-ablation testing, and adaptive retrieval (source: 2025-09-30-anshuman-Techniques I'd master if building RAG sy.md). Weaviate's own list of levers that "actually move the needle" overlaps and adds embedding-model fine-tuning, distance thresholding, metadata filtering, query routing, query rewriting, and query expansion (source: 2025-08-18-Weaviate AI Database-Still struggling with RAG retrieval qual.md).

**Late interaction / ColBERT** is a recurring theme for retrieval quality: instead of one vector per document, late-interaction models keep per-token vectors and compute fine-grained similarity at query time (source: 2024-12-17-Bo-My favourite 7 @JinaAI_ tech blogs of 20.md). The systems work behind making this fast at scale is **PLAID**, paired with **Product Quantization (PQ)** for compressing vectors — a blog explaining both is praised as the clearest treatment yet by Antoine Chaffin (a co-author of the "Beyond Naive RAG" book) (source: 2025-12-03-Antoine Chaffin-The thread is already very cool, but the.md).

## Encoders beyond text strings

A pointed critique from jason (jxnlco) is that most RAG systems are "recommendation systems in disguise" that see the entire world as strings. A query like "popular family-friendly hotels with good wi-fi near Manhattan midtown under $400" mixes numerical bias (popularity), categorical bias (family-friendly), semantic bias (good wi-fi), location bias, and a hard filter ($400) — but a toolkit of only text-embedding models cannot represent those signal types (source: 2025-06-24-jason-why your rag system feels broken it's s.md). His argument: filters are crude step functions approximating smooth preference curves; reranking is a hack that only matters because base retrieval is broken; and stringifying numbers for text models produces noisy results. The proposed fix is a **mixture of specialized encoders** that natively handle location, numerical, categorical, and interaction-graph data, claimed to yield ~50% engagement lifts (source: 2025-06-24-jason-why your rag system feels broken it's s.md). This connects to broader [[embeddings-and-representations]] and [[ai-product-design]] concerns.

A 2026 research direction pushes encoding even further. **LLM2Vec-Gen** (Vaibhav Adlakha, Siva Reddy et al.) has a frozen LLM produce the embedding of the *answer* in a single forward pass without generating any text — and the same frozen LLM can decode that embedding back to text (sources: 2026-03-12-Vaibhav Adlakha-Your LLM already knows the answer. Why i.md; 2026-03-12-Siva Reddy-LLM2Vec-Gen represents a major paradigm.md). The pitch is that the query "solve x² + 3x − 4 = 0" contains zero reasoning, but the model's response does; encoding the response captures that reasoning, so embeddings improve automatically as the underlying LLM gets smarter (source: 2026-03-12-Siva Reddy-LLM2Vec-Gen represents a major paradigm.md). It is self-supervised, framed as the first demonstration of LeCun's JEPA for text embeddings (alignment loss predicts in representation space, not token space), and inherits the LLM's instruction-following, safety, and reasoning for free (sources: 2026-03-12-Siva Reddy-LLM2Vec-Gen represents a major paradigm.md; 2026-03-12-Vaibhav Adlakha-Your LLM already knows the answer. Why i.md). As of 2026-03 this is new research, not standard practice.

## Jointly training the retriever and the LLM

LLMs are not exposed to retrieval-augmented inputs during [[pretraining]], which limits how well they use retrieved text (source: 2024-04-25-Zain-Can we finetune our LLM and retriever to.md). Meta's **RA-DIT** addresses this by jointly fine-tuning Llama 2 (65B) and the DRAGON+ retriever — the LLM learns to use retrieved knowledge, the retriever learns to fetch more relevant chunks. RA-DIT 65B hit 49.1% average accuracy across four QA datasets, beating Llama 2 65B + DRAGON+ (45.1%) and Llama 2 65B alone (32.9%), reaching 51.8% with five-shot prompting (source: 2024-04-25-Zain-Can we finetune our LLM and retriever to.md). This sits at the intersection of RAG and [[fine-tuning]]. Note this is a 2024 result on Llama 2; the absolute numbers are dated as of 2026, though the joint-training principle holds.

## Graph RAG and knowledge graphs

A major direction is moving from flat chunk lists to **graph-based retrieval**, capturing relationships between entities rather than isolated passages. Microsoft's "From Local to Global" GraphRAG has been implemented with Neo4j and LangChain (source: 2025-07-11-pdawg-Some interesting blogs I read this week.md). LlamaIndex/Jerry Liu's legal-document tutorials show a concrete ETL pipeline: parse PDFs into clean markdown with LlamaParse, classify contract types with an LLM, extract structured data with LlamaExtract (schema per category), and store entities/relationships in Neo4j as a knowledge graph — all orchestrated as an agentic LlamaCloud workflow (sources: 2025-08-16-LlamaIndex 🦙-Transform unstructured legal documents i.md; 2025-08-17-Jerry Liu-Build a knowledge graph over any legal d.md). The trick emphasized is converting documents into *structured data first* before graphing (source: 2025-08-17-Jerry Liu-Build a knowledge graph over any legal d.md). Graph RAG overlaps with [[agent-memory-and-knowledge]].

## Multimodal and vision RAG

For documents where layout and visuals carry meaning, **vision-based RAG** retrieves over rendered pages rather than extracted text. VARAG (Vision Augmented Retrieval and Generation) benchmarks Simple OCR RAG, VisionRAG, ColPali, and Hybrid ColPali (source: 2024-09-28-Adithya S K-Vision-based(Colapli) RAG is becoming po.md). ColPali itself is a late-interaction vision retriever (the ColBERT idea applied to page images). For broader coverage, **RAG-Anything** (HKUDS, ~3.6k stars, built on LightRAG) is an open-source graph-based multimodal RAG that handles text, images, tables, and math equations in one unified structure, with MinerU-based parsing and content-type routing (source: 2025-08-19-Rohan Paul-👨‍🔧 Github The all-in-one 100% open-s.md). See [[multimodal-and-vision]].

## Operational concerns: caching, query decomposition, evals

Caching looks easy but is hard to master in LLM/RAG production: cache invalidation, dynamic context, and LLM non-determinism all bite, which is why **semantic caching** (matching on meaning, not exact strings) exists (source: 2025-11-29-Aarno-Many people I've spoken to consider cach.md). Multi-part queries break naive chatbots; Weaviate's open-source **Elysia** is positioned to handle "ask more than one thing at once" by decomposing requests (source: 2026-01-23-Shivang Raina-Most AI chatbots break the moment you as.md). For evaluation and tuning, Apple's open-source **Embedding Atlas** visualizes large text+metadata embedding sets with real-time UMAP, multi-million-point WebGPU rendering, clustering, and semantic search — explicitly useful for RAG evals, search tuning, and dataset audits (source: 2025-08-09-Nirant-Apple just dropped a killer open-source.md). These tie into [[llm-evaluation]] and [[llm-observability]].

## The agentic-search challenge to RAG (2026)

The most important recent contradiction in this archive: by early 2026, practitioners building over code began arguing that RAG is the *wrong* tool for some workloads. Boris Cherny reports that early versions of [[claude-code]] used RAG with a local vector DB, but the team switched to **agentic search** (glob/grep/read) because it works better and avoids issues around security, privacy, staleness, and reliability (source: 2026-02-01-Boris Cherny-@EthanLipnik 👋 Early versions of Claude.md). Daniel San confirms the same from a previous startup: RAG + vector DB gives decent results, and they even pushed to RAG + embeddings + AST + tree-sitter with excellent quality — but staleness and privacy forced continuous re-indexing with all code and embeddings on their servers, and in practice fast models doing bash-style agentic search outperformed general RAG search, at the cost of more tool calls (source: 2026-02-04-Daniel San-We saw exactly this in my previous start.md). Jerry Liu (whose own company builds RAG tooling) agrees that giving [[coding-agents]] filesystem tools "kills the need for RAG for most small-to-medium sized doc collections," and shipped an OSS filesearch agent over Gemini Flash + LlamaParse to do exactly that (source: 2025-12-30-Jerry Liu-Giving coding agents access to filesyste.md).

How to reconcile this with the rest of the page: as of 2026-06-06, the consensus is *not* that RAG is dead, but that the right approach depends on collection size and freshness. For small-to-medium, frequently-changing collections (especially codebases), agentic filesystem/[[tool-use-and-function-calling]] search wins (sources: 2026-02-01-Boris Cherny-@EthanLipnik 👋 Early versions of Claude.md; 2026-02-04-Daniel San-We saw exactly this in my previous start.md; 2025-12-30-Jerry Liu-Giving coding agents access to filesyste.md). For large static corpora at the 10M-document scale, the hybrid-retrieval + rerank pipeline above is still the design of record (source: 2026-05-21-aditya-"design a RAG pipeline for 10M docs with.md). This is a live tension between RAG and [[agentic-workflows]] / [[context-engineering]]. A hybrid future is already visible: the `hf papers` CLI gives autoresearch [[llm-agents]] semantic search and markdown retrieval over arXiv via Hugging Face Papers — RAG-style retrieval exposed as an agent tool rather than a baked-in pipeline (source: 2026-03-25-AK-HF Papers is the biggest infra for AI ag.md).

## RAG as a data substrate

Karpathy frames RAG as part of a larger "LLMification" of human knowledge: for every textbook, extract exposition to markdown, worked problems to SFT examples (see [[fine-tuning]]), and practice problems to RL environments (see [[reinforcement-learning-for-llms]]), generate infinite synthetic variations (see [[synthetic-data]]), and index all of it into a RAG database or expose it via [[model-context-protocol]] servers (source: 2025-08-28-Andrej Karpathy-Transforming human knowledge, sensors an.md). Here RAG is not just a Q&A trick but the retrieval substrate over LLM-legible knowledge.

## Learning resources

For newcomers, Prof. Tom Yeh's "by hand" beginner lecture series covers RAG, vector databases, agents, and multi-agents with downloadable slides (source: 2025-11-06-Tom Yeh-Here's my beginner's lecture series for.md). The "Beyond Naive RAG" open book is the recommended next step for practitioners (source: 2025-08-07-Hamel Husain-TOC for the open book Beyond Naive RAG.md). More under [[learning-resources]].

## Related pages

- [[vector-search]]
- [[embeddings-and-representations]]
- [[context-engineering]]
- [[agentic-workflows]]
- [[coding-agents]]
- [[claude-code]]
- [[agent-memory-and-knowledge]]
- [[building-llm-applications]]
- [[llm-evaluation]]
- [[multimodal-and-vision]]
- [[long-context-and-positional-encoding]]
- [[fine-tuning]]
- [[tool-use-and-function-calling]]
- [[model-context-protocol]]
- [[llm-observability]]
