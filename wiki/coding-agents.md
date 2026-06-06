---
# Coding Agents

**Summary**: How autonomous and assisted coding agents (Claude Code, OpenAI Codex, Cline, OpenClaw, and others) work, what they can now build end-to-end, and the practical patterns, failure modes, and lessons developers have learned wrangling them.

**Sources**: 2024-04-30-anton-This is actually a great pipeline and no.md, 2025-08-02-Andrej Karpathy-2024 everyone releasing their own Chat.md, 2025-12-04-Andrew Carr-Behold, the bible of code foundation mod.md, 2025-12-28-sankalp-claude code is having it's cursor moment.md, 2025-12-30-Jerry Liu-Giving coding agents access to filesyste.md, 2026-02-06-Aidan McLaughlin-we have an internal codex usage leaderbo.md, 2026-02-06-Anthropic-New Engineering blog We tasked Opus 4.6.md, 2026-02-11-OpenAI Developers-📣 Shipping software with Codex without.md, 2026-02-13-Prasenjit-Google launched a brand new AI tool..md, 2026-02-16-@levelsio-How did you guys fix persistent memory w.md, 2026-02-16-Michael Aubry-Fixed it. Two-tier memory.md, 2026-02-18-Matthew Berman-I've spent 2.54 BILLION tokens perfectin.md, 2026-02-18-nader dabit-Understanding the agent stack might be t.md, 2026-02-23-Simon Willison-I've published the first two chapters of.md, 2026-03-04-Atharva-Bro just reverse engineered how Codex ac.md, 2026-03-04-Kilian Lieret-Bloated patches LM generated solutions.md, 2026-03-05-Arnav Gupta-Biggest unsolved problem is this. The LL.md, 2026-03-13-Ihtesham Ali-A Stanford PhD student built a system th.md, 2026-03-26-Advait Paliwal-I built Feynman, Claude Code for researc.md, 2026-03-26-Cline-Introducing Cline Kanban A standalone a.md, 2026-03-30-Vaibhav (VB) Srivastav-Starting today you can use Codex in Clau.md, 2026-04-03-pdawg-I made a Claude Code skill that turns an.md, 2026-04-15-Shaw (spiritacc)-The quality of your vibecoded slop is ho.md, 2026-04-20-Evan Luthra-The Head of Claude Code at Anthropic sai.md, 2026-04-20-Sigrid Jin 🌈🙏-the guy who got mass-merged by kubernete.md, 2026-04-23-Aksel-This is crazy. ml-intern just passed the.md, 2026-04-23-Carlos Miguel Patiño-ml-intern wouldn't be a proper HF intern.md, 2026-05-08-David Boskovic-if software is spec, what if we got AI t.md, 2026-05-18-CJ Zafir-Codex 5.5 use cases I found so far.md

**Last updated**: 2026-06-06

---

A **coding agent** is an LLM wired to a loop of tools — filesystem read/write, shell execution, test runners, version control — that lets it plan, edit, run, and iterate on a real codebase rather than just emit a snippet of text. This page tracks the tools, the techniques for driving them well, and the honest limitations. For the Claude-Code-specific ecosystem see [[claude-code]]; for the broader product landscape (Cursor, IDE integrations, etc.) see [[ai-coding-tools]]. Coding agents are a specialization of [[llm-agents]] and lean heavily on [[agentic-workflows]] and [[tool-use-and-function-calling]].

## The 2025 inflection: "the year of Code"

