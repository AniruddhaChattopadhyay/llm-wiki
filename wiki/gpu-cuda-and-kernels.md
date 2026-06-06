---
# GPUs, CUDA & Kernels

**Summary**: How GPUs actually work (memory hierarchy, warps, tensor cores) and how people write fast kernels for them in CUDA, Triton, Mojo and DSLs like ThunderKittens — plus the learning resources, tooling, and hardware-economics debates around AI compute.

**Sources**: 2024-09-24-Elliot Arledge-httpst.coYRG9wYvvdD.md, 2025-03-23-FFmpeg-FFmpeg makes extensive use of hand-writt.md, 2025-05-23-Sasha Rush-Strong recommend for this book and the J.md, 2025-08-17-maharshi-this repo is a good place to start learn.md, 2025-08-18-Jacob Austin-Today we're putting out an update to the.md, 2025-08-18-Fang-Pen Lin-Just published my new article, Marketpl.md, 2025-08-29-Modular-Modular engineers are using Mojo with Nv.md, 2025-08-30-Aryan V S-friendship with triton and cute has ende.md, 2025-09-01-alex zhang-All the recordings for the @GPU_MODE x @.md, 2025-09-10-Elliot Arledge-DO NOT buy a gpu to write kernels. use @.md, 2025-09-14-Vivek Galatage-The CUDA C++ Programming Guide is excell.md, 2025-09-21-Vivek Galatage-📚 Programming Massively Parallel Proces.md, 2025-09-24-nathan chen-(16) triton kernels are a great way to.md, 2025-09-29-Aleksa Gordić (水平问题)-New in-depth blog post time Inside NVI.md, 2025-10-06-Elliot Arledge-80 min interview with Cerebras CEO @andr.md, 2025-10-09-sadernoheart-day 70100 of GPU Programming.md, 2025-10-11-Jerason Banes  Architect of Convirgance-It’s a bit easier to just explain how we.md, 2025-10-22-ℏεsam-this is crazy. an upcoming 1,000-page O'.md, 2025-10-23-Elana Simon-New blog post The bug that taught me mo.md, 2025-10-25-lucy 🐧-datapoint when i was helping @cis_femal.md, 2025-10-25-typedfemale-i keep seeing weird performative studyin.md, 2025-11-01-George Grigorev-Curious how frameworks like nanochat act.md, 2025-11-09-himanshu-nvidia has brought a cuda programming cl.md, 2025-12-01-Daniele Polencic — @danielepolencic@hachyderm.io-Your container does not have GPU drivers.md, 2025-12-02-Vivek Galatage-Accidentally landed on the GPU Puzzles b.md, 2025-12-05-Archie Sengupta-In this article, I have tried to cover t.md, 2025-12-07-Vikram-🚀 Want to become a CUDA ninja.md, 2025-12-17-Sebastian Aaltonen-My No Graphics API blog post is live!.md, 2025-12-20-Jeff Dean-Performance Hints.md, 2026-01-24-Nicholas Wilt-TensorCores broke the CUDA programming m.md, 2026-01-25-vik-strongly recommend following.md, 2026-03-02-Brian Roemmele-BOOM!.md, 2026-03-26-Andrew Feldman-What is disaggregated inference.md, 2026-03-30-Jędrzej Maczan-I built a tiny-vllm in C++ and CUDA.md, 2026-04-06-Jino Rohit-understanding the vllm v1 engine in deta.md, 2026-04-16-Vuk Rosić 武克-Triton GPU Programming From Scratch - Tu.md, 2026-04-18-Aadi Kulshrestha-I trained a 12M parameter LLM on my own.md, 2026-04-21-Reese Chong-I added KV caching and INT8 KV quantizat.md, 2026-04-25-Sigrid Jin 🌈🙏-i just spent yesterday deploying locally.md, 2026-05-07-Jino Rohit-eleutherAI has a performance reading gro.md, 2026-05-13-Tom Dörr-Learning guide for GPU performance engin.md, 2026-05-21-Hamza Elshafie-New in-depth blog post Dissecting Thun.md

**Last updated**: 2026-06-06

---

This page collects what the bookmarked threads teach about programming GPUs: the hardware mental model, the operation that dominates everything (matmul), the languages and DSLs people write kernels in, the hands-on projects, and the learning path. For where these kernels get used at serving time, see [[inference-optimization]]; for scaling across many GPUs, see [[distributed-training-and-systems]].

