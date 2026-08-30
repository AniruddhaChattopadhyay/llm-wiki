---
# AI Engineering Best Practices

**Summary**: A practitioner's view of the engineering discipline behind production AI systems — reliability, cost optimization (especially prompt caching), the under-appreciated gotchas of RAG and caching, the backend/infra skills that actually matter, and the limits of "vibe coding."

**Sources**: 2024-06-01-Chris Lovejoy, MD-What We've Learned From A Year of Build.md, 2025-04-14-Nirant-Naive RAG is Dead. Here's Why.md, 2025-06-05-Abhinav Upadhyay-A few months back I wrote this article t.md, 2025-06-10-ℏεsam-If you know MLOps you are already ahead.md, 2025-06-12-Ashutosh Maheshwari-I love discussing caching strategy in sy.md, 2025-06-14-ℏεsam-i loved this collection of ai engineerin.md, 2025-08-15-Sumanth-7 GitHub repositories that will help you.md, 2025-08-26-KinhQuoc-I need AI Engineering blogs or playbooks.md, 2025-08-31-Paul Solt-Amazing AI dev workflow insights from @s.md, 2025-09-03-Dan Kornas-Machine Learning System Design.md, 2025-09-19-ℏεsam-We need more blog posts like this. We ne.md, 2025-09-30-swyx-most underrated talk of the AIE Online t.md, 2025-10-15-Pau Labarta Bajo-Advice for AI engineers.md, 2025-11-29-Aarno-Many people I've spoken to consider cach.md, 2025-11-29-sankalp-i have completed writing the post. getti.md, 2025-12-01-sankalp-[ml grind].md, 2025-12-01-sankalp-prompt caching is the most bang for buck.md, 2025-12-05-Branko-Our database won't scale..md, 2025-12-20-Dipankar Kumar Singh-Stop everything and read it !.md, 2025-12-20-Jeff Dean-Performance Hints.md, 2026-02-17-Ashot Gabrelyanov-I've been struggling with the OpenClaw s.md, 2026-03-04-Atharva-Bro just reverse engineered how Codex ac.md, 2026-03-05-Aarno-Backend engineering that is essential fo.md, 2026-03-19-Alexey Grigorev-I collected 100+ GitHub repos with real.md, 2026-03-29-Arnav Gupta-I'm not 100% happy with the quality of c.md, 2026-04-07-Rohit-Anthropic's agent harness has a 823-line.md, 2026-04-15-Nikunj Kothari-Every time I see a tweet saying "I can v.md, 2026-04-27-Jahir Sheikh-As an AI Infrastructure Engineer..md, 2026-04-30-Stéphane - smo-I recommend you devour Matt Pocock morni.md, 2026-05-02-Mrinal-A great read on ML model infrastructure.md, 2026-05-21-self.dll-karpathy's CLAUDE.md hit #1 on github tr.md, 2026-06-29-Sam Hogan-Want to try GLM 5.2 in production but wo.md

**Last updated**: 2026-06-15

---

This page collects engineering discipline for building AI systems that survive contact with production: reliability, cost control, the gotchas that demos hide, and the skills that separate "works in demo land" from "works in prod."

## The core thesis: AI engineering is still engineering

A recurring theme across these sources is that the hard parts of AI products are old-fashioned software/systems problems wearing new clothes. The most-endorsed foundational reference is Eugene Yan, Bryan Bischof, Charles Frye, Shreya Shankar, Jason Liu, and Hamel Husain's "What We've Learned From A Year of Building with LLMs," called the best article on building LLM-powered products and one that resonates with real production experience (source: 2024-06-01-Chris Lovejoy, MD-What We've Learned From A Year of Build.md). As of late 2025, that same Eugene Yan / Hugging Face "nano" / Lilian Weng tier is still the bar practitioners measure other AI-engineering blogs against (source: 2025-08-26-KinhQuoc-I need AI Engineering blogs or playbooks.md). See [[building-llm-applications]] for the product-build counterpart to this page.

The discipline framing extends to systems knowledge as a hiring signal: a widely-shared AI Engineer Online track talk highlights the kind of systems knowledge OpenAI's Greg Brockman screens for when hiring (source: 2025-09-30-swyx-most underrated talk of the AIE Online t.md). For interview-grounded practice, Alexey Grigorev assembled 100+ GitHub repos of real AI-engineering take-home assignments, hiring challenges, and candidate submissions from Q4 2025 and Q1 2026 into one searchable repo, useful for studying what companies actually asked for in that window (source: 2026-03-19-Alexey Grigorev-I collected 100+ GitHub repos with real.md). See [[career-and-interviews]].

