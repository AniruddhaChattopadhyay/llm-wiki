---
# Alternative Model Architectures

**Summary**: A survey of model designs beyond the vanilla dense Transformer — sparse Mixture-of-Experts (MoE), state-space / RNN-style models (Mamba, Test-Time Training), diffusion-based language models, and hybrid/neurosymbolic designs — drawn from X bookmarks spanning 2024-2026.

**Sources**: 2024-03-31-Victor M-🤩 Must read Mamba explained.md, 2025-04-08-Xiaolong Wang-Test-Time Training (TTT) is now on Video.md, 2025-11-27-Prime Intellect-Introducing INTELLECT-3 Scaling RL to a.md, 2025-12-02-stochasm-Details on the trinity architecture that.md, 2025-12-07-xjdr-# Why Training MoEs is So Hard.md, 2026-01-21-ℏεsam-this is MoE and expert parallelism expla.md, 2026-02-11-Z.ai-Introducing GLM-5 From Vibe Coding to A.md, 2026-02-24-Inception-Mercury 2 is live..md, 2026-03-15-Sebastian Raschka-I (finally) put together a new LLM Archi.md, 2026-04-17-Florian Brand-Mythos is a neurosymbolic RNN! 😳.md, 2026-05-25-Raytar-he tested 5760 architectures at Google f.md, 2026-07-08-Volodymyr Kuleshov 🇺🇦-New blog post How to Build a Diffusion Language Model..md

**Last updated**: 2026-08-30

---

This page covers what comes *after* (or alongside) the dense decoder-only [[transformers-architecture]]: sparse experts, recurrent and state-space models, and diffusion-based generation. A useful caveat frames the whole topic: Hyung Won Chung (OpenAI, formerly Google) reportedly tested 5760 neural architectures over a full year and found the original 2017 Transformer still won, arguing in an MIT talk that "99% of AI research is theater" (source: 2026-05-25-Raytar-he tested 5760 architectures at Google f.md). Note this is a secondhand promotional summary of a talk, not a primary source — treat the "5760" figure and the exact quote as unverified. The lesson nonetheless holds: most architectural novelty does not survive contact with scale, and the real frontier wins have come from *sparsity* (MoE) and *training recipes* layered on a Transformer backbone rather than from replacing the backbone. For a visual reference comparing how the major LLMs actually differ, Sebastian Raschka maintains an LLM Architecture Gallery collecting architecture figures from major papers in one place (source: 2026-03-15-Sebastian Raschka-I (finally) put together a new LLM Archi.md).

## Mixture-of-Experts (MoE)

MoE has become the dominant way to scale frontier models: total parameter count grows for capacity, but only a small subset of "expert" MLPs is active per token, decoupling model size from per-token inference cost. By 2026 the leading open and frontier models are predominantly sparse MoEs. Concrete examples in this archive:

- **INTELLECT-3** — a 100B+ parameter MoE from Prime Intellect, trained with RL on their end-to-end stack (environments, evals, RL frameworks, sandboxes), claiming state-of-the-art performance *for its size* on math, code, and reasoning (source: 2025-11-27-Prime Intellect-Introducing INTELLECT-3 Scaling RL to a.md). See [[reinforcement-learning-for-llms]] and [[reasoning-models]].
- **GLM-5** (Z.ai) — scaled from GLM-4.5's 355B params (32B active) to 744B params (40B active), with pre-training data growing from 23T to 28.5T tokens, built for long-horizon agentic engineering tasks (source: 2026-02-11-Z.ai-Introducing GLM-5 From Vibe Coding to A.md). The active/total ratio here (~5%) is illustrative of how sparse modern frontier MoEs are. See [[open-models]], [[frontier-models]], [[llm-agents]].

For an accessible primer, Hesam shares an 11-minute video explaining MoE and expert parallelism for those curious about AI infrastructure (source: 2026-01-21-ℏεsam-this is MoE and expert parallelism expla.md). Expert parallelism — sharding experts across GPUs — is the systems counterpart to MoE; see [[distributed-training-and-systems]] and [[inference-optimization]].

### Why MoEs are hard to train

The most detailed source here is xjdr's long-form post, which argues that training frontier-quality "smallish" MoEs (under ~20B total params) is hard for three reasons (source: 2025-12-07-xjdr-# Why Training MoEs is So Hard.md):