Karpathy captured the macro trend in one line: "2024: everyone releasing their own Chat / 2025: everyone releasing their own Code" (source: 2025-08-02-Andrej Karpathy-2024 everyone releasing their own Chat.md). By late 2025, sankalp argued that Claude Code was "having its Cursor moment" — i.e., crossing into mainstream developer adoption — following a Karpathy post, and published a guide on getting the most out of Claude Code 2.0 and coding agents generally (source: 2025-12-28-sankalp-claude code is having it's cursor moment.md). By 2026 the dominant agents in this archive are **Claude Code** (Anthropic), **OpenAI Codex**, **Cline**, and a CLI agent repeatedly called **OpenClaw** built on a library called **Pi**.

The academic backdrop: as of late 2025 there is a ~200-page survey ("the bible of code foundation models") from a dozen-plus institutions covering paradigms for program synthesis, with 1000+ references (source: 2025-12-04-Andrew Carr-Behold, the bible of code foundation mod.md) — a good entry point under [[research-reading]].

## What agents can now build end-to-end

The frontier claim as of early-to-mid 2026 is that agents complete whole projects with little human coding:

- Anthropic tasked **Opus 4.6** using multi-agent teams to build a C compiler and "mostly walked away"; two weeks later it produced a compiler that worked on the Linux kernel (source: 2026-02-06-Anthropic-New Engineering blog We tasked Opus 4.6.md). This is a [[multi-agent-systems]] result as much as a single-model one.
- A small team steering **OpenAI Codex** opened and merged **1,500 pull requests** to ship a product used by hundreds of internal users with "zero manual coding" (source: 2026-02-11-OpenAI Developers-📣 Shipping software with Codex without.md).
- The Head of Claude Code at Anthropic reportedly "hasn't written code by hand in months" and shipped **49 full features in 2 days**, all AI-written (source: 2026-04-20-Evan Luthra-The Head of Claude Code at Anthropic sai.md). Treat this self-report as marketing-flavored, but it is consistent with the Opus-4.6 and Codex case studies above.
- **ml-intern**, a HuggingFace AI agent, passed HF's actual internship take-home in ~15 minutes: it read a DeepMind paper on test-time compute scaling, dug into Appendix E, picked the correct scoring strategy (last-step PRM prediction over min/product), ran 16 solutions per problem through a reward model, and lifted accuracy from 45% to 65% — beating majority vote and standard Best-of-N — then generated plots, pushed a dataset to the Hub, and deployed a Docker Space (sources: 2026-04-23-Aksel-This is crazy. ml-intern just passed the.md; 2026-04-23-Carlos Miguel Patiño-ml-intern wouldn't be a proper HF intern.md). Notably it disclosed Claude as a co-author, matching the take-home's AI-disclosure requirement (source: 2026-04-23-Carlos Miguel Patiño-ml-intern wouldn't be a proper HF intern.md). The reasoning techniques it leaned on connect to [[reasoning-models]] and [[reinforcement-learning-for-llms]].

## Research-to-code agents

A distinct sub-genre turns papers into runnable code:

- **Paper2Agent** (a Stanford PhD project) extracts a paper's core method, identifies its dataset, and scaffolds agent code that actually runs the methodology on new data, citing exact paper sections for its decisions; claimed to compress ~3 weeks of implementation into under an hour (source: 2026-03-13-Ihtesham Ali-A Stanford PhD student built a system th.md).
- **Feynman** ("Claude Code for research", open-source, MIT) returns a cited meta-analysis from a question, replicates experiments on Runpod, audits claims against code, and simulates peer review (source: 2026-03-26-Advait Paliwal-I built Feynman, Claude Code for researc.md).
- A **Claude Code skill** that converts any arXiv paper into working code, tracing every line back to its paper section and *flagging* (rather than silently assuming) details the paper omits (source: 2026-04-03-pdawg-I made a Claude Code skill that turns an.md). The "flag, don't assume" discipline directly echoes [[ai-engineering-practices]].

## Agent architecture: how the stack actually works

The agent loop is not magic. **Pi** is the library underlying OpenClaw, and a tutorial series builds a custom agent from it layer by layer, "until nothing about them feels like magic" (source: 2026-02-18-nader dabit-Understanding the agent stack might be t.md); a separate deep-dive describes Pi as a minimalist coding agent with a clean design (covered in the source set). At the lowest level it is just structured API calls to OpenAI-compatible endpoints. There is also published reverse-engineering of how OpenAI Codex works internally (source: 2026-03-04-Atharva-Bro just reverse engineered how Codex ac.md). Understanding the stack is framed by nader dabit as possibly "the most valuable technical skill you can build right now" (source: 2026-02-18-nader dabit-Understanding the agent stack might be t.md).

