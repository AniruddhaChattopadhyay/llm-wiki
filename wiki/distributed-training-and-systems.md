---
# Distributed Training & ML Systems

**Summary**: How large neural networks are trained and served across many GPUs/accelerators — the parallelism strategies (DP/TP/PP/EP/FSDP), sharding and memory-saving techniques (ZeRO, gradient checkpointing, mixed precision), the interconnects and infra (NVLink, InfiniBand, Slurm, Kubernetes, containers), and the learning resources and engineering lore behind them.

**Sources**: 2025-05-23-Sasha Rush-Strong recommend for this book and the J.md, 2025-06-04-Quentin Anthony-Inspired by “minimal implementation“ pro.md, 2025-06-18-karan-day in ml grind 36.md, 2025-08-03-clem 🤗-Every tech company can and should train.md, 2025-08-04-Sachin-I couldn’t have said this better - Ever.md, 2025-08-18-Jacob Austin-Today we're putting out an update to the.md, 2025-08-30-Jannik-just added a new role - we're looking fo.md, 2025-09-01-Aleksa Gordić (水平问题)-New in-depth blog post - Inside vLLM A.md, 2025-10-05-Adithya S K-Write deep learning code on your laptop.md, 2025-10-22-ℏεsam-this is crazy. an upcoming 1,000-page O'.md, 2025-10-30-elie-Training LLMs end to end is hard. Very e.md, 2025-11-01-George Grigorev-Curious how frameworks like nanochat act.md, 2025-11-27-wh-Incredible release. It also comes with 1.md, 2025-12-01-Daniele Polencic — @danielepolencic@hachyderm.io-Your container does not have GPU drivers.md, 2025-12-05-Archie Sengupta-In this article, I have tried to cover t.md, 2025-12-05-Archie Sengupta-httpst.co8XsYw1krDt.md, 2025-12-07-xjdr-# Why Training MoEs is So Hard.md, 2026-01-21-ℏεsam-this is MoE and expert parallelism expla.md, 2026-03-02-Brian Roemmele-BOOM!.md, 2026-03-02-Raghu Kishore Vempati-I have taken one of the problems I used.md, 2026-03-18-Yuchen Jin-OpenAI just dropped a training challenge.md, 2026-04-06-Jino Rohit-understanding the vllm v1 engine in deta.md, 2026-04-13-Jaydev-I have been writing a small series on LL.md, 2026-04-27-Jahir Sheikh-As an AI Infrastructure Engineer..md, 2026-04-29-Rishabh Agarwal-I gave a talk at ICLR 2026 about how we.md, 2026-05-02-Matej Sirovatka-Looking for gems to readwatch, highly t.md, 2026-05-06-Gauri Gupta-Reposting my notes I published a while a.md, 2026-05-21-Jino Rohit-the jax scaling book is elite. i solved.md

**Last updated**: 2026-06-06

---

This page collects what the bookmarks say about training and serving large models across many accelerators: the parallelism dimensions, the memory and communication tricks that make them tractable, the physical infrastructure underneath, and the canonical resources for learning all of it. It is closely tied to [[gpu-cuda-and-kernels]] (the hardware/kernel layer below) and [[inference-optimization]] (serving, which shares the same parallelism vocabulary).

## The parallelism dimensions

The recurring framing across sources is "5D parallelism": data parallelism (DP), tensor parallelism (TP), pipeline parallelism (PP), expert parallelism (EP), and fully-sharded data parallelism (FSDP), plus ZeRO-style optimizer-state sharding (source: 2025-08-03-clem 🤗-Every tech company can and should train.md). The short definitions that emerge from the bookmarks:

- **Data parallelism (DP / DDP)** replicates the model on each device and splits the batch; gradients are synchronized across replicas, classically via a **ring AllReduce** algorithm (source: 2025-12-05-Archie Sengupta-In this article, I have tried to cover t.md). George Grigorev's "Introduction to Parallelism in PyTorch" implements **async DDP** from scratch (source: 2025-11-01-George Grigorev-Curious how frameworks like nanochat act.md).
- **Tensor parallelism (TP)** shards individual layers/matrices across devices so a single matmul is split across GPUs (sources: 2025-09-01-Aleksa Gordić (水平问题)-New in-depth blog post - Inside vLLM A.md; 2025-11-01-George Grigorev-Curious how frameworks like nanochat act.md).
- **Pipeline parallelism (PP)** splits the model by layer-depth across devices, streaming microbatches through the stages (source: 2025-09-01-Aleksa Gordić (水平问题)-New in-depth blog post - Inside vLLM A.md).
- **Expert parallelism (EP)** shards the experts of a Mixture-of-Experts model across devices (sources: 2025-08-03-clem 🤗-Every tech company can and should train.md; 2026-01-21-ℏεsam-this is MoE and expert parallelism expla.md). See the MoE section below.
- **FSDP / ZeRO** shard the optimizer states, gradients, and parameters themselves (the "zero redundancy optimizer" idea) so that no device holds a full copy, trading extra communication for drastically lower per-device memory (sources: 2025-12-05-Archie Sengupta-In this article, I have tried to cover t.md; 2025-11-01-George Grigorev-Curious how frameworks like nanochat act.md). Grigorev's post walks through ZeRO-1, ZeRO-2, and FSDP with from-scratch implementations and notes from real hardware runs (source: 2025-11-01-George Grigorev-Curious how frameworks like nanochat act.md).

