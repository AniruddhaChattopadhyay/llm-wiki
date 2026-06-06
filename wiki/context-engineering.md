---
# Context Engineering

**Summary**: Context engineering is the discipline of deciding what to put in an LLM's context window (and what to keep out), built around the empirical finding that long context degrades model performance ("context rot") rather than being a free resource. This page covers the failure modes, the KV-cache and token-efficiency tactics, recursive/code-driven workarounds, and the emerging idea of models managing their own context.

**Sources**: 2025-05-11-Andrej Karpathy-We're missing (at least one) major parad.md, 2025-07-15-Chroma-Introducing our latest technical report.md, 2025-07-25-AVB-This is an awesome article. The best par.md, 2025-07-29-jason-How do you approach chunking very long d.md, 2025-08-15-ℏεsam-There is no better place on the internet.md, 2025-09-11-Latent.Space-🆕 Everything you should know about Cont.md, 2025-09-11-swyx-Lance is SUCH a rare enjoyable treat to.md, 2025-10-29-Dickson Tsai-This is by far the best post on advanced.md, 2025-12-04-dex-this was a really hard talk to write bec.md, 2026-02-18-ℏεsam-great article. there’s a huge untapped p.md, 2026-03-12-vipli-just shipped rlm (recursive language mod.md, 2026-03-13-Jay Scambler-Introducing autocontext a recursive sel.md, 2026-05-25-Peter Steinberger-Folks when you write skills, ask your a.md

**Last updated**: 2026-06-06

---

## What context engineering is

Context engineering is the practice of curating what goes into an LLM's context window for a given call: the system prompt, tools, retrieved documents, conversation history, and memory. It emerged as a named discipline around mid-2025 as practitioners realized that simply stuffing everything into an ever-larger window does not work. The canonical survey of the topic is Lance Martin's roughly one-hour Latent Space podcast braindump, which "summarized ALL the debates and ideas in context engineering" (source: 2025-09-11-Latent.Space-🆕 Everything you should know about Cont.md). swyx praised Martin for treating AI engineering "like the academic he used to be" and framed the goal in LLM terms: "you want good encoding, and good/interactive decoding" of context (source: 2025-09-11-swyx-Lance is SUCH a rare enjoyable treat to.md). For a structured self-study path covering the theory and code of context, [[retrieval-augmented-generation]], [[agent-memory-and-knowledge]], and agentic systems, ℏεsam recommended a GitHub repo described as "literally a course with a learning path" (source: 2025-08-15-ℏεsam-There is no better place on the internet.md).

## Context rot: more context is not free

The empirical foundation for the whole field is Chroma's July 2025 technical report "Context Rot: How Increasing Input Tokens Impacts LLM Performance." Its central finding is that "models do not use their context uniformly" — performance degrades as input length grows, so a token placed deep in a long context is not as reliably used as the same token in a short one (source: 2025-07-15-Chroma-Introducing our latest technical report.md). This is closely tied to the broader [[long-context-and-positional-encoding]] problem; large advertised context windows do not translate into uniformly usable context.

The Latent Space resource catalogues the specific ways long context fails in practice, drawing on Chroma's Context Rot research and Drew Breunig's "Context Fails" writing (source: 2025-09-11-Latent.Space-🆕 Everything you should know about Cont.md):

- **Context Poisoning** — a hallucination or error enters the context and is then repeatedly referenced as if true.
- **Context Distraction** — the context grows so large the model over-focuses on it and ignores its trained knowledge.
- **Context Confusion** — superfluous content in the context influences the response unhelpfully.
- **Context Clash** — different parts of the context contradict each other.

The practical upshot is that context is a scarce, actively-managed budget rather than a dumping ground — the inverse of the "just use a bigger window" assumption.

## Building around the KV cache

A core efficiency tactic is to design the application so it repeatedly hits the prefill **KV cache** rather than recomputing it. AVB, summarizing Manus's agent-design article, calls "build around the KV cache" the best advice in it: if your system prompt stays consistent, your tool definitions stay constant, and you only ever append to the conversation JSON (never edit earlier turns), you maximize cache hits and cut both cost and latency (source: 2025-07-25-AVB-This is an awesome article. The best par.md). This connects context engineering directly to [[inference-optimization]] — a stable prefix is both a quality decision and a serving-cost decision. The implication is a discipline against mutating earlier context, which can conflict with naive "just re-summarize the history" approaches.

## Token efficiency and skill bloat

As agents adopt "skills" — markdown instruction files loaded into context — a new failure mode appears: bloated descriptions that get loaded into *every* context window. Peter Steinberger's advice (May 2026) is to ask the agent to write skills that are token efficient and to "relax grammar," because verbose skill descriptions are "loaded into every context"; he shipped a skill that finds the worst offenders (source: 2026-05-25-Peter Steinberger-Folks when you write skills, ask your a.md). This is the practical, day-to-day side of context engineering for [[claude-code]] and other [[coding-agents]]: see [[prompt-patterns-and-system-prompts]] and [[ai-engineering-practices]].

