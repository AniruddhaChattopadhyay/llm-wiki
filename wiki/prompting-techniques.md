---
# Prompting Techniques

**Summary**: A survey of general prompt-engineering knowledge from the bookmark archive — the taxonomy of techniques (zero/few-shot, ensembling, decomposition, self-criticism), practical prompt tricks, automated prompt optimization (APO/GEPA/SSPO), and the longer-term idea of "system prompt learning." Chain-of-thought variants live mainly on [[chain-of-thought-prompting]] and reusable persona/system patterns on [[prompt-patterns-and-system-prompts]].

**Sources**: 2023-11-17-Andrej Karpathy-Very interesting idea. I tried a custom.md, 2024-03-10-Moritz Kremb-Anthropic (Claude) has a really neat too.md, 2024-06-14-Sophia Yang, Ph.D.-Great paper summarizing the prompt techn.md, 2024-06-26-Jack Morris-recently read one of the most interestin.md, 2025-04-25-Alex Prompter-Most believe that Chain-of-Thought is en.md, 2025-04-25-Alex Prompter-Steal my o3 prompt to learn 100+ prompt.md, 2025-05-11-Andrej Karpathy-We're missing (at least one) major parad.md, 2025-06-22-Nina-Google's 69-page whitepaper on Prompt En.md, 2025-07-08-Sophia Yang, Ph.D.-New @MistralAI cookbook Self-Supervised.md, 2025-08-01-Victor-This Free comprehensive guide will teach.md, 2025-08-25-Rimsha Bhardwaj-$50,000 worth of AI training just became.md, 2025-09-16-Asfi-To use GEPA (best optimizer in DSPy) you.md, 2025-09-17-Lakshya A Agrawal-In this context, GEPA works as a prompt.md, 2025-11-23-God of Prompt-my favorite life hack.md, 2025-12-19-elvis-Brilliant post on prompt caching!.md, 2026-01-29-am.will-This is genuinely one of the most well w.md, 2026-03-08-Rimsha Bhardwaj-I accidentally discovered how to compres.md, 2026-07-19-Johnmark Obiefuna-When an account posts something so esoteric and overtly valuable, I just follow without even checking their ti.md

**Last updated**: 2026-08-30

---

This page is the hub for general prompt engineering. Two big sub-areas have their own pages: reasoning-style prompting (CoT and its many variants) is on [[chain-of-thought-prompting]], and reusable scaffolds like role/persona prompts and long system prompts are on [[prompt-patterns-and-system-prompts]]. Closely related is [[context-engineering]] — the more recent framing that *what you put in the window* matters more than clever instruction wording.

## The taxonomy: what counts as a "technique"

The most-cited map of the field in this archive is **The Prompt Report**, which catalogs **58 text-only prompting techniques** grouped into zero-shot, few-shot, thought generation, ensembling, self-criticism, and decomposition (source: 2024-06-14-Sophia Yang, Ph.D.-Great paper summarizing the prompt techn.md). Its headline empirical claim is that, among the techniques benchmarked, **few-shot CoT performs best** (source: 2024-06-14-Sophia Yang, Ph.D.-Great paper summarizing the prompt techn.md). The same report extends well beyond raw prompting into prompt-engineering automation, answer engineering (answer shape / answer space / answer extractor), agents (tool-use, code-based, observation-based, RAG), security (prompt injection, jailbreaking, guardrails, detectors), and alignment (ambiguity, bias, calibration, prompt sensitivity) (source: 2024-06-14-Sophia Yang, Ph.D.-Great paper summarizing the prompt techn.md).

The combinatorial explosion of named variants is real. A widely-shared o3 "tutor" prompt enumerates a **287-item syllabus** of prompt-engineering techniques (source: 2025-04-25-Alex Prompter-Steal my o3 prompt to learn 100+ prompt.md). Most of that list is CoT and decomposition variants (Tree-of-Thoughts, Graph-of-Thoughts, Skeleton-of-Thought, Least-to-Most, Plan-and-Solve, Self-Ask, ReAct, etc.) — covered on [[chain-of-thought-prompting]] — plus in-context-learning mechanics (exemplar selection/ordering, KNN and Vote-K selection) and a large automated-prompt-optimization (APO) section. The practical takeaway: the named-technique zoo is mostly recombinations of a few primitives (examples, step-by-step reasoning, ensembling, critique, decomposition, retrieval). Treat exhaustive lists as a menu, not a curriculum.

