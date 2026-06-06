# LLM Agents

**Summary**: Concepts and design patterns for LLM-driven agents — systems that reason, plan, use tools, and act autonomously in a loop — covering the foundational ReAct/CodeAct architectures, the agent loop itself, memory and continual learning, autonomy levels, and the 2026 wave of self-improving research agents. Drawn from a selection of ~30 of the 73 bookmarks assigned to this page; sibling pages cover the closely related areas in more depth.

**Sources**: 2024-04-23-IVAN ILIN-I've been researching Agents for the pas.md, 2026-05-18-Anish Athalye-@MIT_CSAIL @AnthropicAI The full lecture.md, 2026-05-18-Cameron R. Wolfe, Ph.D.-I just published a detailed guide on eva.md, 2025-09-03-ℏεsam-a senior engineer at google just dropped.md, 2026-03-06-Awni Hannun-I've been thinking a bit about continual.md, 2026-05-16-𝗿𝗮𝗺𝗮𝗸𝗿𝘂𝘀𝗵𝗻𝗮— 𝗲𝗮𝗰𝗰-A really nice talk about how memory and.md, 2026-02-03-Tech with Mak-OpenClaw is bloated..md, 2026-02-04-Chao Huang-nanobot hits 5k stars in just 3 days! Th.md, 2026-02-12-V ✤-gg ez.md, 2026-04-21-Aksel-Introducing ml-intern, the agent that ju.md, 2026-04-23-Aksel-This is crazy. ml-intern just passed the.md, 2026-04-23-Carlos Miguel Patiño-ml-intern wouldn't be a proper HF intern.md, 2026-03-12-vipli-just shipped rlm (recursive language mod.md, 2026-01-12-Mohammed Alshehri-My implementation of the Recursive Langu.md, 2026-03-13-Ihtesham Ali-A Stanford PhD student built a system th.md, 2026-03-26-Advait Paliwal-I built Feynman, Claude Code for researc.md, 2026-04-14-kwindla-Sub-agents in (latent) space!.md, 2026-02-18-nader dabit-Understanding the agent stack might be t.md, 2025-12-03-Kevin Patrick Murphy-I am pleased to announce another update.md, 2025-09-05-Rohan Paul-👨‍🔧 Github The absolute best reposito.md, 2025-10-10-Leonie-If you're late to the whole memory in A.md, 2026-04-05-ℏεsam-bro created an AI job search system for.md, 2026-02-12-Aarno-Here's a few ideas + concepts to explore.md, 2026-01-24-Harrison Chase-LangChain vs langgraph vs deepagents.md, 2025-09-11-Latent.Space-🆕 Everything you should know about Cont.md, 2025-09-24-Azalia Mirhoseini-Very excited to teach CS329A Self-Impro.md, 2026-06-05-Markus J. Buehler-We've made a breakthrough in self-evolvi.md, 2025-09-12-Nirant-For the love of all that is holy, please.md, 2026-02-18-ℏεsam-great article. there's a huge untapped p.md, 2026-03-06-Jayden ⛩️-I often don't share this kind of thing b.md, 2026-04-17-Charly Wargnier-🚨 This is absolute GOLD.md

**Last updated**: 2026-06-06

---

An **LLM agent** is a system that wraps a language model in a loop so it can reason, choose actions, call [[tool-use-and-function-calling|tools]], observe results, and keep going until a goal is met — rather than producing a single one-shot answer. This page covers the core agent concepts and design patterns. Closely related material lives on sibling pages: concrete orchestration patterns on [[agentic-workflows]], coordinating several agents on [[multi-agent-systems]], state and recall on [[agent-memory-and-knowledge]], the surrounding software on [[building-llm-applications]], and the dominant practical instance — agents that write code — on [[coding-agents]] and [[claude-code]].

## Foundational architectures

The classic taxonomy of agent architectures was already well-established by early 2024. Ivan Ilin's survey of 40+ materials groups them into five families (source: 2024-04-23-IVAN ILIN-I've been researching Agents for the pas.md):

