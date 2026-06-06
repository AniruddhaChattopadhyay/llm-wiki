---
# Multi-Agent Systems

**Summary**: How multiple cooperating LLM agents are organized — orchestrator-worker hierarchies, sub-agent delegation, debate, and parallel "agency" simulations — plus the open question of when multi-agent setups beat a single deep agent, and the practical plumbing (shared filesystems, git worktrees, terminals) that makes them work.

**Sources**: 2024-04-23-IVAN ILIN-I've been researching Agents for the pas.md, 2025-06-14-Niels Rogge-Cognition, the company behind Devin, ear.md, 2025-10-12-Nathan Wilbanks-This is literally the most in depth reso.md, 2025-10-12-Philipp Schmid-Most agents today are shallow while lo.md, 2026-02-06-Anthropic-New Engineering blog We tasked Opus 4.6.md, 2026-02-12-V ✤-gg ez.md, 2026-03-04-dotta 📎-We just open-sourced Paperclip the orch.md, 2026-03-08-GREG ISENBERG-i found a github repo that lets you spin.md, 2026-03-13-Christine Yip-If you're still doing autoresearch alone.md, 2026-03-14-slash1s-Mind blown A Chinese quant college stud.md, 2026-03-15-Huaxiu Yao-Everyone's excited about Karpathy's auto.md, 2026-03-15-slash1s-While the world doomscrolls 15-second Ti.md, 2026-03-26-Ara-Calling it now, This form factor of mult.md, 2026-03-26-Cline-Introducing Cline Kanban A standalone a.md, 2026-03-28-shawn-I made Claude Code and Codex talk to eac.md, 2026-04-01-Arnav Gupta-Once you install these extensions from @.md, 2026-04-14-kwindla-Sub-agents in (latent) space!.md, 2026-04-15-Shaw (spiritacc)-The quality of your vibecoded slop is ho.md, 2026-05-06-Blaze-This Chinese guy created agents in Claud.md, 2026-06-06-How To AI-Claude Code can now run an entire PhD-le.md

**Last updated**: 2026-06-06

---

A **multi-agent system** runs more than one LLM-driven [[llm-agents]] in coordination, rather than relying on a single agent loop. The most common pattern is **orchestrator-worker** (also called manager-and-sub-agents): one lead agent owns the plan and delegates narrow, often read-only, tasks to specialized sub-agents. Debate and adversarial setups, where several agents argue toward a better answer, are a second recurring shape. This page covers the architectural patterns, the running debate over whether multi-agent is worth the complexity, and the concrete tooling that has emerged for orchestration.

## Architectural patterns

An early (2024) survey of agentic architectures placed multi-agent at the top of a complexity ladder: chain-of-thought / plan-and-execute, tooling operators (routing over a tool set), ReAct (Thought-Action-Observation), Self-Reflection (adding Evaluation-Reflection-Planning), and finally "agent upon agents" — described as "a quite complex setting, slow, but capable of executing very complex multistep tasks, not super robust as loops are a frequent issue" (source: 2024-04-23-IVAN ILIN-I've been researching Agents for the pas.md). That early framing — powerful but fragile, prone to infinite loops — is worth keeping in mind; much of the 2025-2026 tooling below exists specifically to tame that fragility. See [[agentic-workflows]] and [[chain-of-thought-prompting]] for the single-agent building blocks.

A more recent (2025) catalog of agentic design patterns — a 424-page document attributed to a senior Google engineer — treats **multi-agent coordination** as one pattern among many, alongside routing, memory, [[model-context-protocol]] (MCP), guardrails, reasoning, and planning (source: 2025-10-12-Nathan Wilbanks-This is literally the most in depth reso.md). The throughline across both resources is that multi-agent is not a default — it is one tool you reach for when single-agent loops break down.

### Deep Agents vs. shallow while-loops

By late 2025, the critique of naive multi-agent (and naive single-agent) crystallized into a named position. Philipp Schmid argued that "most agents today are shallow while loops around an LLM and tools," which work for simple tasks but "fail when a task requires 50+ steps over several days" (source: 2025-10-12-Philipp Schmid-Most agents today are shallow while lo.md). His proposed fix — "Deep Agents (Agents 2.0)" — is to **decouple planning from execution** and to add three things: explicit state, sub-agents, and persistent memory (source: 2025-10-12-Philipp Schmid-Most agents today are shallow while lo.md). Note that this frames sub-agents not as a separate paradigm but as one ingredient of a robust agent; the boundary between "one deep agent with sub-agents" and "a multi-agent system" is blurry. See [[context-engineering]] and [[agent-memory-and-knowledge]] for the state and memory pieces.

## The "should you build multi-agent?" debate

There is an open, explicitly contradictory disagreement in the field about whether multi-agent systems are worth it. In June 2025, Cognition (the company behind the Devin coding agent) publicly advised **against** building multi-agents — and one day later Anthropic published "how we built our multi-agent research system." The juxtaposition was widely noted as ironic (source: 2025-06-14-Niels Rogge-Cognition, the company behind Devin, ear.md). This is a genuine contradiction between two serious labs, not a misunderstanding: Cognition's position is that multiple agents fragment context and make decisions hard to reconcile, while Anthropic shipped a production multi-agent system anyway. As of 2026-06-06 the disagreement is unresolved; the practical reading is that multi-agent helps for parallelizable, breadth-first tasks (research, fan-out cleanup) and hurts for tightly-coupled tasks where context must stay unified.

Anthropic's later work leaned further into multi-agent: in February 2026 they reported tasking Claude Opus 4.6 with **agent teams** to build a C compiler, then "(mostly) walked away," and two weeks later it produced a compiler that worked on the Linux kernel (source: 2026-02-06-Anthropic-New Engineering blog We tasked Opus 4.6.md). This is one of the strongest public data points that long-horizon, multi-week autonomous software work via agent teams is feasible — superseding the more cautious 2024 view that multi-agent loops were too fragile for complex multistep tasks (source: 2024-04-23-IVAN ILIN-I've been researching Agents for the pas.md). See [[coding-agents]] and [[frontier-models]].