Note a naming overlap worth flagging: that 287-item list mixes true *prompting* techniques with *tuning* methods (soft prompts, prefix-tuning, prompt-tuning, instruction tuning) (source: 2025-04-25-Alex Prompter-Steal my o3 prompt to learn 100+ prompt.md). Those are parameter-side methods and belong with [[parameter-efficient-tuning]] and [[fine-tuning]], not text prompting — the boundary is blurry in popular lists.

## Core primitives: zero-shot, few-shot, in-context learning

The foundational axis is the number of worked examples you put in the prompt: **zero-shot** (instruction only), **one-shot**, and **few-shot** (source: 2025-04-25-Alex Prompter-Steal my o3 prompt to learn 100+ prompt.md). Few-shot examples are a form of **in-context learning (ICL)** — the model adapts from demonstrations at inference time without weight updates. ICL quality is sensitive to *which* exemplars you pick and in *what order* (exemplar selection and ordering are listed as distinct techniques) (source: 2025-04-25-Alex Prompter-Steal my o3 prompt to learn 100+ prompt.md).

A striking demonstration of how far pure prompting can go: a paper on teaching an LLM **Kalamang** — an oral language with ~100 native speakers and only one written textbook ("The Grammar of Kalamang"), so essentially zero Kalamang in any training corpus — found that **prompting beats fine-tuning, and it's not close**, with larger models and longer context windows helping most (source: 2024-06-26-Jack Morris-recently read one of the most interestin.md). This is a clean argument for the power of in-context learning over weight updates when data is scarce, and it ties into [[long-context-and-positional-encoding]]: the whole textbook fit in context. (Humans still beat the models at this task, at least as of that 2024 reading.)

## Prompt structure best practices

Google's prompt-engineering whitepaper (a ~69-page guide) is the canonical "best practices" reference in the archive, covering general best practices, **system and role prompting**, chain-of-thought, **ReAct**, few-shot, and code-based prompting (source: 2025-06-22-Nina-Google's 69-page whitepaper on Prompt En.md). The recurring structural advice across guides: give the model a clear role, show examples, specify the output format, and let it reason step-by-step when the task is hard. Role/persona prompting and long structured system prompts are detailed on [[prompt-patterns-and-system-prompts]]; ReAct (reason + act) is really an agent loop and is expanded on [[llm-agents]] and [[tool-use-and-function-calling]].

The most important non-obvious lesson is about **the human side of the prompt**: a much-praised essay argues that poor results from coding LLMs usually stem from **ambiguous prompts**, not from the model or the harness — "fix your prompts, fix your problems," and every vague prompt is "another tug on the slot machine handle" (source: 2026-01-29-am.will-This is genuinely one of the most well w.md). This reframes prompt engineering as disambiguation rather than incantation, and is directly relevant to [[claude-code]] and [[ai-coding-tools]].

## Question design beats information dumping

A vivid case study: a YC founder used Claude as a "thinking partner" to compress a month of market research into ~3 hours, and the lesson was explicitly that **the questions changed, not the tool** (source: 2026-03-08-Rimsha Bhardwaj-I accidentally discovered how to compres.md). The workflow:

1. Feed concrete primary evidence into context (8 competitor landing pages, 3 earnings-call transcripts, 12 customer reviews, a Reddit complaint thread) rather than asking the model to "research the market" (source: 2026-03-08-Rimsha Bhardwaj-I accidentally discovered how to compres.md).
2. Ask for the *unspoken* insight ("What does every successful player understand that their customers never say out loud?") instead of "summarize these" (source: 2026-03-08-Rimsha Bhardwaj-I accidentally discovered how to compres.md).
3. Surface and stress-test assumptions ("show me the 3 assumptions this market is built on, and what would have to be true for each to be wrong") (source: 2026-03-08-Rimsha Bhardwaj-I accidentally discovered how to compres.md).
4. Force adversarial self-critique ("Write 5 questions a world-class investor would ask to destroy this idea, then answer each using only the evidence in these documents"), with follow-ups ("What's the strongest version of this argument and where does it still break?") (source: 2026-03-08-Rimsha Bhardwaj-I accidentally discovered how to compres.md).

