---
# Reasoning Models & Test-Time Compute

**Summary**: How o1/o3/R1-style reasoning models work — spending extra compute at inference to "think" via long chain-of-thought, the RL recipes (GRPO and its successors) that train them, and the open problems in exploration, KV-cache management, and serving. Traces the arc from o1's 2024 debut to the 2026 era of "Reasoning Language Models" (RLMs) treated as general agentic engines.

**Sources**: 2024-10-12-Garry Tan-One of the craziest O1 YC hackathon entr.md, 2024-10-13-Vivek Aithal-This was us haha. @ppsreejith_ @arpit_ta.md, 2025-03-26-Sean Welleck-Lecture 18 Advanced Inference Strategie.md, 2025-04-04-chansung-Let's understand GRPO w the web page bu.md, 2025-08-25-Towaki Takikawa  瀧川永遠希-Great slides on verifiers for reasoning.md, 2025-08-28-arya ☁️-wrote a short blogpost on what I think a.md, 2025-08-29-Guohao Li 🐫-Sir, we built this. A RL environment for.md, 2025-09-07-Simon Willison-I wrote about how shockingly effective G.md, 2025-09-09-机器之心 JIQIZHIXIN-Antonio Gulli, a Google Distinguished En.md, 2025-10-01-Jubayer Ibn Hamid-Exploration is fundamental to RL. Yet po.md, 2025-10-02-Ziniu Li-🚀 Excited to share our work at Bytedanc.md, 2025-10-24-Bojan Jakimovski-Tiny Reasoning Language Model (trlm-135).md, 2025-11-28-will brown-prime intellect interview question supp.md, 2026-01-12-Karan Dalal-LLM memory is considered one of the hard.md, 2026-03-14-Andreas Kirsch-Every single time 😅.md, 2026-04-18-Sam Hogan-RLMs pretty much solved context btw.md, 2026-04-21-spacy-very cool writeup on applying RLM and DS.md, 2026-04-22-Michael Y. Li-Can a language model learn, end-to-end,.md, 2026-04-23-Aksel-This is crazy. ml-intern just passed the.md, 2026-04-23-Carlos Miguel Patiño-ml-intern wouldn't be a proper HF intern.md, 2026-07-18-Sebastian Raschka-How can an LLM switch between low-, medium-, and high-effort reasoning And how does an LLM learn to reason mor.md

**Last updated**: 2026-08-30

---

Reasoning models are LLMs that spend extra compute *at inference time* — generating a long internal chain-of-thought before answering — and are trained (typically with reinforcement learning) to make that thinking productive. This page covers the test-time-compute paradigm, the RL recipes behind it, and the practical lessons people have collected from training and serving these models. For the prompting-level techniques that preceded trained reasoning, see [[chain-of-thought-prompting]]; for the broader RL machinery, see [[reinforcement-learning-for-llms]].

## The o1 moment (late 2024)

The modern reasoning era opens with OpenAI's **o1**, released in fall 2024. Its arrival was visible immediately at hackathons: a YC hackathon entry built on o1 generated a Jupyter notebook of runnable examples for an ML paper, tailored to the reader's personal understanding level (source: 2024-10-12-Garry Tan-One of the craziest O1 YC hackathon entr.md). The builders behind it (the "karpathy-fy" project) explained that the input was a PapersWithCode link plus the user's proficiency, and the output was a tailored 5-lesson executable notebook in the style of Karpathy/labml — and crucially noted **"this is a task none of the previous models could do, and o1 was really good at"** (source: 2024-10-13-Vivek Aithal-This was us haha. @ppsreejith_ @arpit_ta.md). That line captures the o1 step-change: tasks requiring sustained multi-step planning, not just one-shot generation, suddenly became feasible. (Note: o1 was soon superseded by o3 and by open reasoning models like DeepSeek-R1 in 2025; these specific 2024 demos are early-era artifacts.)

## Test-time compute: spend more thinking, get better answers

The core idea is an **inference scaling law**: accuracy rises as you let the model generate or sample more at test time. Sean Welleck's CMU Advanced NLP Lecture 18 lays out the landscape of inference strategies — parallel sampling, tree search, and refinement, alongside long chain-of-thought and inference scaling laws (source: 2025-03-26-Sean Welleck-Lecture 18 Advanced Inference Strategie.md). These are the building blocks of test-time compute and overlap heavily with [[inference-optimization]]. Sebastian Raschka has an article on a related serving/training question: how an LLM switches among **low-, medium-, and high-effort reasoning** at inference, and how it learns to reason more or less during training (source: 2026-07-18-Sebastian Raschka-How can an LLM switch between low-, medium-, and high-effort reasoning And how does an LLM learn to reason mor.md).