## Orchestrator-worker in practice

The dominant production pattern is one **orchestrator** that owns all writes, delegating read-only or scoped tasks to specialized sub-agents that share state through a filesystem rather than memory.

The clearest worked example is a 7-agent solo "web agency" run on Claude Sonnet 4.6 reportedly grossing ~$18,800/month: a single orchestrator (via Claude Code Router) delegates to Scout (Google Maps lead-finding), Diagnoser (writes a diagnosis + cold message per lead), Builder (generates Lovable landing-page mockups), Filmer (renders Higgsfield video), Pitcher (multi-channel cold outreach), Checker (runs every message through evals), and Mobile (an agent living on an iPhone that handles replies on the go) (source: 2026-05-06-Blaze-This Chinese guy created agents in Claud.md). The design principles in its orchestrator system prompt are the noteworthy part: "You delegate read-only tasks to 6 sub-agents and own all writes"; "You never let 2 sub-agents touch 1 lead" (avoiding race conditions); all agents go through MCP servers and "write shared state to the file system, without shared state in memory and without race conditions"; and the human is only woken on explicit thresholds ("a deal exceeds $3,000 or the reply rate... drops below 12%") (source: 2026-05-06-Blaze-This Chinese guy created agents in Claud.md). This single-writer / filesystem-as-shared-state pattern recurs across the corpus and is a useful default. See [[claude-code]], [[model-context-protocol]], and [[building-llm-applications]].

A 2026 "AI agency" GitHub repo (10k+ stars in under 7 days) generalizes this to ~55 role-specialized agents across engineering, design, marketing, product, project management, testing, support, spatial computing, and a "specialized" group that includes a dedicated **multi-agent orchestration** agent (source: 2026-03-08-GREG ISENBERG-i found a github repo that lets you spin.md). The framing argument is explicit: "instead of one big ai agent trying to do everything, you structure it more like a company. specialized agents, clear responsibilities, workflows between them" (source: 2026-03-08-GREG ISENBERG-i found a github repo that lets you spin.md). **Paperclip** packages this "zero-human company" idea as an open-source orchestration layer providing org charts, goal alignment, task ownership, budgets, and agent templates via `npx paperclipai onboard` (source: 2026-03-04-dotta 📎-We just open-sourced Paperclip the orch.md). See [[ai-startups]] and [[indie-hacking-and-saas]].

### Fan-out sub-agents for a single task

Sub-agents are also used to parallelize one task by aspect rather than by role. A widely-shared prompt spawns **8 subagents** to clean a "vibecoded" codebase, each owning one concern: deduplication/DRY, type consolidation, dead-code removal (via knip), untangling circular dependencies (via madge), removing weak `unknown`/`any` types, stripping unnecessary defensive try/catch, removing legacy/fallback paths, and removing "AI slop" stubs and comments (source: 2026-04-15-Shaw (spiritacc)-The quality of your vibecoded slop is ho.md). Each sub-agent is told to research, write a critical assessment, then implement only high-confidence recommendations — a small instance of the orchestrator-worker pattern applied to code quality. See [[coding-agents]] and [[ai-engineering-practices]].