## Why this matters: matmul is the whole game

Matrix multiplication is "the single most important operation that transformers execute both during training and inference," and most of NVIDIA's compute is spent on it — so a 1% efficiency gain translates into massive aggregate savings (source: 2025-09-29-Aleksa Gordić (水平问题)-New in-depth blog post time Inside NVI.md). Modular frames its kernel series the same way: matmul (GEMM) is fundamental to LLMs, which is why beating cuBLAS on it is a meaningful milestone (source: 2025-08-29-Modular-Modular engineers are using Mojo with Nv.md). This is the operation behind the [[transformers-architecture]] and [[attention-mechanisms]] that everything else builds on.

## The GPU mental model: memory hierarchy and the roofline

The recurring theme across the deeper write-ups is that GPU performance is a memory-movement problem, not a raw-FLOPs problem. Aleksa Gordić's "Inside NVIDIA GPUs" (47 figures) builds mental models for the memory hierarchy — global memory (GMEM), shared memory (SMEM), and L1/L2 — and connects them to the CUDA programming model, the "speed of light" bound (ultimately limited by power), the roofline model, occupancy, instruction-level parallelism (ILP), and tile/wave quantization (source: 2025-09-29-Aleksa Gordić (水平问题)-New in-depth blog post time Inside NVI.md). Archie Sengupta's distributed-training overview lists the same primitives from a different angle: arithmetic intensity via shared-memory data reuse, tiling (blocking) to minimize HBM accesses, SRAM/shared memory as fast on-chip cache, SIMT execution, streaming multiprocessors and CUDA cores, and HBM bandwidth-vs-latency tradeoffs (source: 2025-12-05-Archie Sengupta-In this article, I have tried to cover t.md).

The CPU side of this story is useful background. The L1/L2/L3 cache hierarchy exists for physical reasons: memory and CPU once ran at the same speed, but you cannot keep distant DRAM in sync as clocks rise, so on-chip memory became L1; a larger-but-slower on-die tier became L2; and once CPUs went multi-core, a shared L3 was added as a staging buffer so cores stop fighting over main memory and don't have to round-trip through DRAM to share data (source: 2025-10-11-Jerason Banes  Architect of Convirgance-It’s a bit easier to just explain how we.md). The same data-locality intuitions carry over to GPUs.

## Writing fast kernels: techniques

The detailed kernel posts converge on a concrete toolkit:

- **Tiling and arithmetic intensity.** Square tiles are the right shape for high arithmetic intensity; the dot product can be viewed as a sum of partial outer products (source: 2025-09-29-Aleksa Gordić (水平问题)-New in-depth blog post time Inside NVI.md). Tiling minimizes round-trips to HBM (source: 2025-12-05-Archie Sengupta-In this article, I have tried to cover t.md).
- **Warp tiling.** Gordić calls warp tiling "near state-of-the-art assuming you can't use tensor cores, TMA, async mem instructions, and bf16" — i.e. the best you can do with only CUDA cores, registers, and shared memory (source: 2025-09-29-Aleksa Gordić (水平问题)-New in-depth blog post time Inside NVI.md).
- **Occupancy, coalescing, bank conflicts, warp divergence.** Chapter 8 of the CUDA C++ Programming Guide is recommended for exactly these: occupancy optimization, memory coalescing, shared-memory bank conflicts, and warp divergence (source: 2025-09-14-Vivek Galatage-The CUDA C++ Programming Guide is excell.md).
- **Reading PTX/SASS.** Steering the compiler matters — e.g. confirming a loop is unrolled or that vectorized loads (LDG.128) are emitted — and the compilers themselves contain inefficiencies (source: 2025-09-29-Aleksa Gordić (水平问题)-New in-depth blog post time Inside NVI.md).
- **Tensor-core layouts.** Practitioner detail from a 100-day challenge: column-major (`::col_major`) is the correct memory layout for the B fragment in WMMA GEMM, because it aligns data for tensor-core operations (source: 2025-10-09-sadernoheart-day 70100 of GPU Programming.md).
- **Fused kernels.** Fusing operations (e.g. fused LayerNorm, fused GELU) reduces memory round-trips (sources: 2025-12-05-Archie Sengupta-In this article, I have tried to cover t.md; 2026-04-18-Aadi Kulshrestha-I trained a 12M parameter LLM on my own.md). FlashAttention is the canonical I/O-aware fused kernel (source: 2025-12-05-Archie Sengupta-In this article, I have tried to cover t.md) — see [[attention-mechanisms]].