ℏεsam argues there is "huge untapped potential in interconnected markdown context vaults" (CLAUDE.md-style skill files) for agents, and makes a strong forward claim: "Skills (+ CLI) will render out 90% of MCPs and will become the new standard" (source: 2026-02-18-ℏεsam-great article. there’s a huge untapped p.md). As of 2026-06-06 this is a prediction, not settled fact, and it is in tension with the continued investment in [[model-context-protocol]]; treat it as a contested view about where context delivery is heading. Dickson Tsai highlights a complementary mechanism: using [[claude-code]] **hooks** to "context engineer and prevent slop," and notes such work can be distributed as plugins bundling agents, hooks, commands, and MCP (source: 2025-10-29-Dickson Tsai-This is by far the best post on advanced.md). dex (Dexter Horthy) gave a standalone talk on "advanced context engineering" that he found hard to write because it had to cover fresh ground beyond prior discussions (source: 2025-12-04-dex-this was a really hard talk to write bec.md).

## Working around context limits: chunking and recursion

For inputs that genuinely exceed what fits or what the model uses reliably, the long-standing tactic is chunking. In July 2025 jason (jxnl) was asking the open question of how to chunk very long documents of 1,500–2,000 pages for processing (source: 2025-07-29-jason-How do you approach chunking very long d.md), reflecting that document chunking — the entry point to [[retrieval-augmented-generation]] and [[vector-search]] — was still an unsolved, ad hoc problem at that time.

By March 2026 a more structural answer emerged: **recursive language models (RLM)**. vipli shipped `rlm-cli` (npm `rlm-cli`, MIT licensed), based on the recursive language models paper (arXiv:2512.24601). Instead of stuffing the entire context into one call "and hoping it doesn't go into context rot," the LLM writes code to process the data — slicing, chunking, running sub-queries on pieces, and looping until it gets the answer; it works across Claude, GPT, and Gemini and auto-loads a project's file tree as context (source: 2026-03-12-vipli-just shipped rlm (recursive language mod.md). RLM reframes the problem: rather than fit everything in context, treat the context as an external store the model queries programmatically, which directly attacks context rot. This is a [[reasoning-models]]/[[agentic-workflows]]-style approach to a context problem and overlaps with [[tool-use-and-function-calling]].

## Self-improving and self-managing context

A recurring thread is letting the model manage its own context rather than having humans hand-write it. Karpathy (May 2025) proposed "**system prompt learning**" as a missing LLM learning paradigm: pretraining is for knowledge and finetuning (SL/RL) changes parameters, but much human learning is more like editing your own notes — "remembering" explicit problem-solving strategies for next time. He argues a large part of a system prompt could be learned by the model writing "a book for itself on how to solve problems," using edits instead of gradient descent, and that this is more data-efficient because a knowledge-guided review is a higher-dimensional feedback channel than a scalar reward (source: 2025-05-11-Andrej Karpathy-We're missing (at least one) major parad.md). He was prompted by reading Claude's ~17,000-word system prompt, which encodes not just style but problem-solving strategies (e.g. explicit step-by-step counting to solve "how many r's in strawberry"). This idea sits between [[prompt-patterns-and-system-prompts]], [[agent-memory-and-knowledge]], and [[reinforcement-learning-for-llms]], and relates to broader [[fine-tuning]] alternatives.

Jay Scambler's `autocontext` (March 2026) is a concrete instance of this direction: an open-sourced "recursive self-improving harness" to help agents and future iterations of themselves succeed on tasks, explicitly inspired by Karpathy's autoresearch (source: 2026-03-13-Jay Scambler-Introducing autocontext a recursive sel.md). Together these mark a 2025→2026 shift in the field's framing: from humans hand-curating context (the 17k-word system prompt Karpathy critiqued) toward agents recursively building and improving their own context.

## Open questions and caveats (as of 2026-06-06)

- Karpathy's system-prompt-learning is still a research proposal with "a lot of details left to figure out" (how edits work, how to migrate explicit text into weights) (source: 2025-05-11-Andrej Karpathy-We're missing (at least one) major parad.md). Whether `autocontext`-style harnesses deliver on it remains open (source: 2026-03-13-Jay Scambler-Introducing autocontext a recursive sel.md).
- ℏεsam's "Skills + CLI will replace 90% of MCPs" is a strong, unverified prediction that contradicts ongoing MCP adoption — flagged as contested, not established (source: 2026-02-18-ℏεsam-great article. there’s a huge untapped p.md).
- The KV-cache advice assumes a stable prefix; it can conflict with strategies that rewrite history (e.g. mid-conversation summarization) and is provider-/serving-dependent (source: 2025-07-25-AVB-This is an awesome article. The best par.md).

## Related pages

- [[long-context-and-positional-encoding]]
- [[retrieval-augmented-generation]]
- [[agent-memory-and-knowledge]]
- [[prompt-patterns-and-system-prompts]]
- [[inference-optimization]]
- [[claude-code]]
- [[model-context-protocol]]
- [[agentic-workflows]]
- [[tool-use-and-function-calling]]
- [[llm-agents]]
- [[reasoning-models]]
- [[vector-search]]
---
