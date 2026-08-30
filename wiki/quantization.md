---
# Quantization

**Summary**: How LLM weights and activations are stored at lower numerical precision (INT8, 4-bit, FP8/NVFP4) to shrink models and speed up inference, covering formats (GGUF, AWQ, GPTQ, EXL2), the bitsandbytes/llama.cpp tooling ecosystem, KV-cache compression, and quantization-aware training.

**Sources**: 2025-05-09-pdawg-Here you go —.md, 2025-06-18-Saurabh Kumar-A very good starter on weight quantizati.md, 2025-06-18-neural nets.-what are some good resources for quantiz.md, 2025-07-06-pdawg-Some very interesting blogs I read past.md, 2026-02-21-Wildminder-llmfit. Useful tool that probes hardware.md, 2026-03-07-AVB-This is a very high signal article right.md, 2026-03-25-Google Research-Introducing TurboQuant Our new compress.md, 2026-03-25-ngrok-Quantization can make an LLM 4x smaller.md, 2026-04-07-surya-wrote an article breaking down the math.md, 2026-04-09-Ben Dicken-Finally read through @samwhoo's blog o.md, 2026-04-13-Jaydev-I have been writing a small series on LL.md, 2026-04-21-Caleb Eom-Inference is hard...md, 2026-04-21-Reese Chong-I added KV caching and INT8 KV quantizat.md, 2026-05-10-Michael Guo-If you understand these terms in the art.md, 2026-05-14-Chao Ma-Efficient AI Lecture 13 LLM Deployment.md, 2026-05-20-Jino Rohit-very cool read for llm quantization http.md, 2026-06-27-Arkadii-Three main ways to do FP8 in LLM pretrai.md

**Last updated**: 2026-06-15

---

## What quantization is and why it matters