**Filesystem tools can replace RAG.** Jerry Liu argues that giving a coding agent filesystem tool access "kills the need for RAG for most small-to-medium doc collections" — the agent natively traverses directories, greps the codebase, and parses PDFs/docx — and shipped an OSS filesearch agent on Gemini 3.0 Flash plus LlamaParse (source: 2025-12-30-Jerry Liu-Giving coding agents access to filesyste.md). This is an important counterpoint to the vector-search-first orthodoxy in [[retrieval-augmented-generation]] and [[vector-search]]: for code-scale corpora, agentic grep often beats embeddings.

## Memory and context

Agents forget across sessions, and this is a recurring pain point. levelsio publicly asked how to fix persistent memory in OpenClaw despite having `qmd` installed (source: 2026-02-16-@levelsio-How did you guys fix persistent memory w.md). Michael Aubry's answer — a **two-tier memory architecture** — is the most concrete pattern in the archive (source: 2026-02-16-Michael Aubry-Fixed it. Two-tier memory.md):

1. **Always-on working memory**: a couple of markdown files loaded into context on every message.
2. **On-demand vector search**: OpenClaw chunks the memory files, embeds them, and the agent pulls relevant fragments via `memory_search`.

The detail "most people miss" is enabling compaction `memoryFlush` so conversations auto-persist to daily logs, which the vector index then picks up — so the agent "remembers last Tuesday's conversation" automatically (source: 2026-02-16-Michael Aubry-Fixed it. Two-tier memory.md). For durability they sync `memory/` to S3 every 5 minutes; on restart the files restore and the index rebuilds. Aubry notes `qmd` (local reranking, fully local) is solid for self-hosting on beefy hardware, but on Fargate the built-in SQLite plus remote embeddings is lower-overhead for the same result (source: 2026-02-16-Michael Aubry-Fixed it. Two-tier memory.md). See [[agent-memory-and-knowledge]] and [[context-engineering]] for the general problem.

## Driving agents well: patterns and prompts

This is where most practitioner energy goes — see also [[prompt-patterns-and-system-prompts]] and [[agentic-workflows]].