The same TP/PP/SP (sequence parallelism) vocabulary is reused on the **inference** side to scale a model from a single GPU up to trillion-parameter multi-node setups (source: 2025-09-01-Aleksa Gordić (水平问题)-New in-depth blog post - Inside vLLM A.md). Jaydev's vLLM series frames distributed *inference* as DP / PP / TP plus expert parallelism and "mixed parallel setups" (source: 2026-04-13-Jaydev-I have been writing a small series on LL.md). The line between training and inference parallelism is mostly the same set of ideas applied to different workloads — both are covered here and in [[inference-optimization]].

## Memory and communication: the real constraints

The art of distributed training is fitting the model in memory and hiding communication behind computation. Archie Sengupta's distributed-GPU-training article enumerates the standard toolkit (source: 2025-12-05-Archie Sengupta-In this article, I have tried to cover t.md):

- **Mixed precision** training with BF16 for the forward/backward pass and FP32 *master weights* for stability (sources: 2025-12-05-Archie Sengupta-In this article, I have tried to cover t.md). See [[quantization]] for the precision-format details (FP8, NVFP4, etc.).
- **Gradient checkpointing** (a.k.a. activation recomputation) to trade compute for activation memory, and **gradient accumulation** to reach a larger effective batch size without more memory (source: 2025-12-05-Archie Sengupta-In this article, I have tried to cover t.md).
- **Overlapping communication with computation** to hide the cost of gradient syncs — the central performance lever, also called out as a "compute/communication tradeoff" in the Ultra-Scale Playbook (sources: 2025-12-05-Archie Sengupta-In this article, I have tried to cover t.md; 2025-08-03-clem 🤗-Every tech company can and should train.md).
- **Flash Attention** as a memory-I/O-optimized attention kernel, and **fused kernels / tiling / arithmetic intensity** as ways to minimize slow HBM round-trips (sources: 2025-08-03-clem 🤗-Every tech company can and should train.md; 2025-12-05-Archie Sengupta-In this article, I have tried to cover t.md). These cross over heavily into [[gpu-cuda-and-kernels]] and [[attention-mechanisms]].

Sengupta's second bookmark is just a bare URL plus a diagram pointing at the same article, with no extra commentary (source: 2025-12-05-Archie Sengupta-httpst.co8XsYw1krDt.md).

## Interconnects and the physical cluster

Parallelism is bottlenecked by how GPUs talk to each other. The bookmarks distinguish **NVLink** (fast intra-node GPU-to-GPU links) from **InfiniBand** (the inter-node fabric) (source: 2025-12-05-Archie Sengupta-In this article, I have tried to cover t.md). Jacob Austin's JAX TPU book, originally TPU-focused, added a GPU chapter explaining how GPUs work versus TPUs, how they are networked, and how that networking shapes LLM training (source: 2025-08-18-Jacob Austin-Today we're putting out an update to the.md).