A widely-praised heuristic for learning these techniques is to **read real, high-performance kernel code** rather than scattered tutorials; one walkthrough dissects FLA's softmax-attention kernel in Triton on this basis (source: 2025-09-24-nathan chen-(16) triton kernels are a great way to.md). The same instinct shows up outside GPUs: FFmpeg teaches hand-written assembly because it gives 10–50x speedups (source: 2025-03-23-FFmpeg-FFmpeg makes extensive use of hand-writt.md), and Jeff Dean & Sanjay Ghemawat's publicly released "Performance Hints" document distills general performance-tuning principles (source: 2025-12-20-Jeff Dean-Performance Hints.md).

## Hopper, Blackwell, and the end of "free" performance portability

Newer NVIDIA architectures introduced features that materially change kernel writing. Gordić's post steps into Hopper (H100): TMA (Tensor Memory Accelerator), swizzling, tensor cores and the `wgmma` instruction, async load/store pipelines, scheduling like Hilbert curves, thread-block clusters with TMA multicast, and faster PTX barriers (source: 2025-09-29-Aleksa Gordić (水平问题)-New in-depth blog post time Inside NVI.md). Modular's series traces the matmul story "from Ampere to Blackwell" (source: 2025-08-29-Modular-Modular engineers are using Mojo with Nv.md).

There is a sharp, dated claim worth flagging: as of 2026-01-24, Nicholas Wilt (@CUDAHandbook) argues that **TensorCores broke the CUDA programming model's performance-portability guarantee** — historically a kernel written for an older GPU ran better on a newer one with little change, but now developers must rewrite kernels per generation, and the more rewriting required, the more the door opens to non-NVIDIA alternatives (source: 2026-01-24-Nicholas Wilt-TensorCores broke the CUDA programming m.md). This contextualizes both the per-generation churn above and the rise of higher-level DSLs below. Wilt is independently recommended as a high-signal, non-clickbait CUDA source (source: 2026-01-25-vik-strongly recommend following.md).

## Beyond raw CUDA: Triton, Mojo, and ThunderKittens

A clear trend over the archive is movement up the abstraction stack.

**Triton** (write CUDA-style kernels in Python) is presented as both powerful and learnable: a from-scratch tutorial covers `triton.jit`, memory layout and strides, program IDs as row IDs, `tl.load`, element-wise ops, kernel launching, and tiling with loop unrolling, pitched at making models train 2–10x faster (source: 2026-04-16-Vuk Rosić 武克-Triton GPU Programming From Scratch - Tu.md). Triton-puzzle repos are recommended as a 1–2 day on-ramp (source: 2025-08-17-maharshi-this repo is a good place to start learn.md). A teaching datapoint: motivated students starting from zero wrote all parts of a performant transformer forward pass in Triton by the end of a 5-day class (source: 2025-10-25-lucy 🐧-datapoint when i was helping @cis_femal.md).

**Mojo** (Modular) is positioned as the next step beyond Triton/CUTE. Modular engineers used Mojo on Blackwell to beat cuBLAS on matmul (source: 2025-08-29-Modular-Modular engineers are using Mojo with Nv.md), and an enthusiastic reader declared "friendship with triton and cute has ended... we're doing mojo now," pointing to a 4-line matmul (source: 2025-08-30-Aryan V S-friendship with triton and cute has ende.md). Treat "faster than cuBLAS" as a vendor benchmark claim, not an independent result.

**ThunderKittens (TK)** is a compact DSL for high-performance AI kernels. A bottom-up dissection covers its register/shared/tensor-memory tile abstractions, global layouts, warp/warpgroup compute, TMA, swizzling, Hopper WGMMA, Blackwell tcgen05, 2xSM MMA, Cluster Launch Control, and pipeline templates. As of 2026-05-21, a TK non-causal attention prefill kernel beat FlashAttention-2 by ~1.55x on average on an H100 PCIe and closely tracked FlashAttention-3 (FA3 only ~1.05–1.17x faster at longer sequences) (source: 2026-05-21-Hamza Elshafie-New in-depth blog post Dissecting Thun.md). This is an independent writeup, explicitly not affiliated with the TK authors.

