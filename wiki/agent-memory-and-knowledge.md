---
# Agent Memory & Knowledge

**Summary**: How long-running AI agents store, retrieve, and learn from experience — covering the taxonomy of memory types, two-tier and hierarchical architectures, knowledge graphs, self-improving "dreaming" systems, and the open debate over whether text-based memory is enough versus weight-based continual learning.

**Sources**: 2025-08-16-LlamaIndex 🦙-Transform unstructured legal documents i.md, 2025-08-17-Jerry Liu-Build a knowledge graph over any legal d.md, 2025-10-10-Leonie-If you're late to the whole memory in A.md, 2026-01-04-Chao Huang-Released just five days ago, DeepTutor h.md, 2026-02-12-Aarno-Here's a few ideas + concepts to explore.md, 2026-02-16-@levelsio-How did you guys fix persistent memory w.md, 2026-02-16-Michael Aubry-Fixed it. Two-tier memory.md, 2026-02-18-Matthew Berman-I've spent 2.54 BILLION tokens perfectin.md, 2026-03-06-Awni Hannun-I've been thinking a bit about continual.md, 2026-03-15-slash1s-While the world doomscrolls 15-second Ti.md, 2026-04-07-hoeem-when you become a millionaire in 1-3 yea.md, 2026-04-11-Bober_smart-httpst.coQeY8qtjiR7 Obsidian → creat.md, 2026-04-12-𝗿𝗮𝗺𝗮𝗸𝗿𝘂𝘀𝗵𝗻𝗮— 𝗲𝗮𝗰𝗰-Just finished reading this blog on agent.md, 2026-04-23-davinci-this article provides a very intuitive a.md, 2026-05-03-arnav sonavane-aiming for 5 research topics for the upc.md, 2026-05-16-𝗿𝗮𝗺𝗮𝗸𝗿𝘂𝘀𝗵𝗻𝗮— 𝗲𝗮𝗰𝗰-A really nice talk about how memory and.md, 2026-05-18-Yi Lu-Claude Code can now self-improve with th.md, 2026-06-02-beamnxw .-THIS 19-YEAR-OLD BUILT A RESEARCH SYSTEM.md, 2026-06-12-Himanshu-If you are exploring Agent Harness and M.md

**Last updated**: 2026-06-08

---

Memory is what separates a chatbot from an agent. A model with only its context window forgets everything between sessions; an agent with memory accumulates knowledge about a user, a codebase, or a task and gets better over time. One frequently-cited blog argues that for [[llm-agents]] memory "isn't some optional plugin" but a core component of any agent harness (source: 2026-04-12-𝗿𝗮𝗺𝗮𝗸𝗿𝘂𝘀𝗵𝗻𝗮— 𝗲𝗮𝗰𝗰-Just finished reading this blog on agent.md). This page collects the practical architectures, the academic taxonomy, and the live debate over how agents should remember.

## The CoALA memory taxonomy