On the orchestration side, the job description for "cracked GPU infrastructure engineers" names the real-world stack: **Slurm, Kubernetes, InfiniBand**, plus strong Python/Linux (source: 2025-08-30-Jannik-just added a new role - we're looking fo.md). Quentin Anthony's **nanoMPI** brings the "minimal implementation" ethos (à la Karpathy's nanoGPT) to HPC, providing a clear, simple, easy-to-install MPI library — MPI being the message-passing substrate beneath much multi-node training (source: 2025-06-04-Quentin Anthony-Inspired by “minimal implementation“ pro.md).

### Containers and GPUs

A surprisingly subtle infra point: a container can use the host's GPU even though it has **no GPU drivers installed inside it**. The NVIDIA container toolkit mounts the host's driver libraries and device files into the container at runtime, so PyTorch inside the container talks to the host driver (source: 2025-12-01-Daniele Polencic — @danielepolencic@hachyderm.io-Your container does not have GPU drivers.md). This driver/runtime separation is exactly what makes the failure mode in Raghu Vempati's interview question possible: when `containerd` is SIGKILL'd, inference pods keep serving GPU traffic (the processes are still alive at the kernel level and still hold GPU memory), but after a `containerd` restart the runtime loses track of those containers — pods hang in Terminating, new pods fail GPU allocation intermittently, and only a node reboot clears the state (source: 2026-03-02-Raghu Kishore Vempati-I have taken one of the problems I used.md). The lesson: container *runtime* state, kernel *process* lifecycle, and GPU *resource* accounting are three separate layers that can desync. This kind of debugging is core to the [[ai-engineering-practices]] and [[career-and-interviews]] knowledge an infra engineer needs.

## Why training MoEs is hard

The most detailed source on this page is xjdr's "Why Training MoEs is So Hard," written from building a small research training library for Mixture-of-Experts models (source: 2025-12-07-xjdr-# Why Training MoEs is So Hard.md). He reduces the difficulty to three problems:

1. **FLOP efficiency.** DeepSeek-style ultra-sparse MoEs *decouple* training dynamics — only a fraction of MLPs are active per token, and the active experts evolve over training. Experts consume huge HBM (so you need many GPUs), but FSDP and other sharding topologies are "a relic of dense training" and leave GPUs stranded, giving most people **single-digit MFU** on ultra-sparse MoE training. xjdr's fix is a **novel expert-parallel dispatch / sharding topology** that keeps GPUs busy (source: 2025-12-07-xjdr-# Why Training MoEs is So Hard.md).
2. **Router stability.** Mixed-precision experts (FP8, NVFP4) save HBM at inference but actually *cost* more HBM in training (you keep FP32 master weights and grads, then quantize). Worse, low-precision expert grads were too small for routers to learn, causing router collapse and expert starvation. DeepSeek-V3's elegant **aux-loss-free** routing relies on **massive batch sizes** to stabilize routers — a luxury unavailable on small research hardware. xjdr's interventions: **muP embedding scaling (10.66) and logit scaling (0.125)** to amplify the tiny FP8/NVFP4 grads so routers finally learn; then, because that blew up the BF16 grad norm, **removing all gradient clipping**; and a **single "bungee virtual scalar" (init 2.0) before the output norm** to match BF16 dynamics — which cut the FP8-vs-BF16 loss gap from ~0.8 to <0.1 at 3k steps (source: 2025-12-07-xjdr-# Why Training MoEs is So Hard.md). He keeps **aux-loss-free, token-choice routing** throughout.
3. **Data quality.** Even open mixtures like OLMo-3 were "pretty dirty" out of the box. He built a frontier-style pipeline: heuristic pre-filters (language ID, length, MinHash dedup, n-gram repetition, perplexity outliers, toxicity), SeqIO-style deterministic resumable mixtures, and **model-based quality scoring** following the Seed-Coder pattern — large oracle models (he kept 120B-class: Kimi-K2, DeepSeek-V3.2, gpt-oss 120B) generate labels, distilled into cheap heads on a frozen gpt-oss-20B backbone (a Probe head at layer 18 for early exit, a Judge head at layer 24 for nuance). Keep rates landed around 30% for web/CC and 50% for code/math/science (source: 2025-12-07-xjdr-# Why Training MoEs is So Hard.md). This connects to [[datasets-and-data-quality]], [[synthetic-data]], and [[distillation]].

The payoff: meaningful MoE research on limited hardware — a 7B-total/2B-active proxy on a single B200, a 16B/4A on a single 8×B200 node, both at 30-40k tokens/sec/GPU, with **predictable 1→8 GPU scaling** so small-proxy results transfer to larger runs (source: 2025-12-07-xjdr-# Why Training MoEs is So Hard.md). For a gentler 11-minute intro to MoE and expert parallelism, Hesam points to a video aimed at AI-infra newcomers (source: 2026-01-21-ℏεsam-this is MoE and expert parallelism expla.md). MoE architecture itself lives in [[model-architectures]].

## Serving systems: vLLM internals

Several bookmarks dissect vLLM, treated as the de-facto industry standard for serving (source: 2026-04-06-Jino Rohit-understanding the vllm v1 engine in deta.md). Aleksa Gordić's "Inside vLLM" covers paged attention, continuous batching, chunked prefill, prefix caching, grammar-constrained (FSM) guided decoding, speculative decoding, disaggregated prefill/decode (P/D), TP/PP/SP scaling, and how to *measure* an inference system — latency (TTFT, ITL, E2E, TPOT), throughput, and the GPU roofline model (source: 2025-09-01-Aleksa Gordić (水平问题)-New in-depth blog post - Inside vLLM A.md).

Jino Rohit's breakdown of the **vLLM v1 engine** explains the key architectural changes versus v0 (source: 2026-04-06-Jino Rohit-understanding the vllm v1 engine in deta.md):

- **CPU/GPU process split.** v0 did everything (receive, tokenize, schedule, forward pass, detokenize) sequentially in one process, so the GPU sat idle during CPU work — a real bottleneck for smaller models. v1 splits into an API process (CPU-heavy work) and an **EngineCore** process (schedule + run the GPU loop) communicating over **ZeroMQ**, so CPU and GPU work overlap — the core v1 win (source: 2026-04-06-Jino Rohit-understanding the vllm v1 engine in deta.md).
- **O(1) KV-cache block pool.** v0 had two allocators plus an evictor (overhead proportional to cache size). v1 pre-allocates all blocks into a doubly-linked **LRU free queue** — allocate = pop head, release = push tail, constant time regardless of cache size, with lazy eviction of prefix-cache hash mappings (source: 2026-04-06-Jino Rohit-understanding the vllm v1 engine in deta.md).
- **Prefix caching on by default.** Because cache management overhead is now ~zero, v1 always enables prefix caching; in v0 a 0%-hit-rate workload was actually faster with it off (source: 2026-04-06-Jino Rohit-understanding the vllm v1 engine in deta.md).
- **Swap queue removed.** v0 copied preempted KV cache GPU→CPU (expensive); v1 just releases blocks back to the free queue, and on rescheduling the blocks are often still physically intact via the prefix cache, making preemption/resumption nearly free (source: 2026-04-06-Jino Rohit-understanding the vllm v1 engine in deta.md).
- **Unified prefill/decode scheduling.** v1 drops the prefill-vs-decode distinction, representing every request as "tokens computed so far vs total needed" and closing the gap each step up to a token budget — which is why **chunked prefill is always on** (source: 2026-04-06-Jino Rohit-understanding the vllm v1 engine in deta.md).

These serving details (paged attention, KV cache, speculative decoding, disaggregated P/D, quantization) are expanded in [[inference-optimization]] and [[quantization]]; KV-cache and prefix-caching tie into [[long-context-and-positional-encoding]].

## The canonical learning resources

A clear "must-read" canon recurs across many bookmarks:

- **JAX/TPU "Scaling Book"** (`jax-ml/scaling-book` on GitHub). Sasha Rush strongly recommends it even for PyTorch/GPU users for its clean notation and mental models on sharding and distributed training (source: 2025-05-23-Sasha Rush-Strong recommend for this book and the J.md). The book was later updated to cover GPUs, not just TPUs (source: 2025-08-18-Jacob Austin-Today we're putting out an update to the.md). Jino Rohit calls it "elite" and notes you can do its problems while skipping the JAX-specific parts (source: 2026-05-21-Jino Rohit-the jax scaling book is elite. i solved.md), and Matej Sirovatka uses it as the reference quality bar when asking for more advanced ML-perf material (source: 2026-05-02-Matej Sirovatka-Looking for gems to readwatch, highly t.md).
- **Hugging Face Ultra-Scale Playbook** — ~200 pages on 5D parallelism, ZeRO, Flash Attention, and compute/communication tradeoffs, grounded in **4,000+ scaling experiments**, released alongside Clement Delangue's argument that every tech company can and should train its own model ("AI is no more than software 2.0") (source: 2025-08-03-clem 🤗-Every tech company can and should train.md). Sachin echoes both the argument and the recommendation, calling it incredible for ML research engineers learning training (source: 2025-08-04-Sachin-I couldn’t have said this better - Ever.md).
- **Hugging Face Smol Training Playbook** — 200+ pages covering the *full* pipeline: pre-training, post-training, and infra, with "what worked, what didn't, and how to make it run reliably" from production experience (source: 2025-10-30-elie-Training LLMs end to end is hard. Very e.md). Complements [[pretraining]] and [[fine-tuning]].
- **"AI Systems Performance Engineering"** (O'Reilly, by Chris Fregly) — billed as the longest O'Reilly book ever (~1,000 pages), spanning OS/Docker/Kubernetes tuning, distributed networking, GPU storage I/O, CUDA/occupancy/warp efficiency, Triton/XLA backends, PyTorch scaling, multi-node inference parallelism and routing, and disaggregated prefill/decode + KV-cache tuning (source: 2025-10-22-ℏεsam-this is crazy. an upcoming 1,000-page O'.md).

Lighter-weight learning signals also appear: a study log mentioning "blogs on distributed deep learning" alongside the Illustrated Transformer and a char-RNN (source: 2025-06-18-karan-day in ml grind 36.md), and interview-prep notes for top labs (OpenAI, Anthropic, DeepMind, World Labs) on "core large-scale ML design and optimization for efficient training and inference" (source: 2025-05-06... see 2026-05-06-Gauri Gupta-Reposting my notes I published a while a.md). These overlap with [[learning-resources]] and [[career-and-interviews]].

## The AI-infrastructure-engineer skill set

Two bookmarks give explicit checklists of what production teams expect. Jahir Sheikh lists: GPU/VRAM fundamentals, quantization & batching, vLLM / TensorRT-LLM, KV caching, speculative decoding & token throughput, **distributed training basics (DDP/FSDP/DeepSpeed)**, model serving & autoscaling, vector-DB retrieval pipelines, prompt caching & cost optimization, and LLM observability (source: 2026-04-27-Jahir Sheikh-As an AI Infrastructure Engineer..md). This spans this page plus [[quantization]], [[inference-optimization]], [[vector-search]], and [[llm-observability]]. The Jannik infra-engineer role narrows the *cluster* half to Slurm/k8s/InfiniBand + Python/Linux (source: 2025-08-30-Jannik-just added a new role - we're looking fo.md).

## Lowering the barrier to entry

Two bookmarks push training/serving toward "anyone can do it":

- **Serverless GPU.** Adithya S K's blog/tutorial shows training, fine-tuning, and deploying LLMs/VLMs on GPUs at scale via **Modal**, without managing infra — explicitly framed as a do-it-yourself version of Thinking Machines' "Thinker" laptop-to-GPU experience (source: 2025-10-05-Adithya S K-Write deep learning code on your laptop.md).
- **On-device training (treat with skepticism).** A March 2026 bookmark claims a developer enabled full backprop training directly on Apple's **Neural Engine (ANE)** without CoreML/Metal/GPU — one transformer layer (dim=768, seq=512) at 9.3 ms/step, **1.78 TFLOPS** at only 11.2% ANE utilization on an M4, and **6.6 TFLOPS/watt — claimed 80× better efficiency than an A100** (source: 2026-03-02-Brian Roemmele-BOOM!.md). The same post pivots into heavy "Zero-Human Company" hype ("100x more income for the owner," "training costs plummeting toward pennies"). **Flag as unverified and likely overstated as of 2026-06-06:** it is a single-layer demo, not full-model training; the efficiency comparison is apples-to-oranges (an idle co-processor doing one tiny layer vs. a datacenter GPU under load); and the source's framing is promotional. Useful as a directional signal that on-device training is being explored, not as an established result.

## Frontier-scale signals (2026)

Recent bookmarks show the field pushing on extreme scale and on rigorous small-scale competition simultaneously:

- **Open infra disclosure is becoming a norm.** INTELLECT-3's release shipped with 13 pages of infrastructure details, noted approvingly (source: 2025-11-27-wh-Incredible release. It also comes with 1.md). This trend connects to [[open-models]] and [[ai-labs-and-industry]].
- **Scaling RL on 1T+ parameter models.** Rishabh Agarwal's ICLR 2026 talk covers scaling reinforcement learning on frontier LLMs with 1T+ parameters, using experimental data from the Periodic physical lab (source: 2026-04-29-Rishabh Agarwal-I gave a talk at ICLR 2026 about how we.md). RL-specific training is detailed in [[reinforcement-learning-for-llms]]; as xjdr notes, "more and more flops go to RL and inference," which is reshaping what training infra optimizes for (source: 2025-12-07-xjdr-# Why Training MoEs is So Hard.md).
- **Speedrun-style efficiency challenges.** OpenAI's "Parameter Golf" challenge — train a sub-16MB LM in 10 minutes on 8×H100s to minimize held-out FineWeb loss, framed as a NanoGPT Speedrun with $1M in sponsored compute — turns small-scale training efficiency into a competitive sport (source: 2026-03-18-Yuchen Jin-OpenAI just dropped a training challenge.md). See [[pretraining]] and [[scaling-laws]].

## Related pages

- [[gpu-cuda-and-kernels]]
- [[inference-optimization]]
- [[quantization]]
- [[model-architectures]]
- [[reinforcement-learning-for-llms]]
- [[pretraining]]
- [[datasets-and-data-quality]]
- [[scaling-laws]]
- [[learning-resources]]
- [[career-and-interviews]]
- [[ai-engineering-practices]]
- [[attention-mechanisms]]
- [[long-context-and-positional-encoding]]