## Backend and infrastructure skills that actually matter

Two skill checklists converge on a clear message: AI engineers need plain backend engineering, not just AI-specific tricks. The "pure backend" list is API and service design (REST, gRPC), message queues and event systems (Kafka, Redis), databases and caching (Postgres, Qdrant, Memgraph, Redis), async programming, and observability — explicitly framed as non-AI concepts that AI engineers still need (source: 2026-03-05-Aarno-Backend engineering that is essential fo.md).

For those who lean toward the infra/serving side, the AI-infrastructure checklist adds GPU/VRAM fundamentals, quantization and batching, vLLM / TensorRT-LLM inference optimization, KV caching, speculative decoding, token throughput, distributed-training basics (DDP/FSDP/DeepSpeed), model serving and autoscaling, vector-DB retrieval pipelines, prompt caching, and LLM observability — described as what production AI teams actually care about (source: 2026-04-27-Jahir Sheikh-As an AI Infrastructure Engineer..md). Many of these are covered in depth elsewhere: [[inference-optimization]], [[quantization]], [[gpu-cuda-and-kernels]], [[distributed-training-and-systems]], [[llm-observability]], and [[vector-search]].

The broader MLOps foundation — ML basics, software engineering (FastAPI/Flask, Git, unit and integration testing, Docker, one CI/CD tool, load testing with Locust, A/B testing), one cloud provider (e.g. AWS SageMaker), experiment tracking and monitoring (MLflow, Grafana + Prometheus, DataDog), and pipeline orchestration (Airflow, Kubeflow, MetaFlow) — is positioned as a way to get ahead of most of the market, with the caveat to skip Kubernetes early if possible (source: 2025-06-10-ℏεsam-If you know MLOps you are already ahead.md). Note the Designing Machine Learning Systems book (Chip Huyen) is recommended as the foundational text here. End-to-end ML system design with worked examples is a complementary study path (source: 2025-09-03-Dan Kornas-Machine Learning System Design.md). See [[learning-resources]].

## Prompt caching: the highest-ROI optimization

As of late 2025/early 2026, the strongest cost-optimization claim in these sources is that prompt caching is the single highest-bang-for-buck optimization for LLM-based workflows and agents (source: 2025-12-01-sankalp-prompt caching is the most bang for buck.md). sankalp's deep dive — built from reading 20+ articles and part of the vLLM codebase, and co-written with Claude Opus 4.5 — covers tips to hit the prompt cache more consistently and how it works under the hood, billed as roughly the first such resource and pitched at the level needed to answer "how does prompt caching really work" in an Anthropic Member of Technical Staff interview (sources: 2025-12-01-sankalp-prompt caching is the most bang for buck.md; 2025-12-01-sankalp-[ml grind].md; 2025-11-29-sankalp-i have completed writing the post. getti.md). The practical takeaway: structure prompts so the stable prefix (system prompt, tools, long context) stays constant and only the tail varies, maximizing cache hits. See [[context-engineering]] and [[inference-optimization]].

Important distinction worth flagging: prompt/KV caching (reusing the model's computed prefix) is a different beast from response/semantic caching (reusing prior answers), and the latter is treated as deceptively hard below.

## Caching is easy to implement, hard to master

There is a consistent, multi-source warning against treating caching as a free win. A cache's primary job is "to lie to you by serving old data," so adding a cache in system design can create more problems than it solves (source: 2025-06-12-Ashutosh Maheshwari-I love discussing caching strategy in sy.md). This is amplified specifically for AI apps: caching in LLM-based apps, and even more in production RAG, runs into cache invalidation, dynamic context, and LLM non-determinism — easy to implement, difficult to master, with semantic caching (e.g. via Redis) offered as one approach (source: 2025-11-29-Aarno-Many people I've spoken to consider cach.md). The two views are consistent and reinforce each other; together they argue that semantic/response caching for LLMs deserves the same skepticism as caching in classic system design. Contrast this caution against the unqualified enthusiasm for prompt caching above — the difference is that prefix caching is largely deterministic and safe, while semantic response caching introduces correctness risk.

## RAG gotchas: think like a search engineer