The most-referenced framework is the four memory types from the CoALA (Cognitive Architectures for Language Agents) paper (source: 2025-10-10-Leonie-If you're late to the whole memory in A.md):

- **Working memory** — short-term state held in the active context window.
- **Episodic memory** — records of specific past events/sessions, typically stored and retrieved via a vector database.
- **Semantic memory** — durable facts and knowledge about the world or the user, also commonly vector-stored.
- **Procedural memory** — learned skills, rules, and how-to knowledge that shape future behavior.

A 43-minute walkthrough by Adam Łucek implements all four using [[vector-search]] (Weaviate) for the episodic and semantic layers (source: 2025-10-10-Leonie-If you're late to the whole memory in A.md). This taxonomy recurs throughout 2026 work: arnav sonavane's proposed "TypedAgentMemory" substrate explicitly distinguishes episodic, semantic (dense vector summaries with SAE-derived concept tags), procedural, and working (short-term KV-cache compression) memory, treating the type distinction as load-bearing rather than cosmetic (source: 2026-05-03-arnav sonavane-aiming for 5 research topics for the upc.md).

## Two-tier and hierarchical memory architectures

The dominant practical pattern, as of early-to-mid 2026, is a **tiered** design: a small always-loaded layer plus a large retrieve-on-demand layer.

A worked example for the OpenClaw coding agent uses **two-tier memory** (source: 2026-02-16-Michael Aubry-Fixed it. Two-tier memory.md):
1. Always-on working memory — specific markdown files loaded into context on every message.
2. Everything else goes into [[vector-search]] — memory files are chunked, embedded, and pulled on demand via a `memory_search` tool.

The detail "most people miss," per this account, is enabling compaction/`memoryFlush` so conversations auto-persist to daily logs, which the vector index then covers — so the agent recalls "last Tuesday's conversation" with no manual effort. Persistence across reboots is handled by syncing `memory/` to S3 every 5 minutes; on restart files restore and the vector index rebuilds (source: 2026-02-16-Michael Aubry-Fixed it. Two-tier memory.md). This directly answers a question levelsio posed to the community — their OpenClaw bot kept forgetting context across sessions even with `qmd` installed (source: 2026-02-16-@levelsio-How did you guys fix persistent memory w.md). Note a tooling tradeoff: `qmd` is described as solid for self-hosting on beefy hardware (adds reranking, runs fully local), but for serverless (Fargate) deployments the built-in SQLite plus remote embeddings is preferred for lower overhead (source: 2026-02-16-Michael Aubry-Fixed it. Two-tier memory.md).

ByteDance's open-source **OpenViking** (via VolcEngine) generalizes this into a **3-layer hierarchy** over a structured filesystem, designed to stop long-running agents from getting "amnesia, hallucinations, and context overload" that the source frames as the failure mode of naive RAG (source: 2026-03-15-slash1s-While the world doomscrolls 15-second Ti.md):
- **L0** — a ~100-token ultra-summary
- **L1** — a quick overview
- **L2** — full details, opened only when needed

Memory is namespaced into paths like `viking://user/memories/` (habits and past outcomes) and `viking://agent/skills/` (the procedural layer). Agents "browse folders intelligently instead of dumping everything," yielding fewer hallucinations, large token savings, and self-updating memory that improves after each run; reported at 11.6k+ GitHub stars (source: 2026-03-15-slash1s-While the world doomscrolls 15-second Ti.md). It was paired with MiroFish, a multi-agent society simulator, to keep [[multi-agent-systems]] coherent over 100+ steps (source: 2026-03-15-slash1s-While the world doomscrolls 15-second Ti.md). Caveat: this source is a hype-laden promotional thread (Polymarket trading "alpha," "$4M funding"); treat the trading-profit and funding claims as unverified marketing, while the L0/L1/L2 hierarchy and folder-namespacing are the substantive engineering ideas.

The recurring shape across these — small hot layer + tiered cold store, with summaries gating access to detail — echoes the broader concerns of [[context-engineering]] and [[long-context-and-positional-encoding]]: the bottleneck is finite context, and good memory is mostly a discipline of what to load when. Aarno frames the open hard problems precisely here: a "hybrid level memory system" must learn global rules and minute details about a user/org, but the real challenge is *how the agent uses that information at runtime* and *how cold starts are handled* (source: 2026-02-12-Aarno-Here's a few ideas + concepts to explore.md).

## Knowledge graphs as agent memory

A distinct strand uses **knowledge graphs** rather than (or alongside) flat vector stores, so that memory captures *relationships between entities*, not just chunk similarity.

LlamaIndex/Jerry Liu published an end-to-end pipeline (Aug 2025) that ETLs legal contracts into a Neo4j entity graph (sources: 2025-08-16-LlamaIndex 🦙-Transform unstructured legal documents i.md; 2025-08-17-Jerry Liu-Build a knowledge graph over any legal d.md). The "trick" is to convert documents into structured data first via a document workflow:
1. **LlamaParse** extracts clean markdown from complex PDFs.
2. An LLM **classifies** each contract by type to enable context-aware processing.
3. **LlamaExtract** pulls structured data with a schema chosen per contract category.
4. Everything is stored in **Neo4j** as a graph capturing relationships between parties, locations, and contract terms.

The whole thing runs as a single agentic LlamaCloud pipeline (sources: 2025-08-16-LlamaIndex 🦙-Transform unstructured legal documents i.md; 2025-08-17-Jerry Liu-Build a knowledge graph over any legal d.md). This is closely related to [[retrieval-augmented-generation]] and [[structured-outputs]] — graph-RAG over extracted entities rather than raw text chunks.

The graph pattern also shows up in consumer/learning products. **DeepTutor** (open-source, 1.4K GitHub stars in 5 days as of Jan 2026) builds a "Personalized Knowledge & Memory Foundation" on knowledge graphs with contextual session tracking, combined with specialized [[multi-agent-systems]] modules (problem solving, deep research, guided learning, idea generation) and a tool layer spanning RAG, web search, academic databases, and code execution (source: 2026-01-04-Chao Huang-Released just five days ago, DeepTutor h.md).

## Self-improving agents: from remembering to learning

A 2026 shift is the move from passive recall to agents that *distill experience into reusable behavior change* — closer to procedural memory and overlapping with [[coding-agents]] and [[claude-code]].

Yi Lu's open-source **claude-smart** plugin draws an explicit line between the two: "Memory helps Claude Code remember what happened; claude-smart helps Claude Code improve what it does next" (source: 2026-05-18-Yi Lu-Claude Code can now self-improve with th.md). Its example: plain memory stores "npm test kept hanging," while claude-smart converts that into an actionable learning — "When running tests in this repo, use `npm test -- --run` because default watch mode hangs" — that transfers across projects. It claims 70%+ reduction in token use on similar future tasks by cutting redundant planning, runs locally, and installs via `npx claude-smart install` (source: 2026-05-18-Yi Lu-Claude Code can now self-improve with th.md).

Anthropic's **Memory + Dreaming** system for Claude Managed Agents (May 2026) is the most ambitious version of this idea: a background "dreaming" process analyzes past agent sessions, finds patterns, and automatically updates long-term memory. Agents can store long-term knowledge, **share learnings with other agents**, detect repeated mistakes, and continuously improve over time (source: 2026-05-16-𝗿𝗮𝗺𝗮𝗸𝗿𝘂𝘀𝗵𝗻𝗮— 𝗲𝗮𝗰𝗰-A really nice talk about how memory and.md). The cross-agent learning sharing is notable — it pushes memory from a per-session, per-agent store toward a shared institutional knowledge base across a [[multi-agent-systems]] fleet.

## The continual-learning debate: is text memory enough?

A live disagreement runs through the 2026 sources about whether retrieval over text/vector memory is the right long-term answer, or merely an effective stopgap until models can update their *weights*.

Awni Hannun (Mar 2026) surveys the options for long-running agents (source: 2026-03-06-Awni Hannun-I've been thinking a bit about continual.md):
- **Prompt compaction + recursive sub-agents** is the status quo and "remarkably effective" — you can go far with it. But he calls compaction (summarize-and-restart when context fills) "an inefficient though highly effective hack," while recursive sub-agents (task decomposition to fit finite context) "will probably always be useful." This is the same compaction lever exploited in the two-tier OpenClaw setup above.
- **Online fine-tuning** (training LoRA adapters on deployment-time data) — he is "less bullish": it is inherently unstable (risks catastrophic forgetting of untargeted capabilities), the mixed old+new dataset fix gets complicated fast, and it is unclear what the training data should even look like or how to prioritize within finite adapter capacity. (See [[parameter-efficient-tuning]], [[fine-tuning]].)
- **Memory-based techniques** — he finds these most promising and most human-like ("use it or lose it"). Minimal ingredients: an eviction/retention policy (e.g. "keep a memory if accessed at least once in the last 10k tokens"), efficient computability, and a store for long-term memory — possibly a sparsely-accessed KV cache, though a hierarchical data structure may be better for large memories (source: 2026-03-06-Awni Hannun-I've been thinking a bit about continual.md). His "hierarchical structure" intuition aligns with OpenViking's L0/L1/L2 design.

The counterpoint: davinci shares an article arguing the continual-learning problem is subtler than it looks and explaining "why we don't just go for text-based memory and call it a day" — i.e., text/vector memory alone is insufficient (source: 2026-04-23-davinci-this article provides a very intuitive a.md). So there is a genuine open contradiction in the archive: Hannun (Mar 2026) leans toward memory-based techniques as most promising over weight updates, while the article davinci endorses (Apr 2026) argues text-based memory is fundamentally not enough. Neither is settled as of 2026-06-06; treat "memory vs. weight-based continual learning" as an unresolved research frontier, not a solved choice. See also [[reasoning-models]] for the related test-time-compute angle on doing more with a fixed model.

arnav sonavane's "Agent Memory Architectures Beyond RAG" research proposal sits at this frontier: **TypedAgentMemory**, a differentiable memory controller trained end-to-end with the agent policy, with typed memories (episodic/semantic/procedural/working) and four learned operations — write, consolidate (graph merging via GNN message passing), forget (learned eviction via eligibility traces and recency+relevance scores), and retrieve (hybrid dense + symbolic routing) (source: 2026-05-03-arnav sonavane-aiming for 5 research topics for the upc.md). It claims (as a proposal, not validated results) a 2.3× context-length reduction and +31% success rate over flat vector-store RAG on τ-bench, WebArena, and GAIA, plus per-type differential privacy (homomorphic encryption for procedural skill graphs, k-anonymity on semantic features, ε=0.5 noise on episodic writes), built on LangGraph + FAISS + Neo4j (source: 2026-05-03-arnav sonavane-aiming for 5 research topics for the upc.md). The learned forget/consolidate operations are a concrete instantiation of Hannun's eviction-policy idea.

## Personal knowledge bases: memory for humans

The same machinery also powers human-facing knowledge bases — searchable, interlinked wikis (this very wiki is one). The common stack pairs **Obsidian** (a markdown vault) with [[claude-code]] / Claude Desktop:

- A minimal setup: create an Obsidian vault, install Claude Desktop, point Claude at the vault path, and paste a starter prompt — "4 steps and 10 minutes" to let Claude manage your notes (source: 2026-04-11-Bober_smart-httpst.coQeY8qtjiR7 Obsidian → creat.md).
- A more elaborate "research system that gets smarter every session": one command in Claude Code triggers NotebookLM deep analysis on Google Compute, with results auto-saved as structured, linked notes in Obsidian — producing a growing knowledge graph ("a universe of connected ideas") (source: 2026-06-02-beamnxw .-THIS 19-YEAR-OLD BUILT A RESEARCH SYSTEM.md).
- hoeem pitches this as a productized service: build personalized Obsidian knowledge bases for "cash-rich, time-poor" professionals (lawyers, doctors, consultants, founders) — set up the vault, folder structure, and schema, clip 20–30 sources, run compilation — for a $1.5K one-time build plus $500/year maintenance, scaling to large revenue across many clients (source: 2026-04-07-hoeem-when you become a millionaire in 1-3 yea.md). (Business-model angle; see [[indie-hacking-and-saas]] and [[productivity-and-workflow]].)

Matthew Berman's "21 daily use cases for OpenClaw" frames memory as the foundation of a personal-agent operating system — among "MD Files," a "Memory System," a "Knowledge Base System," CRM, databases/backups, and "Self Updates," built from 2.54 billion tokens of usage (source: 2026-02-18-Matthew Berman-I've spent 2.54 BILLION tokens perfectin.md). The throughline: whether the consumer is a human or an agent, durable memory is increasingly the substrate for [[building-llm-applications]].

## Practical takeaways

- Default to a **tiered design**: small always-loaded working memory + large retrieve-on-demand store (vector and/or graph), with summaries (L0/L1/L2) gating access to detail (sources: 2026-02-16-Michael Aubry-Fixed it. Two-tier memory.md; 2026-03-15-slash1s-While the world doomscrolls 15-second Ti.md).
- **Auto-persist conversations** (compaction → daily logs → vector index) and sync the store off-box for survival across restarts (source: 2026-02-16-Michael Aubry-Fixed it. Two-tier memory.md).
- Use **knowledge graphs** when relationships between entities matter, not just chunk similarity — and extract structured data *before* graphing (sources: 2025-08-17-Jerry Liu-Build a knowledge graph over any legal d.md; 2026-01-04-Chao Huang-Released just five days ago, DeepTutor h.md).
- Move beyond storing facts toward **distilling reusable, actionable learnings** and (where infrastructure allows) sharing them across agents (sources: 2026-05-18-Yi Lu-Claude Code can now self-improve with th.md; 2026-05-16-𝗿𝗮𝗺𝗮𝗸𝗿𝘂𝘀𝗵𝗻𝗮— 𝗲𝗮𝗰𝗰-A really nice talk about how memory and.md).
- Treat **memory vs. weight-based continual learning** as unsettled; memory-based methods are currently favored for practicality but may not be sufficient long-term (sources: 2026-03-06-Awni Hannun-I've been thinking a bit about continual.md; 2026-04-23-davinci-this article provides a very intuitive a.md).
- For a starting reading list, Himanshu (@himanshutwtxs) has consolidated a set of getting-started resources covering **agent harness and memory concepts** together — a reminder that the two are usually learned as one stack (source: 2026-06-12-Himanshu-If you are exploring Agent Harness and M.md). See [[agentic-workflows]] for the harness side and [[learning-resources]] for the broader curriculum.

## Related pages

- [[llm-agents]]
- [[retrieval-augmented-generation]]
- [[vector-search]]
- [[context-engineering]]
- [[coding-agents]]
- [[claude-code]]
- [[multi-agent-systems]]
- [[parameter-efficient-tuning]]
- [[fine-tuning]]
- [[structured-outputs]]
- [[building-llm-applications]]
- [[long-context-and-positional-encoding]]