A concrete, well-documented instance of the test-time-compute recipe comes from the **HuggingFace internship take-home**, which asks candidates to replicate a DeepMind paper baseline on test-time compute scaling. An AI agent ("ml-intern") solved it: it read the paper, dug into Appendix E, and picked the right scoring strategy — **last-step PRM (process reward model) prediction, not min/product aggregation**, a choice the author stresses "matters a lot." It then ran 16 solutions per problem through a reward model, grouped them by final answer, summed scores, and picked the winner, going from **45% to 65% accuracy (+20pp over greedy), beating both majority vote and standard Best-of-N** (source: 2026-04-23-Aksel-This is crazy. ml-intern just passed the.md; 2026-04-23-Carlos Miguel Patiño-ml-intern wouldn't be a proper HF intern.md). This is a clean illustration of the verifier-guided search family of test-time compute: sample many candidates, then use a learned verifier to select. (It is also a notable [[coding-agents]] / [[llm-agents]] milestone — the agent disclosed Claude as co-author and cited a HuggingFace staffer's code snippet.)

The role of **verifiers** is central to this paradigm — they are what turn "sample more" into "answer better." A slide deck on verifiers for reasoning LLMs collects the relevant approaches (source: 2025-08-25-Towaki Takikawa  瀧川永遠希-Great slides on verifiers for reasoning.md). See also [[llm-evaluation]] for how reward models and verifiers are themselves assessed.

## Training reasoning with RL: GRPO and its discontents