**1. FLOP efficiency.** Unlike dense models, where training dynamics are coupled and the model "learns despite your mistakes," DeepSeek-style ultra-sparse MoEs have *decoupled* dynamics — only some MLPs are active per token, and the active experts evolve over training (this is why multi-epoch training and data rephrasing work especially well for large MoEs). Ultra-sparse MoEs consume enormous HBM to hold all experts, requiring many GPUs that then sit idle; FSDP and standard sharding topologies are "a relic of dense training" and leave those FLOPs stranded, yielding single-digit MFU for most people. xjdr's fixes: a novel **expert-parallel dispatch / sharding topology** that keeps GPUs busy, plus **mixed-precision training** (source: 2025-12-07-xjdr-# Why Training MoEs is So Hard.md).

**2. Router stability.** Mixed precision (fp8, nvfp4) is appealing to reclaim stranded HBM but in practice uses *more* HBM during training (master weights/grads kept in higher precision, then quantized and cached), and lower precision destabilizes the router first. The DeepSeek-V3 report's elegant aux-loss-free setup relies on massive batch sizes to stabilize routers — a luxury unavailable on limited research hardware. xjdr found fp8/nvfp4 expert grads were too small to learn, causing router collapse and expert starvation. The working recipe: **muP embedding scaling (10.66) and logit scaling (0.125)** (borrowed from Character AI's int8 stability blog) to scale up the tiny grads so the router finally learns; then, because muP made the bf16 grad norm explode, **remove all grad clipping/scaling entirely** ("YOLO"); plus a single **bungee virtual scalar at the expert output pre-output-norm, initialized at 2.0**, which matched fp8/nvfp4 loss curves to the bf16 baseline (FP8–BF16 gap cut from ~0.8 to <0.1 at 3k steps). Routing stayed **aux-loss-free with token-choice routing** (source: 2025-12-07-xjdr-# Why Training MoEs is So Hard.md). See [[quantization]], [[pretraining]], and [[gpu-cuda-and-kernels]].

**3. Data quality.** xjdr found the OLMo-3 open data mixture "pretty dirty" out of the box, underperforming a FineWeb-Edu baseline, so he built a frontier-inspired data pipeline: heuristic pre-filters (language ID, length, MinHash dedup, n-gram repetition, perplexity outliers, toxicity), SeqIO-style deterministic resumable dynamic mixtures (e.g. 40% CC / 20% code), and **model-based quality scoring** following the Seed-Coder pattern — large oracle models (Kimi-K2, DeepSeek-V3.2, gpt-oss 120B; only the 120B-class kept) score data on 5 content dims and 4 code dims, distilled into a frozen gpt-oss 20B backbone with two cheap heads (a layer-18 Probe head and a layer-24 Judge head) using early-exit to save ~15% compute. Keep rates landed at ~30% (CC/internet) and ~50% (code/math/science) (source: 2025-12-07-xjdr-# Why Training MoEs is So Hard.md). See [[datasets-and-data-quality]], [[synthetic-data]], [[distillation]], and [[llm-evaluation]].

The payoff: meaningful MoE research on limited hardware — a 7B2A proxy on a single B200 GPU and a 16B4A on a single 8×B200 node, both at 30-40k tokens/sec/GPU, with predictable 1→8 GPU scaling. xjdr notes he tried Nemo, Megatron, and TorchTitan but found all three painful to set up and run stably, motivating a small nanochat-inspired research training library he plans to open-source (source: 2025-12-07-xjdr-# Why Training MoEs is So Hard.md). His pluggable attention architectures (MLA, SWA, NSA, KDA) connect to [[attention-mechanisms]]; the systems angle to [[distributed-training-and-systems]].

## State-space, RNN, and recurrent models

The main non-Transformer sequence-model lineage in this archive is the state-space / linear-recurrence family. As of 2024, **Mamba** was the headline alternative — a selective state-space model (SSM) promising linear-time sequence modeling versus attention's quadratic cost. The archive only points to a "Mamba explained" resource recommended as must-read, with no technical detail in the bookmark itself (source: 2024-03-31-Victor M-🤩 Must read Mamba explained.md), so treat Mamba's standing here as a 2024 snapshot — by 2026 the practical frontier remains Transformer/MoE-based, with SSM ideas more often appearing inside hybrid layers than as standalone architectures. See [[long-context-and-positional-encoding]] for why linear-time models matter.

A distinct recurrent idea is **Test-Time Training (TTT)**, applied to video generation by Xiaolong Wang's group. A TTT module is an RNN whose hidden state is itself a small ML model updated via gradient descent *at inference time*, giving an explicit, efficient memory mechanism. Combined with a Diffusion Transformer, it generated a full 1-minute Tom and Jerry cartoon from an unseen text script — notable because prior video models struggled past a few seconds (source: 2025-04-08-Xiaolong Wang-Test-Time Training (TTT) is now on Video.md). TTT blurs the line between architecture and inference-time learning; see [[reasoning-models]] (test-time compute), [[image-generation]], and [[multimodal-and-vision]].

## Diffusion language models

A newer non-autoregressive direction is the **diffusion LLM**, which refines tokens in parallel rather than generating them one at a time. **Mercury 2** (Inception) is marketed as the world's first *reasoning* diffusion LLM, claiming a 5x speed advantage over leading speed-optimized autoregressive models via parallel refinement, targeting low-latency production use (multi-step agents, voice AI, instant coding feedback) with "dramatically lower inference cost" (source: 2026-02-24-Inception-Mercury 2 is live..md). These are vendor claims; the 5x figure is unverified here. Volodymyr Kuleshov's Cornell-group post **How to Build a Diffusion Language Model** treats open diffusion LLMs as having gone from open problem to reality in about two years (citing Mercury, Gemma Diffusion, and Nemotron Diffusion) and walks through the research ingredients behind them: **masked diffusion** (MDLM); **iterative refinement** (UDLM, ReMDM); **variable-length generation** (block diffusion, encoder-decoder architectures); **controllable generation** (D-CFG, D-CBG); **fast samplers** (Duo); and **RL post-training** (d1, d2) — see [[reinforcement-learning-for-llms]] (source: 2026-07-08-Volodymyr Kuleshov 🇺🇦-New blog post How to Build a Diffusion Language Model..md). This contrasts sharply with the autoregressive assumption underlying every Transformer LLM elsewhere in this wiki — diffusion trades sequential generation for parallel denoising, a genuinely different decoding paradigm. See [[inference-optimization]], [[image-generation]] (where diffusion originated), [[reasoning-models]], and [[llm-agents]].

## Hybrid and neurosymbolic designs

Two sources hint at hybrid directions but contain little verifiable content:

- **Trinity architecture** — stochasm shares "details on the trinity architecture that we settled on" via several diagram images, with no textual explanation in the tweet body (source: 2025-12-02-stochasm-Details on the trinity architecture that.md). Content is in images only; the name suggests a three-component hybrid but specifics are unverified.
- **Mythos as a neurosymbolic RNN** — Florian Brand opens a thread claiming Mythos is "actually a neurosymbolic RNN," promising evidence, but the bookmarked tweet body contains none (source: 2026-04-17-Florian Brand-Mythos is a neurosymbolic RNN! 😳.md). The claim that a model marketed as a Transformer/LLM is secretly a neurosymbolic RNN is provocative but unsubstantiated in the captured text.

Both are flagged as needing verification; they are included for completeness, not as established facts.

## Bottom line (as of 2026-08-30)

The practical state of play: dense Transformers won the architecture bake-off, but *sparse MoE* on a Transformer backbone is the dominant frontier scaling strategy (INTELLECT-3, GLM-5), with the hard problems being FLOP efficiency, router stability under low precision, and data quality rather than the core block design (source: 2025-12-07-xjdr-# Why Training MoEs is So Hard.md). Genuinely non-Transformer paradigms — Mamba/SSMs (2024), TTT-RNN video (2025), diffusion LLMs (2026) — remain live but still a minority of deployed systems; the open diffusion stack is now concrete enough to document (masked diffusion, iterative refinement, block diffusion, controllable generation, fast samplers, RL post-training) rather than only vendor demos (sources: 2026-02-24-Inception-Mercury 2 is live..md; 2026-07-08-Volodymyr Kuleshov 🇺🇦-New blog post How to Build a Diffusion Language Model..md). The 2024 Mamba enthusiasm (source: 2024-03-31-Victor M-🤩 Must read Mamba explained.md) looks comparatively quiet two years on.

## Related pages

- [[transformers-architecture]]
- [[attention-mechanisms]]
- [[scaling-laws]]
- [[pretraining]]
- [[quantization]]
- [[distributed-training-and-systems]]
- [[inference-optimization]]
- [[reasoning-models]]
- [[reinforcement-learning-for-llms]]
- [[datasets-and-data-quality]]
- [[open-models]]
- [[frontier-models]]
- [[image-generation]]
- [[long-context-and-positional-encoding]]