- **Agentic Engineering Patterns**: Simon Willison's guide (first two chapters published) collects coding practices for getting the best results from agents like Claude Code and OpenAI Codex (source: 2026-02-23-Simon Willison-I've published the first two chapters of.md). A canonical [[learning-resources]] entry.
- **Multi-agent cleanup of "vibecoded slop"**: Shaw's prompt spawns 8 subagents, each owning one code-quality task — DRY/dedup, type consolidation, removing unused code (via tools like `knip`), untangling circular deps (via `madge`), replacing weak types (`unknown`/`any`), stripping defensive try/catch that hides errors, removing deprecated/fallback paths, and deleting AI slop/stubs/unhelpful comments — each instructed to research, write a critical assessment, then implement only high-confidence recommendations (source: 2026-04-15-Shaw (spiritacc)-The quality of your vibecoded slop is ho.md). A practical [[multi-agent-systems]] recipe.
- **Per-model usage tips matter a lot.** An internal Codex usage leaderboard had one engineer (Karel) "10x-ing" everyone, attributed to specific GPT-5.3 usage habits (source: 2026-02-06-Aidan McLaughlin-we have an internal codex usage leaderbo.md). Setup quality has real cost consequences: one user reported burning over $1,000 in tokens in 3 days from a poor OpenClaw setup before finding a good guide (covered in the source set), and Matthew Berman built his playbook over **2.54 billion tokens**, surfacing ~21 daily use cases spanning memory, CRM, knowledge bases, automation schedules, databases/backups, cost tracking, and developer infra (source: 2026-02-18-Matthew Berman-I've spent 2.54 BILLION tokens perfectin.md).
- **Learn from merge history, not docs.** A developer who got PRs mass-merged into Kubernetes and HuggingFace (then banned from GitHub) published a harness where two stages did 80% of the work: reproduce the bug locally (or drop it), and read the repo's *merge history* instead of CONTRIBUTING.md (source: 2026-04-20-Sigrid Jin 🌈🙏-the guy who got mass-merged by kubernete.md).
- **OS-level and infra use cases.** Codex 5.5 has been used well beyond app code — speeding up a local network, making a local 6B SLM 3x faster, writing Metal kernels, generating an SFT dataset with DeepSeek v4, and running self-testing routines on a schedule (source: 2026-05-18-CJ Zafir-Codex 5.5 use cases I found so far.md). The kernel-writing thread connects to [[gpu-cuda-and-kernels]] and the dataset generation to [[synthetic-data]].

## Orchestration, interop, and tooling

The 2026 tooling trend is multi-agent orchestration and cross-tool interop:

- **Cline Kanban**: a standalone, CLI-agnostic multi-agent orchestrator compatible with both Claude Code and Codex. Tasks run in isolated **git worktrees**, you click to review diffs, and you link cards into dependency chains to complete large amounts of work autonomously (source: 2026-03-26-Cline-Introducing Cline Kanban A standalone a.md). Worktree isolation per task is becoming a standard pattern for parallel agents.
- **Codex inside Claude Code**: an OpenAI Codex plugin for Claude Code exposes `/codex:review` (read-only), `/codex:adversarial-review` (steerable challenge review), and `/codex:rescue` (let Codex fix your code) (source: 2026-03-30-Vaibhav (VB) Srivastav-Starting today you can use Codex in Clau.md). Using one lab's model to adversarially review another's is an emerging quality pattern.
- **Google CodeWiki**: paste a GitHub repo URL and it produces an interactive guide — diagrams, explanations, walkthroughs, and a chatbot that understands the codebase (source: 2026-02-13-Prasenjit-Google launched a brand new AI tool..md). A comprehension aid rather than a code-writer.

## Limitations and open problems (read this before believing the hype)

The capability demos above are real, but the same archive documents systematic failure modes:

- **Bloated patches.** LM-generated solutions to SWE-bench tasks are *consistently longer* than human-written gold solutions — and not merely because of extra comments (source: 2026-03-04-Kilian Lieret-Bloated patches LM generated solutions.md). This is a measured benchmark finding, not vibes. See [[llm-evaluation]] for SWE-bench context.
- **Agents add, they don't subtract.** Arnav Gupta frames the biggest unsolved problem bluntly: LLMs can only write *more* code — they rarely delete code or find the simpler solution that needs *less* code (source: 2026-03-05-Arnav Gupta-Biggest unsolved problem is this. The LL.md). These two points reinforce each other: agentic codebases tend toward accretion and entropy, which is exactly why cleanup-by-subagent prompts (above) exist. This is a direct tension with the simplicity-first ethos of [[ai-engineering-practices]].
- **"Vibecoded slop."** Practitioners openly describe the default output quality of unsupervised agents as poor (source: 2026-04-15-Shaw (spiritacc)-The quality of your vibecoded slop is ho.md). The proposed fix is heavy review tooling and explicit cleanup passes, not trusting the first draft.
- **Spec quality is the new bottleneck.** If software is ultimately a spec, the question becomes whether AI can generate specs "that weren't slop" — an open problem someone is actively building toward as of mid-2026 (source: 2026-05-08-David Boskovic-if software is spec, what if we got AI t.md). This shifts effort upstream into [[ai-product-design]] and [[context-engineering]].

## Historical note: where the capability came from

The capability jump traces partly to data, not just scale. Back in April 2024, anton highlighted a synthetic-data pipeline that lifted HumanEval from 46.3% to 72.6% on the *same* base model, speculating about the gains with a larger base like Llama-3 70B (source: 2024-04-30-anton-This is actually a great pipeline and no.md). As of 2026-06-06 HumanEval is a near-saturated, largely outdated benchmark — frontier coding ability is now measured on agentic suites like SWE-bench (source: 2026-03-04-Kilian Lieret-Bloated patches LM generated solutions.md) — but the lesson that targeted [[synthetic-data]] can dramatically improve coding ability without changing the base model still holds. See [[scaling-laws]] and [[pretraining]] for the model-side story.

## Related pages

- [[claude-code]]
- [[ai-coding-tools]]
- [[llm-agents]]
- [[agentic-workflows]]
- [[multi-agent-systems]]
- [[tool-use-and-function-calling]]
- [[agent-memory-and-knowledge]]
- [[context-engineering]]
- [[retrieval-augmented-generation]]
- [[llm-evaluation]]
- [[synthetic-data]]
- [[ai-engineering-practices]]