Sebastian Aaltonen's "No Graphics API" post covers GPU programming approaches that bypass traditional graphics APIs (source: 2025-12-17-Sebastian Aaltonen-My No Graphics API blog post is live!.md).

## Hands-on, from-scratch projects

Several bookmarks are people building real systems to learn the stack — a useful pattern for [[ai-engineering-practices]]:

- A 12M-parameter LLM trained on a custom ML framework with a Rust backend and hand-written CUDA kernels (Flash Attention, fused LayerNorm, fused GELU) for ~3x throughput, plus a from-scratch BPE tokenizer and a TypeScript API with WebGPU fallback for non-NVIDIA devices, trained on 2 A100s via Modal credits (source: 2026-04-18-Aadi Kulshrestha-I trained a 12M parameter LLM on my own.md). See [[tokenization]].
- On that same framework, adding KV caching and INT8 KV quantization from scratch in Rust + CUDA gave a 35x end-to-end speedup (0.76 → 27.21 tok/s) on a 4-token prompt / 252 generated tokens; INT8 kept roughly the same speed as fp32 while cutting KV-cache memory 3.78x (4.5 MB → 1.19 MB) (source: 2026-04-21-Reese Chong-I added KV caching and INT8 KV quantizat.md). See [[quantization]] and [[inference-optimization]].
- A "tiny-vllm" in C++ and CUDA with paged attention and continuous batching, built for education, plus a free GitHub course on building your own vLLM (source: 2026-03-30-Jędrzej Maczan-I built a tiny-vllm in C++ and CUDA.md).
- Fang-Pen Lin's "Marketplace" experiment: efficient GPU training without backpropagation (source: 2025-08-18-Fang-Pen Lin-Just published my new article, Marketpl.md).
- Elana Simon's debugging story — a training-loss plateau that forced a deep dive into PyTorch optimizer states, memory layouts, and kernel dispatch (source: 2025-10-23-Elana Simon-New blog post The bug that taught me mo.md).
- George Grigorev's from-scratch parallelism post (async DDP, ZeRO-1/2, FSDP, tensor parallelism), relevant to [[distributed-training-and-systems]] (source: 2025-11-01-George Grigorev-Curious how frameworks like nanochat act.md).

## Serving systems on GPUs

Two threads dig into how production inference engines use the GPU. The vLLM v1 engine splits CPU-heavy work (tokenize, preprocess, detokenize, stream) and GPU work (the scheduler + forward-pass loop, "EngineCore") into two processes communicating over ZeroMQ, so CPU and GPU overlap instead of the GPU sitting idle during CPU work — the core win for smaller models where CPU overhead is the bottleneck. v1 also replaces v0's multi-component KV-cache allocator with a single O(1) block pool on a doubly-linked LRU free queue (lazy hash removal at eviction), enables prefix caching by default, deletes the swap queue (preempted requests just release blocks and often resume intact), and unifies prefill/decode into one "tokens computed vs total tokens" loop with chunked prefill always on (source: 2026-04-06-Jino Rohit-understanding the vllm v1 engine in deta.md). A separate hands-on report deploys DeepSeek-V4-Pro on a 24-GPU Blackwell B300 cluster with vLLM, with hard-won lessons about storage paths (source: 2026-04-25-Sigrid Jin 🌈🙏-i just spent yesterday deploying locally.md). These belong with [[inference-optimization]].

**Disaggregated inference** separates prefill (parallel, low memory-bandwidth) from decode (serial, memory-bandwidth-bound) onto specialized hardware. Andrew Feldman (Cerebras) explains the tradeoff: specialization raises throughput and cuts power, but locks in a fixed prefill:decode ratio at deployment time, so it pays off for hyperscalers with diverse fleets but is risky for enterprises/neoclouds on long depreciation schedules with unpredictable workloads; he expects it to add to, not replace, today's approach (source: 2026-03-26-Andrew Feldman-What is disaggregated inference.md). An 80-minute interview with Feldman covers AI-hardware topics more broadly (source: 2025-10-06-Elliot Arledge-80 min interview with Cerebras CEO @andr.md). See [[ai-labs-and-industry]].

## Where the GPU actually lives: containers and alternative silicon

