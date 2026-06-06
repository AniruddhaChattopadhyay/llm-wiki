---
# Frontier Model Releases

**Summary**: A running chronicle of frontier and near-frontier model launches from 2024-2026 — Claude, GPT, Gemini, Kimi, GLM, DeepSeek, Llama-adjacent open models, and novel architectures like diffusion LLMs — with notes on capabilities, scale, and how the competitive picture shifted over time.

**Sources**: 2024-06-19-François Chollet-This a great video if you need a primer.md, 2024-06-26-Jack Morris-recently read one of the most interestin.md, 2024-06-26-Maxim AI-Since Anthropic released Claude 3.5, the.md, 2025-03-07-Bilawal Sidhu-New 42 min deep dive Using Claude, Gemi.md, 2025-09-07-Simon Willison-I wrote about how shockingly effective G.md, 2025-09-08-Pramod Goyal-The greatest document of all time about.md, 2025-09-28-Julian Schrittwieser-As a researcher at a frontier lab I'm of.md, 2025-09-29-himanshu-&gt; Claude Sonnet 4.5.md, 2025-07-13-Wu Haoning-I joined Kimi the same day R1 released..md, 2025-07-13-熊师傅 weight decay 了吗-some of my own thoughts and opinions beh.md, 2025-08-26-Eugene Yan-lol I guess I have to send an image. get.md, 2025-10-24-Harveen Singh Chadha-Yes, even with long articles kimi is ext.md, 2025-11-27-Prime Intellect-Introducing INTELLECT-3 Scaling RL to a.md, 2025-11-27-wh-Incredible release. It also comes with 1.md, 2026-02-06-Kimi Product-One prompt = A publication-ready researc.md, 2026-02-11-Z.ai-Introducing GLM-5 From Vibe Coding to A.md, 2026-02-13-MiniMax (official)-httpst.coBm4U8qEp82.md, 2026-02-19-Alex Wa-new blog! What methodologies do labs use.md, 2026-02-21-Yacine Mahdid-okay this is an awesome distillation of.md, 2026-02-24-Inception-Mercury 2 is live..md, 2026-03-16-elie-7 hours (yes, this is real) of interview.md, 2026-03-28-Philipp Schmid-Task for the next 2h hours, read.md, 2026-04-21-Google Gemma-What does it take to run 3, 5, or even 1.md, 2026-05-22-Raytar-I was definitely the first prompt engin.md, 2026-06-02-Thariq-been asking others at Anthropic how they.md, 2026-03-15-Rohit-Anthropic locked this behind a partner p.md

**Last updated**: 2026-06-06

---

This page tracks notable model launches in roughly chronological order. The field moves fast: a model that defined the frontier in one quarter is mid-tier two quarters later. Treat all "state of the art" claims as time-stamped, and assume any specific model named below has been superseded by the time you read this.

## The Claude / GPT / Gemini rivalry (2024-2025)

The modern frontier race crystallized around mid-2024 with Anthropic's Claude 3.5 Sonnet. Its release triggered a sustained "GPT-4o this, Claude 3.5 Sonnet that" debate over which model was actually better (source: 2024-06-26-Maxim AI-Since Anthropic released Claude 3.5, the.md). Maxim AI ran the two head-to-head on internal benchmarks rather than trusting vibes — an early instance of the now-standard practice of bring-your-own [[llm-evaluation]] when public leaderboards conflict (source: 2024-06-26-Maxim AI-Since Anthropic released Claude 3.5, the.md).

By early 2025, the practical workflow was no longer "pick one model" but "route across several." Bilawal Sidhu's 42-minute deep dive used **Claude 3.7**, **Gemini** (via Google AI Studio), and **Grok 3** together — Claude for 3D-city vibe coding and shot-list editing, Gemini/AI Studio for multimodal video annotation and take selection, Grok 3 for thumbnails and outlines (source: 2025-03-07-Bilawal Sidhu-New 42 min deep dive Using Claude, Gemi.md). The takeaway: models had specialized enough that combining them beat any single one, a pattern that overlaps with [[multimodal-and-vision]] and [[ai-coding-tools]].

Claude's everyday utility kept expanding into multimodal territory — by August 2025 it was good enough at OCR that practitioners reached for it to transcribe images directly (source: 2025-08-26-Eugene Yan-lol I guess I have to send an image. get.md).

**Claude Sonnet 4.5** landed on 2025-09-29, alongside Thinking Machines' "LoRA Without Regrets" blog the same day — a release cadence dense enough that observers called it "what a timeline to live in" (source: 2025-09-29-himanshu-&gt; Claude Sonnet 4.5.md). The LoRA work is covered under [[parameter-efficient-tuning]]. Note the supersession: the Claude 3.5 Sonnet of mid-2024 (source: 2024-06-26-Maxim AI-Since Anthropic released Claude 3.5, the.md) and the Claude 3.7 of March 2025 (source: 2025-03-07-Bilawal Sidhu-New 42 min deep dive Using Claude, Gemi.md) were both eclipsed by the 4.x line within roughly a year — a useful reminder of how quickly version numbers in these bookmarks go stale.