The dominant training algorithm for open reasoning models is **GRPO (Group Relative Policy Optimization)**, the RL method introduced in the DeepSeek Math paper and popularized by DeepSeek-R1 (source: 2025-04-04-chansung-Let's understand GRPO w the web page bu.md). GRPO samples a *group* of generations per prompt and uses their relative rewards (rather than a separate value/critic network) to compute advantages. The full mechanics live on [[reinforcement-learning-for-llms]]; this section focuses on what practitioners report when applying it to reasoning.

The biggest recurring problem is **wasted gradient signal from uniform rollout allocation**. Because GRPO's advantage is relative within a group, prompts where every sample succeeds (easy tasks) or every sample fails (hard tasks) produce *zero gradient* — the group has no variance to learn from (source: 2025-10-02-Ziniu Li-🚀 Excited to share our work at Bytedanc.md). A practitioner blog post independently documents limitations discovered while RL-finetuning for reasoning tasks (source: 2025-08-28-arya ☁️-wrote a short blogpost on what I think a.md). Several 2025 papers attack this:

- **Knapsack RL** (Bytedance Seed) reframes exploration as a knapsack budget-allocation problem: instead of giving every prompt the same number of rollouts, allocate rollouts where they yield non-zero gradients. Reported results: +20–40% more non-zero gradients, up to 93 rollouts on the hardest tasks without extra compute, +2–4 average points (+9 peak) on math benchmarks, and roughly 2× cheaper than uniform allocation (source: 2025-10-02-Ziniu Li-🚀 Excited to share our work at Bytedanc.md).
- **Set-RL / exploration over sets** (Stanford) targets a related failure: policy-gradient methods collapse into narrow, easily-exploited behaviors, giving poor generalization and limited test-time-scaling gains. The fix is to train a policy over *sets* of generations to induce broader exploration (source: 2025-10-01-Jubayer Ibn Hamid-Exploration is fundamental to RL. Yet po.md).

These all converge on the same diagnosis — **exploration is the bottleneck in RL for reasoning** — and differ mainly in how they allocate the exploration budget.

### The Qwen caveat (a benchmarking warning)

A widely-felt methodological caution: impressive reasoning results from "super simple methods" disproportionately use **Qwen as the base model**, raising the worry that gains reflect Qwen's already-strong pretraining rather than the new method (source: 2026-03-14-Andreas Kirsch-Every single time 😅.md). The healthy practice the same note praises is reporting results across multiple base families — e.g., also on Llama 3.1 and OLMo 3. Treat single-base-model reasoning claims with skepticism; this connects to [[llm-evaluation]] and [[research-reading]].

## Reasoning data and environments

RL needs problems to practice on. **Reasoning Gym / "RL environment for learning reasoning at scale"** (Guohao Li et al.) assembled 8,729 questions across 12 domains — math, code, chemistry, logic, and more — by extracting seed data from textbooks and code libraries (sympy, networkX, Gurobi, rdkit, prolog). The key trick is **programmatic synthesis with built-in verification**: because problems are generated by code (e.g., from a math-programming or chemistry library), the correct answer is computable, giving a strong, cheap reward signal — and countless fresh data points so the agent can practice long-CoT reasoning indefinitely (source: 2025-08-29-Guohao Li 🐫-Sir, we built this. A RL environment for.md). This is the [[synthetic-data]] flywheel applied to reasoning; the verifiability of code-generated problems is precisely what makes it work.

## Small reasoning models and distillation

Reasoning is not exclusive to frontier-scale models. **trlm-135** is a tiny 135M-parameter model trained to reason step-by-step; the author's full technical report shares lessons from a weekend experiment that went viral (source: 2025-10-24-Bojan Jakimovski-Tiny Reasoning Language Model (trlm-135).md). Tiny reasoners are usually bootstrapped by distilling chains-of-thought from larger models (see [[distillation]]), and they make the reasoning paradigm cheap enough to study on a laptop — though a 135M model's actual reasoning competence is necessarily limited.

## Test-time training and learned memory management

A more radical interpretation of "test-time compute" is to keep *training the weights* at inference time rather than just sampling more. **End-to-End Test-Time Training (TTT-E2E)** (Karan Dalal et al., with NVIDIA, Astera Institute, Stanford AI Lab) argues that LLM memory needs no new architecture: since next-token prediction is already an effective compressor, the missing piece is to **continue training the model at test time, using the context as training data** (source: 2026-01-12-Karan Dalal-LLM memory is considered one of the hard.md). This frames memory as a learning problem rather than a retrieval problem — contrast with the retrieval-based view in [[agent-memory-and-knowledge]] and [[retrieval-augmented-generation]]. See [[long-context-and-positional-encoding]] for the context-length angle these methods are competing with.

A related end-to-end idea targets the **KV cache** directly. **Neural Garbage Collection (NGC)** (Michael Y. Li, Jubayer Ibn Hamid, Emily Fox, Noah Goodman) trains a model to *jointly reason and manage its own KV cache* — deciding what to keep or discard — using RL with **outcome-based task reward alone**: no SFT, no proxy objectives, no natural-language summarization step. The motivating thesis is deep learning's central lesson, that capability emerges from end-to-end optimization rather than hand-designed heuristics, applied to the heuristics we currently use for cache eviction (source: 2026-04-22-Michael Y. Li-Can a language model learn, end-to-end,.md). NGC sits at the intersection of reasoning RL and [[inference-optimization]].

## RLMs as general engines (2026)

By 2026 the framing shifts from "reasoning model" to **RLM (Reasoning Language Model)** treated as a general agentic harness. Two strong-but-contested claims from this period:

- **"RLMs pretty much solved context"** — you can feed tens of millions of tokens into a good RLM harness "and it just works" (source: 2026-04-18-Sam Hogan-RLMs pretty much solved context btw.md). This is an enthusiastic hot take, not a measured result; it sits in tension with the careful KV-cache and test-time-training work above (TTT-E2E and NGC, which exist precisely *because* naive long context is expensive/lossy). Flagged as opinion, likely overstated as of 2026-06-06.
- RLMs are being combined with structured-prompting frameworks like **DSPy** and extended to multi-modal data, which one reader found genuinely thought-provoking (source: 2026-04-21-spacy-very cool writeup on applying RLM and DS.md). See [[prompting-techniques]] and [[multimodal-and-vision]].

The earlier (Sept 2025) data point in the same lineage is **GPT-5 Thinking**, OpenAI's reasoning model, which Simon Willison found "shockingly effective" at agentic tool use — specifically its Bing-backed web search, which he nicknamed his "Research Goblin," illustrated with 8 real examples (source: 2025-09-07-Simon Willison-I wrote about how shockingly effective G.md). This marks the transition of reasoning models from "answer a math problem" to "drive a search/tool loop autonomously" — see [[tool-use-and-function-calling]], [[agentic-workflows]], and [[frontier-models]].

## Serving reasoning models: a subtle failure mode

Reasoning quality depends on serving choices, not just the model. A Prime Intellect interview question makes the point: suppose a model normally performs *better* with more reasoning, but in a particular serving configuration performance gets *worse* as reasoning length increases — what serving choices were likely made? (source: 2025-11-28-will brown-prime intellect interview question supp.md). The intended answer points at degradations that worsen with sequence length: aggressive quantization, KV-cache compression/eviction, sliding-window or truncated attention, or sampling settings that compound error over long generations — i.e., choices that are fine for short outputs but corrupt long chains-of-thought. This is a direct reminder that [[quantization]], [[attention-mechanisms]], and [[inference-optimization]] decisions can silently undermine a reasoning model's main advantage.

## Reference

For a single comprehensive write-up, Google Distinguished Engineer Antonio Gulli released a book, **"Reasoning Engines"** (on Google Docs), described as covering essentially everything about LLMs and reasoning models (source: 2025-09-09-机器之心 JIQIZHIXIN-Antonio Gulli, a Google Distinguished En.md). See [[learning-resources]] for more.

## Related pages

- [[chain-of-thought-prompting]]
- [[reinforcement-learning-for-llms]]
- [[inference-optimization]]
- [[synthetic-data]]
- [[distillation]]
- [[agent-memory-and-knowledge]]
- [[long-context-and-positional-encoding]]
- [[llm-agents]]
- [[llm-evaluation]]
- [[frontier-models]]
- [[tool-use-and-function-calling]]
- [[quantization]]