A useful systems note: a container without GPU drivers can still let PyTorch use the host's GPU, via the NVIDIA container toolkit mechanism that injects the host driver into the container (source: 2025-12-01-Daniele Polencic — @danielepolencic@hachyderm.io-Your container does not have GPU drivers.md).

On non-NVIDIA silicon, treat one bookmark with heavy skepticism. A breathless March 2026 post claims a developer enabled full neural-network training with backpropagation directly on Apple's Neural Engine (ANE) — no CoreML/Metal/GPU — hitting 1.78 TFLOPS at 11.2% ANE utilization on an M4 and "6.6 TFLOPS/watt, 80x more efficient than an NVIDIA A100," concluding anyone with a Mac can now train models locally (source: 2026-03-02-Brian Roemmele-BOOM!.md). The numbers are self-reported, the per-watt comparison mixes a single transformer layer against full A100 workloads, and the "80x" and "train massive models locally" framing are promotional. Flag as unverified marketing rather than an established result.

## Learning resources and tooling

A practical, cost-saving tip recurs: **you don't need to own a GPU to write kernels** — use cloud notebooks like Modal instead of paying for hardware and 24/7 electricity (source: 2025-09-10-Elliot Arledge-DO NOT buy a gpu to write kernels. use @.md), and NVIDIA's from-scratch C++ CUDA class runs on a free Colab T4 (source: 2025-11-09-himanshu-nvidia has brought a cuda programming cl.md).

Recommended materials (a curated [[learning-resources]] set):

- *Programming Massively Parallel Processors* (PMPP) — "ages really well through paradigm shifts" (source: 2025-09-21-Vivek Galatage-📚 Programming Massively Parallel Proces.md).
- The CUDA C++ Programming Guide — Chapter 8 for performance, Section 4 for overlooked features (sources: 2025-09-14-Vivek Galatage-The CUDA C++ Programming Guide is excell.md; 2025-12-07-Vikram-🚀 Want to become a CUDA ninja.md).
- Modular's GPU Puzzles book — puzzle-driven, thread basics to advanced (source: 2025-12-02-Vivek Galatage-Accidentally landed on the GPU Puzzles b.md).
- The JAX TPU "scaling book," recommended even for PyTorch/GPU users for clean notation and mental models (source: 2025-05-23-Sasha Rush-Strong recommend for this book and the J.md); an Aug 2025 update adds GPU coverage — how GPUs work vs TPUs, how they're networked, and the effect on LLM training (source: 2025-08-18-Jacob Austin-Today we're putting out an update to the.md).
- GPU_MODE x Scale ML lecture recordings (~8 hours, quantization error bounds to warp schedulers) (source: 2025-09-01-alex zhang-All the recordings for the @GPU_MODE x @.md).
- A curated GPU performance-engineering learning guide (wafer-ai/gpu-perf-engineering-resources) (source: 2026-05-13-Tom Dörr-Learning guide for GPU performance engin.md) and EleutherAI's performance reading group (source: 2026-05-07-Jino Rohit-eleutherAI has a performance reading gro.md).
- An early CUDA programming course by Elliot Arledge, credited to contributors including Tri Dao and Chris Lattner (source: 2024-09-24-Elliot Arledge-httpst.coYRG9wYvvdD.md).
- The 1,000-page O'Reilly *AI Systems Performance Engineering* (by @cfregly), spanning GPU architecture, CUDA occupancy/warp efficiency/ILP, kernel arithmetic intensity, intra/inter-kernel pipelining, PyTorch/Triton/XLA backends, and disaggregated prefill/decode + KV-cache tuning (source: 2025-10-22-ℏεsam-this is crazy. an upcoming 1,000-page O'.md).

A note on the culture: there is pushback against "performative studying" content — if you have genuinely spent ~85 days on GPU programming, it should not take two days to write a vector-add in Triton (source: 2025-10-25-typedfemale-i keep seeing weird performative studyin.md), a counterpoint to the day-counting "day N/100" challenge format also seen in the archive (source: 2025-10-09-sadernoheart-day 70100 of GPU Programming.md).

## Related pages

- [[inference-optimization]]
- [[distributed-training-and-systems]]
- [[attention-mechanisms]]
- [[quantization]]
- [[transformers-architecture]]
- [[learning-resources]]
- [[ai-labs-and-industry]]
- [[developer-tools-and-languages]]
- [[ai-engineering-practices]]