### GPT-5 and tool-augmented search

**GPT-5 Thinking** shipped by September 2025. Simon Willison documented that its most striking capability was not raw reasoning but how effectively it drove its Bing-backed search tool — chaining queries and synthesizing results well enough that he nicknamed it his "Research Goblin," illustrated with 8 real examples (source: 2025-09-07-Simon Willison-I wrote about how shockingly effective G.md). This is a concrete data point for [[tool-use-and-function-calling]] and [[reasoning-models]]: by late 2025, the frontier story was increasingly about models that act (search, call tools, run multi-step) rather than models that merely answer.

## The Chinese open-weight surge: DeepSeek, Kimi, GLM, MiniMax

A defining 2025 storyline was Chinese labs reaching frontier or near-frontier quality and releasing **open weights**, putting pressure on closed US labs. See [[open-models]] for the broader open-weight thread.

**DeepSeek R1** (released early 2025) was a watershed; its release date became a personal landmark for people in the ecosystem ("I joined Kimi the same day R1 released") (source: 2025-07-13-Wu Haoning-I joined Kimi the same day R1 released..md). R1's reasoning-model approach is treated in [[reasoning-models]] and [[reinforcement-learning-for-llms]].

**Kimi (Moonshot AI)** emerged as a strong contender. The **K2** model shipped mid-2025, with insiders publishing candid "thoughts and opinions behind k2" rather than just a sterile model card (source: 2025-07-13-熊师傅 weight decay 了吗-some of my own thoughts and opinions beh.md). Kimi's standout practical strength was long-context coherence: it held the thread across a 3,400-word machine-learning article without "losing the plot" (source: 2025-10-24-Harveen Singh Chadha-Yes, even with long articles kimi is ext.md) — relevant to [[long-context-and-positional-encoding]]. By early 2026 Kimi was positioned as an end-to-end document generator: one prompt producing a publication-ready research paper with LaTeX formulas, academic charts, and a downloadable Word file (source: 2026-02-06-Kimi Product-One prompt = A publication-ready researc.md). The lineage continued into **Kimi K2.5**, whose technical report was on practitioners' must-read lists in March 2026 (source: 2026-03-28-Philipp Schmid-Task for the next 2h hours, read.md).

**Z.ai's GLM-5** (2026-02-11) is one of the most concretely documented releases in this archive. Pitched "from vibe coding to agentic engineering" for long-horizon agentic tasks, it scaled from GLM-4.5's 355B params (32B active) to **744B params (40B active)** as a mixture-of-experts model, with pre-training data growing from 23T to 28.5T tokens (source: 2026-02-11-Z.ai-Introducing GLM-5 From Vibe Coding to A.md). It shipped with open weights, an OpenRouter listing (formerly "Pony Alpha"), and a coding plan — the now-typical multi-channel launch. The MoE-with-few-active-params pattern (744B total, 40B active) is the dominant frontier architecture by 2026; see [[model-architectures]], [[scaling-laws]], and [[inference-optimization]].

**MiniMax** also remained in the mix in early 2026, though the bookmarked announcement is a bare link with no description (source: 2026-02-13-MiniMax (official)-httpst.coBm4U8qEp82.md).

## RL-trained and decentralized models: INTELLECT-3

**Prime Intellect's INTELLECT-3** (2025-11-27) is notable both as a model and as a methodology statement. It is a **100B+ MoE** trained with reinforcement learning on Prime Intellect's own end-to-end stack — environments, evals, RL frameworks, and sandboxes — claiming state-of-the-art performance for its size on math, code, and reasoning (source: 2025-11-27-Prime Intellect-Introducing INTELLECT-3 Scaling RL to a.md). The pitch was explicitly self-referential: it was built with "the same tools we put in your hands," signaling a reproducible, RL-centric training pipeline rather than a one-off (source: 2025-11-27-Prime Intellect-Introducing INTELLECT-3 Scaling RL to a.md). The release came with 13 pages of infrastructure detail, which the community singled out as the valuable part (source: 2025-11-27-wh-Incredible release. It also comes with 1.md). See [[reinforcement-learning-for-llms]] and [[distributed-training-and-systems]].

## Architecture frontier: diffusion LLMs

