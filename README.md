# Aniruddha's X Bookmarks — an LLM Knowledge Wiki

A personal, interlinked knowledge base distilled from **1,316 X (Twitter) bookmarks** I saved between **31 July 2023 and 6 June 2026** — nearly three years of reading about AI/ML, LLMs, agents, systems, and building software.

Instead of leaving the bookmarks as a flat, unsearchable pile, every one has been read and **synthesized into 62 interlinked concept pages** (a [[wiki-link]] graph, the way [Andrej Karpathy described his own LLM wiki](https://x.com/karpathy)). Open it as an [Obsidian](https://obsidian.md) vault to explore the graph interactively.

![Knowledge graph of the wiki](assets/wiki-graph.png)

> The graph above is generated from the same `[[wiki-links]]` Obsidian uses — 62 concept pages, 770 cross-links between them, colored by category. ([vector version](assets/wiki-graph.svg))

## By the numbers

| | |
|---|---|
| **Bookmarks ingested** | 1,316 (100% — see `wiki/ingest-manifest.tsv`) |
| **Date range** | 31 Jul 2023 → 6 Jun 2026 |
| **By year** | 2023: 2 · 2024: 79 · 2025: 746 · 2026: 489 |
| **Concept pages** | 62, across 12 categories |
| **Internal links** | ~2,090 `[[wiki-links]]` (770 between concept pages) |
| **Cross-source notes** | 202 contradictions / outdated-claim flags |

Every factual claim on a page cites the bookmark it came from `(source: <filename>)`. Because the bookmarks span three fast-moving years, pages explicitly flag where newer sources **supersede or contradict** older ones.

## Topics covered

**LLM Foundations & Architecture** — Transformer Architecture · Attention Mechanisms · Alternative Model Architectures · Tokenization · Embeddings & Representations · Long Context & Positional Encoding · Scaling Laws

**Training & Post-Training** — Pretraining · Fine-Tuning · Parameter-Efficient Tuning · RLHF & Alignment · Reinforcement Learning for LLMs · Reasoning Models & Test-Time Compute · Model Distillation · Synthetic Data · Datasets & Data Quality

**Inference & Systems** — Quantization · Inference Optimization & Serving · GPUs, CUDA & Kernels · Distributed Training & ML Systems

**Prompting & Context** — Prompting Techniques · Chain-of-Thought & Reasoning Prompts · Prompt Patterns & System Prompts · Structured Outputs · Context Engineering

**Agents & Tools** — LLM Agents · Agentic Workflows & Patterns · Tool Use & Function Calling · Model Context Protocol (MCP) · Multi-Agent Systems · Coding Agents · Claude Code · AI Coding Tools

**Retrieval & Memory** — Retrieval-Augmented Generation (RAG) · Vector Databases & Search · Agent Memory & Knowledge

**Building & Evaluating LLM Apps** — Building LLM Applications · LLM Evaluation & Benchmarks · LLM Observability & Monitoring · AI Product Design · AI Engineering Best Practices

**Modalities** — Multimodal & Vision Models · Speech & Audio · Image Generation & Diffusion

**Models, Labs & Ecosystem** — Frontier Model Releases · Open Models & Weights · AI Labs & Industry News

**Learning & Career** — Learning Resources · Mathematical Foundations · Deep Learning Fundamentals · Research Papers & Reading · Career & Interview Prep · Productivity & Workflow

**Business & Startups** — AI Startups & Fundraising · Founder & Product Strategy · Marketing, Growth & Distribution · Indie Hacking & SaaS

**Tools, Industry & Misc** — Developer Tools & Languages · Notable Open-Source Projects · AI Safety, Ethics & Policy · Industry Commentary & Trends · Miscellaneous

See [`wiki/index.md`](wiki/index.md) for the full table of contents with one-line descriptions and source counts.

## Repository structure

```
.
├── README.md
├── assets/
│   ├── wiki-graph.png        # the graph snapshot above
│   └── wiki-graph.svg        # scalable vector version
├── wiki/                     # the knowledge base (62 concept pages)
│   ├── index.md              # table of contents, grouped by category
│   ├── log.md                # append-only change history
│   ├── ingest-manifest.tsv   # ledger of every ingested bookmark (keyed by tweet id)
│   └── *.md                  # one page per concept, fully interlinked
├── x-bookmarks/              # the 1,316 raw bookmarks (one .md per tweet) — immutable sources
└── CLAUDE.md                 # instructions for how the wiki is maintained
```

## Open it in Obsidian (to explore the graph)

1. Install [Obsidian](https://obsidian.md) (free).
2. Clone this repo:
   ```bash
   git clone https://github.com/AniruddhaChattopadhyay/llm-wiki.git
   ```
3. In Obsidian: **Open** → **Open folder as vault** → select the cloned folder.
4. Open **Graph View** (the graph icon in the left ribbon, or `Cmd/Ctrl + G`).
5. **Tip for the clean concept graph shown above:** in the Graph View *Filters* box, enter:
   ```
   path:wiki -file:index -file:log
   ```
   This hides the 1,316 raw bookmark notes (which have no wiki-links and would otherwise float as satellites) and shows just the interlinked concept pages. Drag the **Forces** sliders to spread the clusters.
6. Start reading from `wiki/index.md`, and follow the `[[links]]` — or use Obsidian search.

## How it was built

The bookmarks in `x-bookmarks/` are the immutable source of truth. They were read and synthesized into the `wiki/` pages by [Claude Code](https://claude.com/claude-code) in a multi-agent pass (tag every bookmark against the concept taxonomy → one synthesis agent per page). New bookmarks can be added incrementally: the tweet `id:` in each file is diffed against `wiki/ingest-manifest.tsv` to find what's new. See `CLAUDE.md` for the full maintenance workflow.

To pull new bookmarks from X, use `scripts/fetch_x_bookmarks.py` (login once, then `fetch` whenever you want a top-up). See `scripts/README.md`. Then ask Claude to ingest.

## A note on sources

These are personal bookmarks — pointers to other people's tweets, blog posts, papers, and tools. Each `x-bookmarks/*.md` file links back to the original X post. All credit for the underlying ideas belongs to the original authors; the wiki pages are summaries and synthesis for personal reference.