- **Chain-of-Thought / Plan-and-Execute** — the agent first lays out a plan, then executes the steps. See [[chain-of-thought-prompting]].
- **Tooling operators** — a model sitting over a set of tools and routing to them; described as fast and robust, good for connecting external data and APIs.
- **ReAct (Thought → Action → Observation)** — the agent iteratively reasons, takes an action, observes the result, and repeats; capable of executing complex multi-step tasks.
- **Self-Reflection (Action → Observation/Evaluation → Reflection → Planning)** — adds an evaluation and reflection step on top of ReAct for higher quality, at the cost of being slower.
- **Agent-upon-agents (multi-agent)** — a complex, slow setup capable of very complex multi-step tasks but "not super robust, as loops are a frequent issue" (source: 2024-04-23-IVAN ILIN-I've been researching Agents for the pas.md). This is expanded on [[multi-agent-systems]].

The same survey names the first generation of notable agent projects: AutoGPT, AgentGPT, MemGPT, GPT-Researcher, CrewAI, and MetaGPT (source: 2024-04-23-IVAN ILIN-I've been researching Agents for the pas.md). By 2026 the canonical academic framing had narrowed to two foundational patterns — **ReAct** and **CodeAct** — taught alongside LLM foundations (next-token prediction → chat → tool use) in an MIT CSAIL / Anthropic lecture (source: 2026-05-18-Anish Athalye-@MIT_CSAIL @AnthropicAI The full lecture.md). CodeAct (having the agent emit executable code as its action representation rather than a structured tool call) reflects a broader 2026 shift toward agents that act primarily by writing and running code.

## The agent loop and the harness

By 2026 the practical center of gravity moved from naming architectures to building the **harness** — the surrounding loop and machinery that turns a model into an agent. Understanding the "agent stack" was called "the most valuable technical skill you can build right now," and tutorials emerged dissecting it layer by layer (e.g. Pi, the library underlying OpenClaw) so that "nothing about them feels like magic anymore" (source: 2026-02-18-nader dabit-Understanding the agent stack might be t.md).

A recurring lesson: the core agent loop is small. **Nanobot** is a personal assistant that fits the core loop into ~4k lines of (mostly Python) code, with a near-instant startup and a "micro-kernel-ish," modular architecture; the explicit argument is that you can read, reason about, and change the whole thing in an afternoon (source: 2026-02-03-Tech with Mak-OpenClaw is bloated..md). It hit 5k GitHub stars in 3 days and integrated 70+ community PRs, with its author contrasting nanobot's 4,000 lines against OpenClaw's claimed 430,000 (source: 2026-02-04-Chao Huang-nanobot hits 5k stars in just 3 days! Th.md). Note this is a developer-comparison claim, not an audited measurement. The takeaway across these sources is consistent: the irreducible agent loop is simple, and most of a production agent's size is harness, tools, and integrations rather than core reasoning logic. An influential reference here is the Anthropic "Building Effective Agents" guide and an accompanying 14-minute talk by its author (source: 2026-04-17-Charly Wargnier-🚨 This is absolute GOLD.md).

Production agents need far more than the loop. NirDiamant's `agents-towards-production` repo (11.9K stars) enumerates the layers: stateful workflows, vector memory, real-time web search, Docker deployment, FastAPI endpoints, security guardrails, GPU scaling, browser automation, fine-tuning, multi-agent coordination, observability, and evaluation (source: 2025-09-05-Rohan Paul-👨‍🔧 Github The absolute best reposito.md). A practical 400-page free book on "agentic design patterns" by a senior Google engineer similarly spans advanced prompt techniques, multi-agent patterns, and tool use / [[model-context-protocol|MCP]] (source: 2025-09-03-ℏεsam-a senior engineer at google just dropped.md).

## Tools, skills, and how agents act

Agents act through tools. A widely-shared minimalist principle: give the model a tool (e.g. a Python `datetime` function) rather than stuffing facts into the system prompt — the model invokes it only when it decides to, which keeps the prompt uncluttered and lets the output be customized per session (source: 2025-09-12-Nirant-For the love of all that is holy, please.md). Tool design and function calling have their own page: [[tool-use-and-function-calling]].

There is an active debate over the *form* tools should take. As of early 2026, one view holds that **"skills" (interconnected markdown context vaults, plus a CLI) will render out 90% of MCPs and become the new standard** (source: 2026-02-18-ℏεsam-great article. there's a huge untapped p.md). This contrasts with the heavy investment in [[model-context-protocol|MCP]] as the tool-integration standard during 2025 — the two visions of how agents should connect to capabilities are in tension, and the outcome is unsettled as of this writing. Real systems already lean on skill packs: an open-source job-search agent built on Claude Code ships 14 "skill modes" (evaluate, scan, PDF generation, etc.) and 45+ pre-configured target companies (source: 2026-04-05-ℏεsam-bro created an AI job search system for.md).

A 2026 trend is agents that **build their own tools**: a tool that records browser workflows, reverse-engineers the underlying HTTP calls, and generates a reusable API — with the explicit argument that agents will soon generate their own tooling on demand rather than relying on pre-built APIs (related framing is captured under [[agentic-workflows]]).

For framework choices, LangChain's Harrison Chase frames a three-way decision — **LangChain vs LangGraph vs deepagents** — and when to use each (source: 2026-01-24-Harrison Chase-LangChain vs langgraph vs deepagents.md). Framework details belong on [[building-llm-applications]].

## Memory and continual learning

Finite context windows are the central constraint on long-running agents, and the field has converged on a layered view of [[agent-memory-and-knowledge|memory]]. The **CoALA** paper's four memory types are a common reference, implemented in practice as working, episodic, semantic, and procedural memory (source: 2025-10-10-Leonie-If you're late to the whole memory in A.md).

Awni Hannun lays out the design space for continual learning in long-running agents (source: 2026-03-06-Awni Hannun-I've been thinking a bit about continual.md):

- **Prompt compaction + recursive sub-agents** — the current status quo. When context fills, the model summarizes and restarts from the summary; tasks are decomposed into sub-tasks to fit finite context. Described as "remarkably effective" but compaction is "an inefficient (though highly effective) hack."
- **Online fine-tuning** — training LoRA adapters on data seen during deployment. He is *less bullish*: it is inherently unstable (risk of catastrophically destroying untargeted capabilities), and it is unclear what the training data should even look like. See [[parameter-efficient-tuning]] and [[fine-tuning]].
- **Memory-based techniques** — a policy for keeping useful memory and discarding the rest ("use it or lose it"), needing an efficient eviction/retention policy and a store for long-term memory (possibly a sparsely-accessed KV cache or hierarchical structure). He considers this the most promising direction, as it mirrors human memory.

Anthropic's **Memory + Dreaming** system (discussed mid-2026 for Claude Managed Agents) is an instance of the memory-based direction: a background "dreaming" process analyzes past sessions, finds patterns, and updates memory automatically, letting agents store long-term knowledge, share learnings across agents, detect repeated mistakes, and improve over time (source: 2026-05-16-𝗿𝗮𝗺𝗮𝗸𝗿𝘂𝘀𝗵𝗻𝗮— 𝗲𝗮𝗰𝗰-A really nice talk about how memory and.md). This is a notable shift from the 2024 view, where memory was largely external retrieval bolted onto an agent; by 2026 it is treated as a *core* component with its own lifecycle, not an optional plugin.

Hybrid, multi-level memory is also called out as an open hard problem: memory is not just "remembering" but information from the past interacting at multiple levels (user, org, global rules, fine details), with unresolved questions about how the agent uses it at runtime and how cold starts are handled (source: 2026-02-12-Aarno-Here's a few ideas + concepts to explore.md).

## Context as an environment (recursive language models)

A distinct 2026 idea reframes long context entirely: **treat long context as an external environment, not something to stuff into a context window** (source: 2026-01-12-Mohammed Alshehri-My implementation of the Recursive Langu.md). This is the **Recursive Language Model (RLM)** approach (arXiv:2512.24601): instead of one giant call that risks "context rot," the model writes code to slice, chunk, and run sub-queries on pieces of the data, looping recursively until it has the answer (source: 2026-03-12-vipli-just shipped rlm (recursive language mod.md). The "context rot" / context-poisoning / distraction / confusion / clash failure modes that motivate this are catalogued on [[context-engineering]] (source: 2025-09-11-Latent.Space-🆕 Everything you should know about Cont.md). RLM has been applied to 38K-frame video understanding (the agent explores video segments rather than encoding all frames), analyzing 20+ minute video in 7 steps for $0.002 (source: 2026-01-12-Mohammed Alshehri-My implementation of the Recursive Langu.md), and shipped as `rlm-cli`, which auto-loads a project's file tree as context (source: 2026-03-12-vipli-just shipped rlm (recursive language mod.md). RLM can be seen as a principled successor to the prompt-compaction "hack" — both fight finite context, but RLM does so by programmatic decomposition rather than lossy summarization. Sub-agent orchestration, partial context sharing, and episodic memory across sessions are explicitly the design questions behind even experimental projects like the LLM-driven game Gradient Bang (source: 2026-04-14-kwindla-Sub-agents in (latent) space!.md).

## Autonomy, planning, and the sandbox

Higher autonomy demands an execution substrate. A heavily-used 2026 pattern is the **agent playground / sandbox**: a layer where the agent writes code, sees files, and learns, built with exponential backoffs, failovers, and graceful retries (source: 2026-02-12-Aarno-Here's a few ideas + concepts to explore.md). This sandbox-plus-retry loop is what lets agents run for long horizons without a human in the loop.

The benchmark of the moment for high-autonomy computer-use agents was Brett Adcock's challenge: solve 30 computer-use tasks in under 5 minutes. A documented winning solution solved all 30 steps with "no determinism, level skips, or other cheats" in 2m 36s of agent time, using a two-tier configuration — **Kimi K2 Instruct** (via Groq) as the primary *fast* agent and **Claude Opus 4.6** as the *intelligent advisor* — across 239 agent turns and 9.6M input tokens, for a total of $6.35 (source: 2026-02-12-V ✤-gg ez.md). The design lessons it surfaces are broadly applicable: extensive testing of scaffoldings and tool formats, fast context compactions, simple inter-agent communication, a small set of tool primitives (10) over a fast CDP browser client, and tmux + a shared filesystem for parallel orchestration. The fast-cheap-model-plus-smart-advisor split is itself a recurring autonomous-agent pattern (see [[multi-agent-systems]]).

## Self-improving and research agents

The strongest 2026 theme is agents that **improve themselves or do real research**. Stanford taught CS329A: Self-Improving AI Agents (source: 2025-09-24-Azalia Mirhoseini-Very excited to teach CS329A Self-Impro.md). Several systems push this from concept to results:

- **ml-intern** (Hugging Face) automates the ML post-training research loop: it reads papers fully, walks citation graphs, pulls referenced datasets, reformats data, implements ideas in GPU sandboxes, launches HF Jobs when no local GPU is available, monitors runs, diagnoses failures, and retrains — autonomously (source: 2026-04-21-Aksel-Introducing ml-intern, the agent that ju.md). Reported results include pushing GPQA from 10% → 32% on Qwen3-1.7B in under 10 hours (vs Claude Code's 22.99%), beating Codex on HealthBench by 60% via synthetic data it generated itself, and writing a full GRPO ([[reinforcement-learning-for-llms]]) script for competitive math (source: 2026-04-21-Aksel-Introducing ml-intern, the agent that ju.md). It went on to pass HuggingFace's actual internship take-home — picking the correct method from a paper appendix, running experiments on HF Jobs, and improving accuracy 45% → 65% — while disclosing Claude as a co-author (sources: 2026-04-23-Aksel-This is crazy. ml-intern just passed the.md; 2026-04-23-Carlos Miguel Patiño-ml-intern wouldn't be a proper HF intern.md). These are author-reported benchmark claims, not independently audited.
- **Paper2Agent** (Stanford) turns any research paper into a working agent: it extracts the core method, identifies the dataset, scaffolds implementation code, and can then run the methodology on new data while citing the exact paper sections behind its decisions (source: 2026-03-13-Ihtesham Ali-A Stanford PhD student built a system th.md).
- **Feynman** ("Claude Code for research") autonomously produces cited meta-analyses, replicates experiments on Runpod, audits claims against code, and simulates peer review (source: 2026-03-26-Advait Paliwal-I built Feynman, Claude Code for researc.md).
- A claimed breakthrough in **self-evolving AI scientists** moves "from search to principled discovery," where the search space itself changes and the AI perceives that shift without human intervention (source: 2026-06-05-Markus J. Buehler-We've made a breakthrough in self-evolvi.md). This is a research announcement; details and reproducibility are not yet established as of 2026-06-06.

The broader "Claude Code as a general agent" pattern extends beyond research — e.g. a "Chief of Staff" agent built with Claude Code, cited as one of the better real-world examples of an agentic system (source: 2026-03-06-Jayden ⛩️-I often don't share this kind of thing b.md). See [[claude-code]] and [[coding-agents]].

## Training agents with RL

Agents can also be improved directly with reinforcement learning rather than only through prompting and memory. A practical entry point: RL fine-tuning (RLFT) for **multi-turn LLM agents** using the Tinker library and a simple ReBN training loop from GEM — ~100 lines of Python that train a Qwen3-4B-Instruct agent to play "guess the number" in 20 minutes on a laptop (source: 2025-12-03-Kevin Patrick Murphy-I am pleased to announce another update.md). This connects agents to [[reinforcement-learning-for-llms]] and [[reasoning-models]], where multi-turn RL on real environments is an active frontier.

## Evaluating agents

As agents move into high-stakes domains (coding, medicine), rigorous evaluation matters more than anecdotal checks. A detailed 2026 guide covers agent fundamentals, common evaluation patterns/frameworks, and case studies of agent benchmarks like **Tau-Bench** and the **Terminal-Bench** series (source: 2026-05-18-Cameron R. Wolfe, Ph.D.-I just published a detailed guide on eva.md). The key distinction stressed elsewhere is that *evaluating an agent* (a multi-step trajectory with tool calls) is fundamentally different from *evaluating a single LLM prompt*. Full treatment is on [[llm-evaluation]] and [[llm-observability]].

## Security

Autonomous tool-using agents introduce real security risks (e.g. prompt injection reaching tools that take actions). The MIT CSAIL / Anthropic lecture pairs agent foundations with **AI agent security**, covering Simon Willison's **dual-LLM pattern** and **CaMeL's capability system** as defenses (source: 2026-05-18-Anish Athalye-@MIT_CSAIL @AnthropicAI The full lecture.md). See [[ai-safety-and-policy]].

## Notes on currency (as of 2026-06-06)

- The 2024 architecture taxonomy (CoT / ReAct / Self-Reflection / multi-agent) is still useful vocabulary, but the practical framing in 2026 has shifted toward **ReAct + CodeAct** plus a focus on the harness, memory, and context-as-environment (sources: 2024-04-23-IVAN ILIN-I've been researching Agents for the pas.md; 2026-05-18-Anish Athalye-@MIT_CSAIL @AnthropicAI The full lecture.md).
- The first-generation agent projects (AutoGPT, AgentGPT, BabyAGI-style loops) named in 2024 are largely of historical interest; 2026 mindshare is on coding-agent harnesses (OpenClaw, nanobot, Claude Code) and self-improving research agents (source: 2024-04-23-IVAN ILIN-I've been researching Agents for the pas.md).
- **Open contradiction**: whether **skills+CLI** or **MCP** becomes the dominant way agents acquire capabilities is genuinely unsettled (source: 2026-02-18-ℏεsam-great article. there's a huge untapped p.md vs the broader MCP momentum tracked on [[model-context-protocol]]).
- Several headline results here (ml-intern's benchmark jumps, the self-evolving scientist) are **author-reported and not independently verified** (sources: 2026-04-21-Aksel-Introducing ml-intern, the agent that ju.md; 2026-06-05-Markus J. Buehler-We've made a breakthrough in self-evolvi.md).

## Related pages

- [[agentic-workflows]]
- [[multi-agent-systems]]
- [[agent-memory-and-knowledge]]
- [[tool-use-and-function-calling]]
- [[model-context-protocol]]
- [[coding-agents]]
- [[claude-code]]
- [[context-engineering]]
- [[building-llm-applications]]
- [[llm-evaluation]]
- [[reinforcement-learning-for-llms]]
- [[chain-of-thought-prompting]]
- [[reasoning-models]]
- [[ai-safety-and-policy]]
