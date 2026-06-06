---
# Chain-of-Thought & Reasoning Prompts

**Summary**: Techniques for coaxing step-by-step reasoning out of LLMs at prompt time — standard Chain-of-Thought (CoT), its self-verifying variant Reverse Chain-of-Thought (RCoT), and the canonical guides (Google's prompt-engineering whitepaper) that cover them alongside ReAct and few-shot prompting.

**Sources**: 2025-04-25-Alex Prompter-Most believe that Chain-of-Thought is en.md, 2025-06-22-Nina-Google’s 69-page whitepaper on Prompt En.md, 2025-08-01-Victor-This Free comprehensive guide will teach.md

**Last updated**: 2026-06-06

---

Chain-of-Thought (CoT) is the family of [[prompting-techniques]] that ask a model to spell out intermediate reasoning steps before committing to a final answer, rather than emitting the answer directly. It remains one of the standard tools in every prompt-engineering curriculum (source: 2025-06-22-Nina-Google’s 69-page whitepaper on Prompt En.md). Note that the bookmarks assigned to this page are mostly pointers to external guides rather than deep technical write-ups, so the specifics below are thin; the heavier treatment of model-side reasoning lives on [[reasoning-models]].

## Standard Chain-of-Thought

CoT is widely treated as the default way to "improve LLM reasoning" — the assumption being that simply making the model think step by step is enough to get better answers (source: 2025-04-25-Alex Prompter-Most believe that Chain-of-Thought is en.md). It is listed as a core technique alongside system/role prompting, ReAct, code-based prompting, and zero-/one-/few-shot prompting in Google's prompt-engineering whitepaper (source: 2025-06-22-Nina-Google’s 69-page whitepaper on Prompt En.md). CoT sits on the spectrum between simple prompting and full agentic patterns: comprehensive guides position it as an "advanced method" that bridges basic prompting and building [[llm-agents]] (source: 2025-08-01-Victor-This Free comprehensive guide will teach.md).

## Reverse Chain-of-Thought (RCoT)

A counter-claim to the "CoT is enough" view: Reverse Chain-of-Thought is pitched as a smarter alternative that catches reasoning flaws standard CoT misses and fixes them without human intervention (source: 2025-04-25-Alex Prompter-Most believe that Chain-of-Thought is en.md). This is the one explicit contradiction in the assigned sources — the Alex Prompter thread (2025-04-25) directly pushes back on the common belief that plain CoT is sufficient, arguing a self-verifying reverse pass is needed to surface errors CoT alone leaves in place (source: 2025-04-25-Alex Prompter-Most believe that Chain-of-Thought is en.md). The bookmark itself is only the thread opener, so the mechanism is not spelled out here; the broad idea (reconstruct the problem from the generated answer to check consistency) is a self-checking loop, conceptually related to self-consistency and the verification ideas covered under [[reasoning-models]].

Caveat as of 2026-06-06: this is a single promotional thread, not a citation to a peer-reviewed result. Treat the "fixes them without human help" claim as needing verification rather than established fact.

## How this relates to reasoning models

The prompt-time techniques on this page predate and overlap with, but are distinct from, the trained-in reasoning of modern [[reasoning-models]] (the o-series, DeepSeek-R1, and similar). Prompt-level CoT asks any base model to reason on demand; reasoning models bake an extended internal chain-of-thought into the weights via [[reinforcement-learning-for-llms]] and spend [[reasoning-models]]-style test-time compute on it. As of 2026, much of the lift that prompt-level CoT used to provide on frontier models is now handled natively by reasoning models, so explicit "think step by step" prompting matters less on those models than it did in 2022-2024 — though the assigned bookmarks (all 2025) still treat CoT as a primary, hand-written technique (sources: 2025-06-22-Nina-Google’s 69-page whitepaper on Prompt En.md; 2025-08-01-Victor-This Free comprehensive guide will teach.md). Verify against current model behavior before assuming a prompt-level CoT trick is still needed.

## Reference guides

Two of the three bookmarks are recommendations of learning material rather than techniques:

- Google's 69-page prompt-engineering whitepaper, called out as "still one of the best out there" and recommended for anyone whose build process involves prompts. It covers prompt best practices, system and role prompting, CoT, ReAct, code-based prompting, and zero-/one-/few-shot prompting (source: 2025-06-22-Nina-Google’s 69-page whitepaper on Prompt En.md).
- A free comprehensive prompt-engineering guide spanning basic techniques through advanced methods including CoT, ReAct, and building AI agents, pitched at both researchers and developers (source: 2025-08-01-Victor-This Free comprehensive guide will teach.md).

Both repeatedly pair CoT with ReAct (reason + act with tools), which is covered under [[tool-use-and-function-calling]] and [[agentic-workflows]], reinforcing that reasoning prompts are usually taught as the on-ramp to agents. See [[learning-resources]] for the broader catalog of guides and [[prompt-patterns-and-system-prompts]] for the system/role-prompting half of the Google whitepaper.

## Related pages

- [[prompting-techniques]]
- [[reasoning-models]]
- [[prompt-patterns-and-system-prompts]]
- [[reinforcement-learning-for-llms]]
- [[tool-use-and-function-calling]]
- [[agentic-workflows]]
- [[llm-agents]]
- [[learning-resources]]
---