"Naive RAG is dead" — dumping PDFs into a vector DB is not building a search system (source: 2025-04-14-Nirant-Naive RAG is Dead. Here's Why.md). The concrete failure modes named: embeddings are not understanding (e.g. "Yes" and "No" can have ~0.9 cosine similarity in some models, so use BM25 + a re-ranker at minimum); context overload causes derailment, and risk rises with longer context windows; chunk order matters because LLMs weight the beginning and end of context more; and semantic-only retrieval leaks across domains — an HR chatbot surfaced the sales team's leave policy because the word "leave" appeared more there, fixed with role-based filtering, source validation, and query routing (source: 2025-04-14-Nirant-Naive RAG is Dead. Here's Why.md). The framing: stop thinking like a prompt engineer, start thinking like a search engineer. Full treatment lives in [[retrieval-augmented-generation]]; related primitives in [[embeddings-and-representations]], [[vector-search]], and [[long-context-and-positional-encoding]].

## Performance tuning and hardware-aware coding

Classic performance discipline is treated as directly relevant. Jeff Dean and Sanjay Ghemawat publicly released their internal "Performance Hints" document covering general principles for performance tuning code (source: 2025-12-20-Jeff Dean-Performance Hints.md), enthusiastically recommended as read-now, not bookmark-for-later (source: 2025-12-20-Dipankar Kumar Singh-Stop everything and read it !.md). On the lower level, hardware-aware coding — optimizations that exploit how the CPU executes code, and the trade-offs those optimizations introduce (and why they don't always work) — is presented as the kind of "once you see it, you can't unsee it" knowledge worth internalizing (source: 2025-06-05-Abhinav Upadhyay-A few months back I wrote this article t.md). For ML-serving-specific infrastructure, Netflix's tech-blog post on the state of routing in model-serving infrastructure is recommended (source: 2026-05-02-Mrinal-A great read on ML model infrastructure.md). See [[gpu-cuda-and-kernels]] and [[developer-tools-and-languages]].

## Over-engineering and the competence trap

A satirical-but-pointed example: a database with 40GB of data, 12 queries/second, zero indexes on query columns, N+1 queries everywhere, and 200ms average query time gets the "web-scale" treatment (shard across 12 databases, read replicas, caching layer, NoSQL) when the actual fix is 3 indexes plus fixing the N+1 queries — yielding 5ms queries on a $40/month Postgres. Conclusion: "you don't have a scaling problem, you have a competence problem" (source: 2025-12-05-Branko-Our database won't scale..md). This pairs naturally with the caching skepticism: reach for the simplest mechanism that profiling justifies before reaching for distributed complexity.

## Coding with agents: discipline, not abdication

By 2026, agentic coding is a first-class engineering practice with its own discipline. The cautionary stance: an experienced practitioner reports being not 100% happy with code Claude or Codex generate — discarding a lot, going back to finesse low-level architecture, and seeing problems at work from people abdicating critical taste and judgment to LLMs — while still accumulating real learnings on how to write code effectively via agents (source: 2026-03-29-Arnav Gupta-I'm not 100% happy with the quality of c.md). The complementary pushback on hype: simple workflows will get "vibe coded" away, but quality, depth, and great systems still take time and persistence — "you can't vibe code lessons," with Slack's notification system cited as engineering that resists one-shot generation (source: 2026-04-15-Nikunj Kothari-Every time I see a tweet saying "I can v.md).

The most concrete discipline artifact is Karpathy's CLAUDE.md, which trended #1 on GitHub (reported at 220,000 stars). Its four rules: think before coding (state assumptions, ask when unsure, never guess); simplicity first (minimum code, no unrequested abstractions); surgical changes (don't touch unrelated code, every changed line traces to the request); and goal-driven execution (turn vague instructions into verifiable success criteria first). The post claims it lifted AI coding accuracy from 65% to 94% (source: 2026-05-21-self.dll-karpathy's CLAUDE.md hit #1 on github tr.md). Treat the specific 65%→94% figure as an unverified marketing claim rather than a measured benchmark. These rules underpin [[coding-agents]], [[claude-code]], [[ai-coding-tools]], and [[agentic-workflows]].

A recurring cost gotcha: poor agent setup burns real money. One testimonial reports burning over $1,000 of tokens in 3 days on a misconfigured OpenClaw (coding agent) setup before finding a good configuration guide (source: 2026-02-17-Ashot Gabrelyanov-I've been struggling with the OpenClaw s.md). Practical AI-dev-workflow write-ups (e.g. Peter Steinberger / @steipete) are recommended for anyone exploring ideas with AI tools (source: 2025-08-31-Paul Solt-Amazing AI dev workflow insights from @s.md).

Studying the internals of production agents is itself recommended practice. Anthropic's Claude Code harness reportedly contains an 823-line retry system across 331 modules, contrasted with typical agents that only have try/catch — the argument being that most agent teams will spend months rediscovering reliability machinery already visible in that source (source: 2026-04-07-Rohit-Anthropic's agent harness has a 823-line.md). Similarly, reverse-engineering of how OpenAI Codex works internally is circulated as worthwhile reading (source: 2026-03-04-Atharva-Bro just reverse engineered how Codex ac.md). The reliability lesson generalizes: real agents need extensive retry, error-handling, and recovery logic, not naive try/catch.

## Code quality and craft

Two quality-focused signals: "Attractive Code for AI Research" (by @akshitwt) is recommended for its hyper-niche perspective on writing clean, readable AI research code (source: 2025-09-19-ℏεsam-We need more blog posts like this. We ne.md), and Matt Pocock is endorsed as a top AI architect whose guidance produces clean, "zero-slop" codebases (source: 2026-04-30-Stéphane - smo-I recommend you devour Matt Pocock morni.md). The throughline with the agentic-coding section: readability and architectural taste remain human responsibilities even as generation is automated.

## Improving an existing AI application

Three practical levers for making an AI app better: expand the eval dataset to cover more cases; auto-prompt the model with DSPy; and fine-tune with Hugging Face's TRL library (source: 2025-10-15-Pau Labarta Bajo-Advice for AI engineers.md). The eval-first ordering matters — you cannot tell whether prompting or fine-tuning helped without a growing eval set. See [[llm-evaluation]], [[prompting-techniques]], and [[fine-tuning]].

## De-risking model migration

Swapping in a new model (a fresh [[frontier-models|frontier]] or [[open-models|open]] release like GLM 5.2) is risky to do live. A concrete pattern: put an **inference gateway** (e.g. inference.net) in front of your traffic, keep serving from your current provider, and let the gateway evaluate the candidate model against real production data via shadow/mirror traffic before you cut over (source: 2026-06-29-Sam Hogan-Want to try GLM 5.2 in production but wo.md). This is the production-migration counterpart to the eval-first discipline on [[llm-evaluation]] — you measure the new model on your own live distribution rather than on generic benchmarks before trusting it.

## Curated learning paths

For building the skill base: a four-category AI-engineering book collection (fundamentals, hands-on learning, data engineering, AI/ML engineering) is recommended for beginners (source: 2025-06-14-ℏεsam-i loved this collection of ai engineerin.md), alongside a list of 7 free GitHub repos for an AI-engineering career (source: 2025-08-15-Sumanth-7 GitHub repositories that will help you.md). These overlap heavily with [[learning-resources]] and [[career-and-interviews]].

## What may be outdated as of 2026-06-06

- The MLOps roadmap (source: 2025-06-10-ℏεsam-If you know MLOps you are already ahead.md) is solid for classic ML but predates the LLM-serving-heavy infra checklist (source: 2026-04-27-Jahir Sheikh-As an AI Infrastructure Engineer..md); the latter better reflects what AI-infra teams emphasize now (vLLM, KV/prompt caching, speculative decoding).
- The Eugene Yan et al. "Year of Building with LLMs" article (source: 2024-06-01-Chris Lovejoy, MD-What We've Learned From A Year of Build.md) dates to mid-2024; its principles hold, but specific tooling/model assumptions from that era should be cross-checked against newer practice.
- Tool/cost specifics in the agentic-coding sources (OpenClaw token burn, Codex/Claude Code internals) are tied to fast-moving 2026 tooling and will drift quickly.

## Related pages

- [[building-llm-applications]]
- [[retrieval-augmented-generation]]
- [[inference-optimization]]
- [[coding-agents]]
- [[claude-code]]
- [[ai-coding-tools]]
- [[agentic-workflows]]
- [[llm-observability]]
- [[llm-evaluation]]
- [[vector-search]]
- [[distributed-training-and-systems]]
- [[gpu-cuda-and-kernels]]
- [[quantization]]
- [[context-engineering]]
- [[career-and-interviews]]
- [[learning-resources]]
- [[ai-product-design]]