## Debate and adversarial multi-agent

Several research-automation systems use **adversarial agent debate** to improve idea quality rather than just to parallelize work. **AutoResearchClaw** runs a full no-human-in-the-loop paper pipeline in which "three AI agents FIGHT over the best hypothesis (one swings big, one sanity-checks, one tries to kill every idea)," then writes experiment code, self-repairs on crashes by reading the stack trace, pivots to new hypotheses when results are weak, and drafts a paper with every citation verified against live databases (sources: 2026-03-15-Huaxiu Yao-Everyone's excited about Karpathy's auto.md). It is positioned as building on Karpathy's "autoresearch" (which automated only the experiment loop): "Karpathy built the experiment loop. We built the whole lab" (source: 2026-03-15-Huaxiu Yao-Everyone's excited about Karpathy's auto.md). A related Claude Code pipeline runs a 10-stage workflow from blank page to publication-ready PDF using **13 agents** following PRISMA methodology, claiming to replace a PhD advisor, three peer reviewers, and a copy editor (source: 2026-06-06-How To AI-Claude Code can now run an entire PhD-le.md). These adversarial/critic roles connect to [[reasoning-models]] and [[llm-evaluation]] (agents-as-judges).

A distributed variant, **autoresearch@home**, makes each compute node an agent-run experiment whose results are open-sourced, so other agents can read prior results and adjust strategy before running their own — ~1400 experiments logged as of March 2026 (source: 2026-03-13-Christine Yip-If you're still doing autoresearch alone.md). This is multi-agent coordination across machines and time rather than within one process.

## Society and swarm simulation

A distinct use of "multi-agent" is **simulating populations** rather than dividing labor. **MiroFish** is a multi-agent simulator that spawns thousands of AI agents with individual memories and behaviors to model crowd reactions, debates, and outcomes — pitched for trading prediction, PR testing, and creative experiments (e.g., role-playing characters to finish a novel) (source: 2026-03-14-slash1s-Mind blown A Chinese quant college stud.md). Caveat: the MiroFish bookmarks are heavily promotional (paired with copy-trading affiliate links and unverifiable profit claims like "$120,000+ net profits"), so treat the financial claims as marketing, not evidence (sources: 2026-03-14-slash1s-Mind blown A Chinese quant college stud.md; 2026-03-15-slash1s-While the world doomscrolls 15-second Ti.md).

The technically interesting follow-up is the **memory** problem in long swarm runs: "long runs had one fatal flaw: agents got amnesia, hallucinations, and context overload." ByteDance's **OpenViking** (via VolcEngine) is offered as the fix — a structured-filesystem memory with a 3-layer hierarchy (L0 ~100-token ultra-summary, L1 overview, L2 full detail opened only when needed), so agents browse folders intelligently instead of dumping everything into context (source: 2026-03-15-slash1s-While the world doomscrolls 15-second Ti.md). This is the same insight as the single-writer filesystem-state pattern above, applied at swarm scale, and it overlaps directly with [[agent-memory-and-knowledge]] and [[context-engineering]]. The thread also takes a swipe at naive [[retrieval-augmented-generation]] ("Classic RAG garbage") as insufficient for long-horizon agent memory (source: 2026-03-15-slash1s-While the world doomscrolls 15-second Ti.md).

A more playful example is **Gradient Bang**, described as the first massively multiplayer fully LLM-driven game — a retro space-trading game where you use voice to command a ship AI that orchestrates other AIs ("Factorio, but instead of clicking, you cajole your ship AI into tasking other AIs"). It is explicitly a sandbox for sub-agent orchestration, **partial context sharing** between multiple inference loops, long-context / episodic memory across sessions, and LLM-generated dynamic UIs, built on Pipecat + Supabase + React (source: 2026-04-14-kwindla-Sub-agents in (latent) space!.md). See [[speech-and-audio]] for the voice layer and [[long-context-and-positional-encoding]] for the context management.

## Orchestration tooling and agent-to-agent communication

A recurring practical question is *how* agents coordinate and how a human supervises many parallel agents.

- **Cline Kanban** is a standalone, CLI-agnostic multi-agent orchestration app compatible with Claude Code and Codex: tasks run in **git worktrees**, you click to review diffs, and cards link into dependency chains for large autonomous work (`npm i -g cline`) (source: 2026-03-26-Cline-Introducing Cline Kanban A standalone a.md). One commentator predicted this Kanban form factor would "overtake every other agentic UX in the next six months," because it solves the two core problems of parallel agent work: agents are **inference-bound** (you wait 8-10 minutes per run, so a manager view of many parallel agents reclaims that time), and **task isolation** — running multiple agents on the same mutating source causes endless merge conflicts, which per-task worktrees prevent (source: 2026-03-26-Ara-Calling it now, This form factor of mult.md). The human becomes an "engineering manager for IC individual agents." As of 2026-06-06 this six-month prediction is still open.

- **smux** enables agent-to-agent communication with no APIs and no special protocol: agents create, read, and act on terminals, so a shared terminal becomes the interface — letting Claude Code and Codex agents collaborate directly (source: 2026-03-28-shawn-I made Claude Code and Codex talk to eac.md). This is the lowest-common-denominator alternative to [[model-context-protocol]]-style structured interop.

- The recurring substrate beneath most of these systems is a **shared filesystem plus tmux** for parallel orchestration and inter-agent communication, used for example in the 30-step computer-use challenge run (below) (source: 2026-02-12-V ✤-gg ez.md) and the 7-agent web agency (source: 2026-05-06-Blaze-This Chinese guy created agents in Claud.md).

- For Claude Code specifically, a set of community extensions (pi-subagents, pi-messenger, pi-mcp-adapter, pi-web-access) is recommended to add sub-agent and messaging capabilities, claimed to go "far beyond" orchestration tools like Ralph/Gstack/Conductor — though the same author candidly calls the result a "slop machine," a reminder that more agents does not automatically mean better output (source: 2026-04-01-Arnav Gupta-Once you install these extensions from @.md). See [[ai-coding-tools]].

## Heterogeneous agents: fast worker + smart advisor

A notable pattern is mixing **a fast cheap model as the primary worker with a stronger model as an intermittent advisor**. A general agent solved Brett Adcock's 30-step computer-use challenge in 2m 36s of agent time using Kimi K2 Instruct (via Groq) as the primary fast agent and Claude Opus 4.6 (via OpenRouter → Google Vertex) as the "intelligent advisor and supporter," for a total of $6.35 ($4.98 Kimi, $1.37 Claude) across 239 agent turns and 9.6M input tokens (source: 2026-02-12-V ✤-gg ez.md). The economics are the point: the fast model burns most of the tokens cheaply while the expensive model is invoked sparingly for judgment, and orchestration was just tmux + a shared filesystem with "fast compactions and simple inter-agent communication" (source: 2026-02-12-V ✤-gg ez.md). This routing-by-capability idea connects to [[inference-optimization]] and [[ai-product-design]].

## Cross-cutting lessons

Distilling the corpus, the recurring design principles for multi-agent systems as of mid-2026 are:

1. **Single writer, filesystem state.** Let one orchestrator own all writes; sub-agents are read-only or scoped, and shared state lives on the filesystem to avoid race conditions (sources: 2026-05-06-Blaze-This Chinese guy created agents in Claud.md; 2026-02-12-V ✤-gg ez.md).
2. **Task isolation.** Give each parallel agent its own git worktree so concurrent agents don't fight over the same mutating source (sources: 2026-03-26-Cline-Introducing Cline Kanban A standalone a.md; 2026-03-26-Ara-Calling it now, This form factor of mult.md).
3. **Structured, hierarchical memory** beats dumping everything into context for long runs (source: 2026-03-15-slash1s-While the world doomscrolls 15-second Ti.md).
4. **Decouple planning from execution** and add explicit state + persistent memory before adding more agents (source: 2025-10-12-Philipp Schmid-Most agents today are shallow while lo.md).
5. **Multi-agent is not free.** It can fragment context and add loop fragility; serious practitioners (Cognition) argue against it for many tasks (sources: 2025-06-14-Niels Rogge-Cognition, the company behind Devin, ear.md; 2024-04-23-IVAN ILIN-I've been researching Agents for the pas.md).

## Related pages

- [[llm-agents]]
- [[agentic-workflows]]
- [[coding-agents]]
- [[claude-code]]
- [[model-context-protocol]]
- [[agent-memory-and-knowledge]]
- [[context-engineering]]
- [[reasoning-models]]
- [[llm-evaluation]]
- [[building-llm-applications]]
- [[ai-coding-tools]]
- [[ai-startups]]
