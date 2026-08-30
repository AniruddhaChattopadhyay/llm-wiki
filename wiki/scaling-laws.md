---
# Scaling Laws

**Summary**: How model capability scales with compute, data, and parameters — and the practical bottlenecks (chips, capital, parallelism) that govern whether you can actually buy that scale. Covers the predictability of scaling, the four-bottlenecks framework, and how scaling has extended from pretraining into RL.

**Sources**: 2025-08-03-clem 🤗-Every tech company can and should train.md, 2026-04-04-Anjney Midha-Stanford  @CS153Systems, Week 1 (Full Le.md, 2025-10-20-Chanwoo Park-httpshowtoscalenn.github.io.md, 2026-04-29-Rishabh Agarwal-I gave a talk at ICLR 2026 about how we.md, 2026-06-26-Lilian Weng-A super long overdue (3+ years) post on.md

**Last updated**: 2026-06-15

---

Scaling laws are the empirical observation that model loss (and downstream capability) improves predictably as you increase compute, training data, and parameter count. The bookmarks assigned here say less about the *equations* (the Kaplan/Chinchilla curves themselves) and more about two things the field cared about in 2025-2026: **why scaling is predictable enough to bet billions on**, and **what physically limits your ability to scale**.

## Scaling is predictable — and that predictability is the whole game

The Stanford CS153 Systems Week 1 lecture frames the central claim: scaling behavior is *predictable*, which is precisely why frontier labs justify enormous capital expenditure (source: 2026-04-04-Anjney Midha-Stanford  @CS153Systems, Week 1 (Full Le.md). If you can extrapolate a loss curve from small runs to large ones, you can de-risk a multi-billion-dollar training run before you commit to it. The lecture's outline explicitly calls out "Scaling Predictability Explained" alongside "Empirical Proof Matters" — the point being that scaling laws are an empirical, measured phenomenon, not a theoretical guarantee (source: 2026-04-04-Anjney Midha-Stanford  @CS153Systems, Week 1 (Full Le.md).

The practical payoff of that predictability is **compute allocation**. Lilian Weng's long-form post frames scaling laws as a way to reason about the optimal split of a fixed compute budget between data and model size *before* committing to a large run, when compute is expensive (source: 2026-06-26-Lilian Weng-A super long overdue (3+ years) post on.md). It covers what scaling laws predict, how compute-optimal allocation works, **why Kaplan et al. and Chinchilla disagree** (the two canonical papers reach different token-to-parameter conclusions), and how data limits plus curve-fitting details make extrapolation tricky (source: 2026-06-26-Lilian Weng-A super long overdue (3+ years) post on.md). This is the first source assigned here that engages the Kaplan/Chinchilla curves directly rather than the surrounding economics.

A related distinction from the lecture is **verifiable vs. fuzzy progress**: domains where progress can be cleanly measured (e.g., math, code) scale differently and more reliably than "fuzzy" domains where the reward signal is ambiguous (source: 2026-04-04-Anjney Midha-Stanford  @CS153Systems, Week 1 (Full Le.md). This connects directly to the rise of [[reinforcement-learning-for-llms]] and [[reasoning-models]], where verifiable rewards are what make further scaling tractable.

## The four-bottlenecks framework: compute is not yet a commodity

The lecture's headline argument is that **compute isn't a commodity yet** — you cannot simply buy arbitrary amounts of it at a market price like electricity (source: 2026-04-04-Anjney Midha-Stanford  @CS153Systems, Week 1 (Full Le.md). The supporting points:

- **CapEx explosion in big tech** — the largest companies are pouring capital into data centers and chips, which signals that scale is gated by money and supply, not just algorithmic ideas (source: 2026-04-04-Anjney Midha-Stanford  @CS153Systems, Week 1 (Full Le.md).
- **Chips aren't commodities / chip scarcity** — accelerators remain scarce and differentiated, so access to compute is itself a competitive moat (source: 2026-04-04-Anjney Midha-Stanford  @CS153Systems, Week 1 (Full Le.md). This is the hardware-supply side of scaling that connects to [[gpu-cuda-and-kernels]].
- **Cloud costs are shifting** — the economics of renting vs. owning compute are in flux (source: 2026-04-04-Anjney Midha-Stanford  @CS153Systems, Week 1 (Full Le.md).
- A **four-bottlenecks framework** organizes these constraints (the lecture names the framework but the bookmark only lists the timestamp, not the four items themselves) (source: 2026-04-04-Anjney Midha-Stanford  @CS153Systems, Week 1 (Full Le.md). The conclusion the lecture builds to is "compute scarcity" — that the binding constraint on scaling, as of April 2026, is the physical and economic supply of compute rather than knowing *how* to scale (source: 2026-04-04-Anjney Midha-Stanford  @CS153Systems, Week 1 (Full Le.md). For the industry context around this CapEx and chip-supply story, see [[ai-labs-and-industry]] and [[industry-commentary]].

Note: this bookmark exists twice in the archive under near-identical filenames (one with a double space), both pointing to the same CS153 Week 1 tweet by Anjney Midha — it is a single source, not two independent confirmations.

## Turning scaling laws into a training run: the systems side

Knowing the curve is one thing; actually utilizing thousands of accelerators efficiently is another. Hugging Face's **Ultra-Scale Playbook** (announced August 2025) is a ~200-page free guide explicitly built to democratize this, with the thesis that "every tech company can and should train their own DeepSeek R1, Llama, or GPT-5, just like every tech company writes their own code" — framing model training as Software 2.0 (source: 2025-08-03-clem 🤗-Every tech company can and should train.md). It covers the techniques that make large-scale training feasible:

- **5D parallelism** — DP (data), TP (tensor), PP (pipeline), EP (expert), and FSDP/fully-sharded (source: 2025-08-03-clem 🤗-Every tech company can and should train.md).
- **ZeRO** memory sharding (source: 2025-08-03-clem 🤗-Every tech company can and should train.md).
- **Flash Attention** (source: 2025-08-03-clem 🤗-Every tech company can and should train.md) — see [[attention-mechanisms]].
- **Compute/communication overlap and bottlenecks** (source: 2025-08-03-clem 🤗-Every tech company can and should train.md).

Crucially, the playbook is grounded in **4,000+ scaling experiments**, reinforcing the "empirical proof matters" theme above (source: 2025-08-03-clem 🤗-Every tech company can and should train.md). These are the engineering primitives of [[distributed-training-and-systems]] and [[pretraining]]; the playbook is also a notable [[learning-resources]] entry.

A complementary practitioner resource is **howtoscalenn.github.io**, a blog post on real-world experience scaling neural networks, recommended by Chanwoo Park as a source of new research ideas — useful for learning the craft of scaling from someone with deep hands-on domain experience (source: 2025-10-20-Chanwoo Park-httpshowtoscalenn.github.io.md).

## Scaling has moved beyond pretraining: RL on frontier models

The frontier of scaling has shifted. Where 2020-2023 scaling laws were about pretraining loss, by 2026 a major thrust is **scaling reinforcement learning** on already-large base models. Rishabh Agarwal's ICLR 2026 talk describes scaling RL on frontier LLMs with **1T+ parameters**, using experimental data from a physical lab (Periodic) (source: 2026-04-29-Rishabh Agarwal-I gave a talk at ICLR 2026 about how we.md). This signals that scaling is no longer purely about pretraining compute — the RL post-training stage is now itself a regime large enough to have its own scaling dynamics, and it leans on the "verifiable progress" idea from CS153 (a physical lab gives clean, verifiable reward signals). See [[reinforcement-learning-for-llms]] and [[reasoning-models]] for the post-training scaling story.

## What's likely outdated / what to watch

- The CS153 claim that **"compute isn't a commodity yet"** is explicitly time-stamped ("yet") and is a moving target. As of 2026-04-04 the lecture argues compute remains scarce and differentiated (source: 2026-04-04-Anjney Midha-Stanford  @CS153Systems, Week 1 (Full Le.md); whether that still holds depends on chip supply and CapEx trends that change quarter to quarter. Treat the scarcity conclusion as a snapshot, not a permanent law.
- Specific model references age fast: the August 2025 Ultra-Scale framing of "GPT-5 / DeepSeek R1 / Llama" as the targets to replicate (source: 2025-08-03-clem 🤗-Every tech company can and should train.md) is anchored to mid-2025 frontier releases; the relevant frontier models will have moved on. See [[frontier-models]] and [[open-models]] for current releases.
- Lilian Weng's post addresses the **Kaplan vs. Chinchilla** disagreement directly (source: 2026-06-26-Lilian Weng-A super long overdue (3+ years) post on.md), but the bookmark does not quote the specific compute-optimal token-to-parameter ratio or the original Kaplan scaling exponents. Claims about specific numerical exponents still need a primary source and should be marked as needing verification until the underlying post is captured.

## Related pages

- [[pretraining]]
- [[distributed-training-and-systems]]
- [[reinforcement-learning-for-llms]]
- [[reasoning-models]]
- [[gpu-cuda-and-kernels]]
- [[ai-labs-and-industry]]
- [[frontier-models]]
- [[attention-mechanisms]]
- [[learning-resources]]
- [[industry-commentary]]
---