This is the self-criticism / self-refine family from The Prompt Report applied in practice, and it pairs naturally with [[context-engineering]] (the evidence is loaded first) and [[building-llm-applications]].

## Self-criticism and Reverse Chain-of-Thought

Self-correction techniques ask the model to check or critique its own output. One example flagged as "smarter than plain CoT" is **Reverse Chain-of-Thought (RCoT)**, claimed to catch reasoning flaws standard CoT misses and fix them without human help (source: 2025-04-25-Alex Prompter-Most believe that Chain-of-Thought is en.md). Treat that "without human help" claim with caution — it's a promotional thread, not a benchmark, and self-correction methods are known to sometimes degrade correct answers. RCoT and the broader CoT family are covered on [[chain-of-thought-prompting]]; the closely related test-time-compute angle is on [[reasoning-models]].

## Practical prompt tricks

Smaller, concrete moves that recur in the archive:

- **Typo-tolerant fast writing**: GPT is "surprisingly good at correcting minor typos," so you can write very fast, ignore mistakes, and let the model clean it up (source: 2023-11-17-Andrej Karpathy-Very interesting idea. I tried a custom.md). This is a 2023 observation but still holds.
- **Transcript-to-cheatsheet**: get a YouTube/lecture transcript, then prompt Gemini to turn it into a 9:16 cheatsheet image of key takeaways (the example invokes "nano banana," i.e. Gemini's image model) (source: 2025-11-23-God of Prompt-my favorite life hack.md). See [[image-generation]] and [[multimodal-and-vision]].
- **Build-your-own-course prompts**: people use frontier reasoning models as tutors — e.g. an o3 prompt that runs an interactive 287-technique prompt-engineering course one lesson at a time (source: 2025-04-25-Alex Prompter-Steal my o3 prompt to learn 100+ prompt.md). More learning prompts on [[learning-resources]].
- **ADS-STE100 (Simplified Technical English) as a style constraint**: requiring the model to follow the aerospace/defense controlled-language standard is claimed to produce technical documentation that sounds less like generic LLM slop (source: 2026-07-19-Johnmark Obiefuna-When an account posts something so esoteric and overtly valuable, I just follow without even checking their ti.md). Treat the "non-slop" claim as practitioner advice, not a measured eval.

## Automated prompt optimization (APO)

The clearest trend across the timeline is a move from hand-crafted prompts toward **automated prompt optimization** — algorithms that iteratively rewrite a prompt against a metric. The Prompt Report already devotes a section to it (meta-prompting, APE/Automatic Prompt Engineer, gradient-free instructional search, textual-gradient optimization, RLPrompt) (source: 2024-06-14-Sophia Yang, Ph.D.-Great paper summarizing the prompt techn.md). Concrete tooling appearing over 2024–2025:

- **Anthropic's prompt optimizer** (in the Claude console): turns a simple prompt into an advanced prompt template in a few steps (source: 2024-03-10-Moritz Kremb-Anthropic (Claude) has a really neat too.md).
- **Mistral's Self-Supervised Prompt Optimization (SSPO)** cookbook: automates the trial-and-error of prompt engineering by iteratively refining prompts with Mistral models, explicitly because manual prompt engineering "is a non-standard process, heavily relying on trial and error and difficult to standardize" (source: 2025-07-08-Sophia Yang, Ph.D.-New @MistralAI cookbook Self-Supervised.md).
- **GEPA**, described as the best optimizer in **DSPy** (source: 2025-09-16-Asfi-To use GEPA (best optimizer in DSPy) you.md). To use it you need (1) an accurate hand-labeled dataset and (2) a *text explanation of why* each label is correct — the explanations are what GEPA reflects on (source: 2025-09-16-Asfi-To use GEPA (best optimizer in DSPy) you.md). More importantly, GEPA is better understood as a **general text-evolution engine**: given a target metric it evolves *any* text, not just prompts — in one notebook it evolved a full **agent's code** (adding self-reflection and iterative refinement) and improved Gemini-2.5-Pro on **ARC-AGI-1 by +5.5%**, and the paper also generates fast GPU/NPU code kernels (source: 2025-09-17-Lakshya A Agrawal-In this context, GEPA works as a prompt.md). That last point connects to [[gpu-cuda-and-kernels]] and [[llm-agents]].

As of 2026-06-06 the direction of travel is clear: the field increasingly treats prompts as **artifacts to be optimized by a metric**, not strings to be hand-tuned, which makes [[llm-evaluation]] a prerequisite — you cannot optimize a prompt without a metric to optimize against.

## System prompt learning (a proposed paradigm, not yet standard)

Karpathy argued in May 2025 that we are missing a learning paradigm he calls **"system prompt learning."** His framing: pretraining is for knowledge, fine-tuning (SL/RL) is for habitual behavior — both change weights — but much human learning is more like editing your own notes ("when I see this kind of problem, try this approach"). He proposes models that **edit their own system prompts** to accumulate explicit, general problem-solving strategies, calling LLMs "the guy in Memento" who lack a scratchpad (source: 2025-05-11-Andrej Karpathy-We're missing (at least one) major parad.md). He was prompted by reading Claude's then-~17,000-word system prompt, which already encodes problem-solving recipes (e.g. count letters explicitly to solve "how many r's in strawberry") (source: 2025-05-11-Andrej Karpathy-We're missing (at least one) major parad.md). He notes such knowledge probably shouldn't be baked into weights immediately, nor written by hand by engineers — it should be learned as editable text, "like the LLM writing a book for itself on how to solve problems" (source: 2025-05-11-Andrej Karpathy-We're missing (at least one) major parad.md).

This is a **proposal/speculation as of May 2025**, not an established technique — flagged here so it isn't read as settled practice. It overlaps conceptually with GEPA's "evolve the text" view above and with [[agent-memory-and-knowledge]], [[rlhf-and-alignment]], and the self-improving-prompt idea on [[prompt-patterns-and-system-prompts]].

## Cost-side technique: prompt caching

Prompt caching is described as "one of the most effective and underutilized techniques for reducing LLM usage costs" (source: 2025-12-19-elvis-Brilliant post on prompt caching!.md). It's a structural prompting concern — stable, reusable prefixes (system prompts, long context, few-shot blocks) can be cached so repeated calls don't re-pay for them — which is why prompt *ordering* (put the static content first) interacts with cost. Detailed mechanics live on [[inference-optimization]]; the application-design implications on [[building-llm-applications]].

## Where to learn it (resource pointers)

Several bookmarks are pure pointers to free guides, useful as a reading list:
- The Prompt Report (academic survey) (source: 2024-06-14-Sophia Yang, Ph.D.-Great paper summarizing the prompt techn.md).
- Google's ~69-page prompt-engineering whitepaper (source: 2025-06-22-Nina-Google's 69-page whitepaper on Prompt En.md).
- A free comprehensive guide spanning basics through CoT, ReAct, and agent-building (source: 2025-08-01-Victor-This Free comprehensive guide will teach.md).
- A compilation of free OpenAI, Anthropic, and Google guides on prompt engineering, building agents, and AI integration (source: 2025-08-25-Rimsha Bhardwaj-$50,000 worth of AI training just became.md).

These are aggregated further on [[learning-resources]].

## Related pages

- [[chain-of-thought-prompting]]
- [[prompt-patterns-and-system-prompts]]
- [[context-engineering]]
- [[structured-outputs]]
- [[reasoning-models]]
- [[llm-agents]]
- [[tool-use-and-function-calling]]
- [[llm-evaluation]]
- [[building-llm-applications]]
- [[long-context-and-positional-encoding]]
- [[parameter-efficient-tuning]]
- [[inference-optimization]]
- [[agent-memory-and-knowledge]]
- [[learning-resources]]