Quantization stores a model's numbers at lower numerical precision than the full FP32/FP16 they were trained in. The headline payoff is roughly the same across sources: a typical 4-bit scheme makes an LLM about **4x smaller and 2x faster, with barely any quality loss** (source: 2026-03-25-ngrok-Quantization can make an LLM 4x smaller.md). The pitch is aimed at developers, not mathematicians — Sam Who's interactive essay explains it "from first principles" for coders (source: 2026-03-25-ngrok-Quantization can make an LLM 4x smaller.md), and Ben Dicken endorses the same blog as a deep-dive that goes past the surface-level understanding most people stop at (source: 2026-04-09-Ben Dicken-Finally read through @samwhoo's blog o.md).

The deeper systems framing is that quantization is fundamentally about **memory movement, not FLOPs**. MIT's Efficient AI Lecture 13 groups AWQ, vLLM, and FlashAttention under one principle — "efficient LLM serving = reduce memory movement while preserving quality" — noting that LLM deployment is "memory hierarchy + kernels + scheduling," not just fewer FLOPs (source: 2026-05-14-Chao Ma-Efficient AI Lecture 13 LLM Deployment.md). This ties quantization tightly to [[inference-optimization]] and [[gpu-cuda-and-kernels]]: smaller weights mean less data shuttled from HBM, which is where most of the latency lives.

Demand for this knowledge is steady. Practitioners ask for resources — "what are some good resources for quantization? (papers especially)" (source: 2025-06-18-neural nets.-what are some good resources for quantiz.md) — and understanding the core terminology is treated as a rite of passage for running local models: knowing the terms in a local-LLM primer puts you "already halfway into local LLMs" (source: 2026-05-10-Michael Guo-If you understand these terms in the art.md).

## Weight quantization vs activation-aware methods

The simplest target is the **weights**: store each weight matrix at lower precision. A "very good starter on weight quantization" is recommended as an entry point (source: 2025-06-18-Saurabh Kumar-A very good starter on weight quantizati.md), and the canonical learning path bundles an "Intro to quantization + LLM.int8()" alongside 4-bit GPTQ tutorials (source: 2025-05-09-pdawg-Here you go —.md). LLM.int8() is the INT8 weight scheme popularized through the bitsandbytes library.

A refinement is **activation-aware** quantization. AWQ (Activation-aware Weight Quantization) is INT4 weight quantization that uses activation statistics to decide which weights matter, so accuracy is preserved better than naive rounding (source: 2026-05-14-Chao Ma-Efficient AI Lecture 13 LLM Deployment.md). GPTQ is the other widely-cited 4-bit method, with AutoGPTQ as the practical tooling (source: 2025-05-09-pdawg-Here you go —.md). For background on why low precision works at all, see [[deep-learning-fundamentals]] and [[math-foundations]].

## Quantization formats: GGUF, AWQ, GPTQ, EXL2, FP8, NVFP4

By 2026 the format landscape has fragmented, and a single inference walkthrough enumerates the main ones in order: **Standard, GGUF, AWQ, EXL2, and FP8/NVFP4** (source: 2026-04-21-Caleb Eom-Inference is hard...md). Quick orientation:

- **GGUF** — the file format used by llama.cpp; the standard way to quantize and ship models for local CPU/GPU inference (sources: 2025-05-09-pdawg-Here you go —.md; 2026-04-21-Caleb Eom-Inference is hard...md). The same source also covers `mmap` loading and artifact handling, which is how llama.cpp loads these files without copying them fully into RAM.
- **AWQ** — INT4, activation-aware (sources: 2026-04-21-Caleb Eom-Inference is hard...md; 2026-05-14-Chao Ma-Efficient AI Lecture 13 LLM Deployment.md).
- **GPTQ / AutoGPTQ** — 4-bit post-training quantization (source: 2025-05-09-pdawg-Here you go —.md).
- **EXL2** — the ExLlama format, mixed-precision quantization for fast GPU inference (source: 2026-04-21-Caleb Eom-Inference is hard...md).
- **FP8 and NVFP4** — newer floating-point low-precision formats (NVFP4 is NVIDIA's 4-bit float), reflecting a 2026 shift toward hardware-native float quantization rather than integer-only (source: 2026-04-21-Caleb Eom-Inference is hard...md).

Note the trajectory: the 2025 learning paths center on INT8/GGUF/GPTQ (sources: 2025-05-09-pdawg-Here you go —.md; 2025-07-06-pdawg-Some very interesting blogs I read past.md), while the 2026 material adds AWQ, EXL2, FP8 and NVFP4 (sources: 2026-04-21-Caleb Eom-Inference is hard...md; 2026-05-14-Chao Ma-Efficient AI Lecture 13 LLM Deployment.md). If you are working from a 2025 guide as of 2026-06-06, treat its format list as incomplete — FP8/NVFP4 and AWQ are now mainstream and likely belong in any current comparison.

## KV-cache quantization and TurboQuant

Beyond the weights, the **KV cache** (the stored keys/values for already-processed tokens) is a second, increasingly important quantization target — relevant to [[long-context-and-positional-encoding]] and [[attention-mechanisms]], since the cache grows with context length.

Reese Chong's from-scratch Rust + CUDA inference engine gives a concrete data point: adding KV caching took throughput from 0.76 to 27.21 tok/s (a ~35x end-to-end speedup), and switching the cache to **INT8** kept essentially the same speed (27.29 tok/s) while cutting cache memory 3.78x — from 4.5 MB to 1.19 MB on that run (source: 2026-04-21-Reese Chong-I added KV caching and INT8 KV quantizat.md). The lesson: INT8 KV quantization is largely a *memory* win, not a speed win, on top of the much larger speedup from caching itself.

Google Research's **TurboQuant** (March 2026) is a dedicated KV-cache compression algorithm claiming at least **6x KV-cache memory reduction and up to 8x speedup with zero accuracy loss** (source: 2026-03-25-Google Research-Introducing TurboQuant Our new compress.md). The "zero accuracy loss" and "up to 8x" figures are the lab's own claims and should be read as best-case marketing until independently reproduced. Surya wrote a math walkthrough of TurboQuant using a toy example with concrete numbers to show every operation under the hood, which is the better source if you want to verify the mechanism rather than the benchmark (source: 2026-04-07-surya-wrote an article breaking down the math.md).

## Quantization-aware training and distillation

Most methods above are *post-training* quantization (PTQ) — applied after the model is trained. The alternative is folding low precision into training itself. AVB flags an article on **quantization-aware distillation training** as a must-read, combining quantization with knowledge [[distillation]] so a smaller/lower-precision student recovers quality lost to rounding (source: 2026-03-07-AVB-This is a very high signal article right.md). This connects quantization to [[fine-tuning]] and [[parameter-efficient-tuning]] — e.g. QLoRA-style workflows that fine-tune on top of a quantized base — though the sources here name the distillation angle specifically rather than QLoRA.

Low precision can also be pushed into pretraining itself. There are three main ways to do **FP8 in pretraining**, differing chiefly in how the scale is attached to the tensor: **per-tensor**, **blockwise**, and **MXFP8** (source: 2026-06-27-Arkadii-Three main ways to do FP8 in LLM pretrai.md). Pretraining has extra structure that inference lacks: each layer's forward + backward involves three matmuls (Fprop, Dgrad, Wgrad) across three tensor roles (weights, activations, gradients), so a scaling choice interacts with all of them at once — making FP8 pretraining considerably more delicate than post-training weight quantization (source: 2026-06-27-Arkadii-Three main ways to do FP8 in LLM pretrai.md). See [[distributed-training-and-systems]] for the training-systems context.

## Tooling and the local-LLM ecosystem

The practical stack for quantized local inference, as it appears across these bookmarks:

- **llama.cpp / GGUF** — the reference path for quantizing and running models locally (source: 2025-05-09-pdawg-Here you go —.md). See [[open-models]] and [[open-source-projects]].
- **bitsandbytes** — implied by LLM.int8() / 4-bit intro material (source: 2025-05-09-pdawg-Here you go —.md).
- **AutoGPTQ** — GPTQ tooling (source: 2025-05-09-pdawg-Here you go —.md).
- **vLLM** — serving engine; Jaydev's hands-on series covers its quantization methods alongside speculative decoding, prefix caching, KV-cache management, distributed inference (DP/PP/TP, expert parallelism), and disaggregated prefill/decode, with benchmarks on real GPU workloads (source: 2026-04-13-Jaydev-I have been writing a small series on LL.md). This overlaps heavily with [[inference-optimization]] and [[distributed-training-and-systems]].
- **llmfit** — a hardware-probing tool that picks the best quantization for your available RAM, handles MoE expert offloading, and estimates tokens/sec *before* you download the weights (source: 2026-02-21-Wildminder-llmfit. Useful tool that probes hardware.md). Useful for answering the "will this model even run on my machine?" question.

For running LLMs on consumer GPUs specifically, the recurring constraint is VRAM-vs-context — "Context Kills VRAM" — which is exactly the pressure that motivates both weight quantization and KV-cache quantization (source: 2025-07-06-pdawg-Some very interesting blogs I read past.md).

## Learning resources

Several bookmarks are pure resource pointers. The most structured is pdawg's 7-category LLM learning list, whose quantization section names: Maxime Labonne's "Intro to quantization + LLM.int8()" blog, his "Quantize with llama.cpp + GGUF" tutorial, and his "4-bit quantization with GPTQ" (AutoGPTQ) tutorial (source: 2025-05-09-pdawg-Here you go —.md). For visual learners, "A Visual Guide to Quantization" is recommended (source: 2025-07-06-pdawg-Some very interesting blogs I read past.md), and Sam Who's interactive essay is the most-endorsed beginner-to-intermediate piece in this set (sources: 2026-03-25-ngrok-Quantization can make an LLM 4x smaller.md; 2026-04-09-Ben Dicken-Finally read through @samwhoo's blog o.md). Additional well-regarded reads are flagged without further detail (sources: 2025-06-18-Saurabh Kumar-A very good starter on weight quantizati.md; 2026-05-20-Jino Rohit-very cool read for llm quantization http.md). See [[learning-resources]] for the broader index.

## Related pages

- [[inference-optimization]]
- [[gpu-cuda-and-kernels]]
- [[attention-mechanisms]]
- [[long-context-and-positional-encoding]]
- [[distillation]]
- [[parameter-efficient-tuning]]
- [[fine-tuning]]
- [[open-models]]
- [[distributed-training-and-systems]]
- [[learning-resources]]
- [[deep-learning-fundamentals]]