Not all 2026 frontier progress was bigger transformers. **Inception's Mercury 2** (2026-02-24) claims to be the world's first **reasoning diffusion LLM** — generating text by parallel refinement instead of sequential autoregressive token prediction, which it says yields roughly **5x speedup** over leading speed-optimized autoregressive models, plus more controllability and lower inference cost (source: 2026-02-24-Inception-Mercury 2 is live..md). It targets latency-sensitive production: multi-step agents, voice AI, and instant coding feedback (source: 2026-02-24-Inception-Mercury 2 is live..md). This is the clearest archive evidence that the autoregressive transformer is not the only viable frontier substrate — see [[model-architectures]], [[image-generation]] (where diffusion originated), and [[inference-optimization]]. Treat the "5x" and "world's first" claims as vendor benchmarks pending independent verification.

## Local-runnable frontier-quality: Gemma 4

The frontier is also coming down to laptops. Google's **Gemma 4** open models include a **26B A4B** MoE variant that runs 10+ concurrent requests on a single MacBook Pro M4 Max at ~18 tokens/sec per request, demonstrated via an open-sourced multi-instance demo (source: 2026-04-21-Google Gemma-What does it take to run 3, 5, or even 1.md). This sits at the intersection of [[open-models]], [[quantization]], and [[inference-optimization]] — by 2026, "small" open models were capable enough that local, concurrent serving became a normal deployment story.

## How frontier models are actually built (meta-resources)

Several bookmarks are not launches but high-quality syntheses of *how* frontier models get trained — useful for understanding the releases above.

- A senior Google director's comprehensive LLM document covers architecture, pre-training, reasoning, and RL (source: 2025-09-08-Pramod Goyal-The greatest document of all time about.md). Feeds [[transformers-architecture]], [[pretraining]], and [[reasoning-models]].
- Alex Wa's blog distills **7 open-weight model reports** from frontier labs — architecture, training stability, optimizer choices, data curation, pre/mid/post-training, RL, and safety behaviors (source: 2026-02-19-Alex Wa-new blog! What methodologies do labs use.md), independently endorsed as "an awesome distillation of the state of open frontier models" (source: 2026-02-21-Yacine Mahdid-okay this is an awesome distillation of.md). See [[datasets-and-data-quality]] and [[rlhf-and-alignment]].
- A frontier-lab researcher's argument that public discussion *underestimates* AI progress, with a 1-2 year outlook (source: 2025-09-28-Julian Schrittwieser-As a researcher at a frontier lab I'm of.md) — relevant to [[industry-commentary]] and [[scaling-laws]].
- Saining Xie (chief scientist, AMI Labs, working on world models with Yann LeCun) gave a 7-hour interview, signaling that **world models** are a parallel frontier direction beyond text LLMs (source: 2026-03-16-elie-7 hours (yes, this is real) of interview.md).

### Where capabilities still fall short

A grounding counterpoint: teaching a model a genuinely unseen language is still hard. The Kalamang study (an oral language with ~100 speakers and a single textbook, zero internet data) found that in-context **prompting beat fine-tuning** and that larger models with longer context helped most — but humans still won the task (source: 2024-06-26-Jack Morris-recently read one of the most interestin.md). This connects to [[long-context-and-positional-encoding]], [[fine-tuning]], and the generality debate framed by ARC-AGI (source: 2024-06-19-François Chollet-This a great video if you need a primer.md). As of mid-2024 this was a frontier limitation; whether the 2026 long-context, MoE-scale models close the gap is not established in these sources, so treat the human-still-wins claim as potentially outdated.

## Beyond benchmarks: model character and internals

By 2026, frontier differentiation increasingly included *personality and behavior*, not just benchmark scores. Anthropic's first prompt engineer Alex Albert explained that Claude's character is trained "from the inside" — a deeper trained characteristic, not merely a system prompt as commonly assumed (source: 2026-05-22-Raytar-I was definitely the first prompt engin.md). This nuance matters for [[prompt-patterns-and-system-prompts]] and [[rlhf-and-alignment]]. Internally, Anthropic staff describe their own habits for keeping up with Claude's evolving behavior (source: 2026-06-02-Thariq-been asking others at Anthropic how they.md), and at least one Anthropic partner-program feature was reverse-engineered and re-released for free (source: 2026-03-15-Rohit-Anthropic locked this behind a partner p.md) — the specific feature is not named in the bookmark, so this is unconfirmed.

## Related pages

- [[open-models]]
- [[reasoning-models]]
- [[reinforcement-learning-for-llms]]
- [[model-architectures]]
- [[scaling-laws]]
- [[long-context-and-positional-encoding]]
- [[ai-labs-and-industry]]
- [[multimodal-and-vision]]
- [[tool-use-and-function-calling]]
- [[inference-optimization]]
- [[llm-evaluation]]
- [[rlhf-and-alignment]]
- [[industry-commentary]]
