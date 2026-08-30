---
# Model Distillation

**Summary**: Knowledge distillation transfers capability from a large "teacher" model into a smaller "student" model, covering logits-based distillation tooling, cross-tokenizer methods, the rise of on-policy distillation (OPD) in 2025-2026, distilling specialized experts into a unified checkpoint, and combining distillation with quantization.

**Sources**: 2025-04-28-Vision Transformers-its been an exciting few weeks finding m.md, 2025-10-13-kalomaze-@HoachuckJulien for example, Learning b.md, 2025-10-24-Bojan Jakimovski-Tiny Reasoning Language Model (trlm-135).md, 2026-03-07-AVB-This is a very high signal article right.md, 2026-05-02-wh-Excellent blog covering the recent post.md, 2026-05-13-Adithya S K-[Must Read].md, 2026-05-13-rajan agarwal-planning to deep dive OPD, seems like a.md, 2026-06-07-Shuangfei Zhai-These were some magical results from dis.md, 2026-06-23-Nathan Lambert-New lecture for the book! Nominally abou.md, 2026-06-27-AVB-There is a really banger article on On-P.md, 2026-08-28-Harsh Bhatt-Thinking machine has amazing blog on On-Policy Distillation..md

**Last updated**: 2026-08-30

---

Model distillation is the practice of training a smaller "student" model to imitate a larger, more capable "teacher" model, so that the student inherits much of the teacher's behavior at a fraction of the inference cost. Across these bookmarks the theme evolves clearly: in early-to-mid 2025 the focus was on **logits distillation** (matching the teacher's full output distribution) and the practical tooling to do it; by late 2025 and into 2026 attention shifted decisively to **on-policy distillation (OPD)** and to distillation as a final step in modern post-training pipelines. This page sits close to [[fine-tuning]], [[synthetic-data]], and [[reasoning-models]], since distillation is increasingly how small reasoning models are built.

## The foundational result: Hinton's "dark knowledge"

The intellectual roots of all of this trace to Geoffrey Hinton's work on distillation (the canonical "Dark Knowledge" talk, ttic.edu/dl/dark14.pdf). Shuangfei Zhai (@zhaisf) calls these "some magical results from distillation by Hinton that really shocked me when I first saw them" and admits "I still don't fully understand it even to this date" — a striking confession from a working researcher about a result that is over a decade old (source: 2026-06-07-Shuangfei Zhai-These were some magical results from dis.md). His TLDR is that **distillation has incredible robustness with respect to the training data**: the soft targets a teacher produces carry "dark knowledge" — the relative probabilities the teacher assigns to *wrong* answers — and a student can absorb capability from these soft targets even under surprising changes to the transfer set. This is the underlying reason the off-policy logits matching below works at all, and why the soft-label signal is richer than hard labels alone.

## Logits distillation and DistillKitPlus

The classic form of knowledge distillation has the student match the teacher's per-token output distribution (the logits), not just its hard predictions. **DistillKitPlus** is a toolkit from @vitransformer (working at lossfunk with @AmanGokrani) for "making smaller models learn from larger ones through efficient logits distillation" (source: 2025-04-28-Vision Transformers-its been an exciting few weeks finding m.md). As of April 2025 it had added several capabilities worth naming:

- **Top-k logits per token** support, which stores only the top-k teacher logits per token rather than the full vocabulary distribution — this is what makes distilling from very large teachers tractable (source: 2025-04-28-Vision Transformers-its been an exciting few weeks finding m.md).
- **Cross-tokenizer distillation** via ULD and Multi-OT, allowing a teacher and student that use *different* tokenizers to be paired — a real obstacle when the teacher and student come from different model families. This ties directly into [[tokenization]] (source: 2025-04-28-Vision Transformers-its been an exciting few weeks finding m.md).
- **Dockerfile and Modal integration** plus fresh documentation, lowering the setup friction for running distillation jobs (source: 2025-04-28-Vision Transformers-its been an exciting few weeks finding m.md).

This logits-matching approach is *off-policy*: the student learns from teacher outputs over a fixed corpus, not from its own generations. That distinction becomes the central tension by 2026 (see below).

## Tiny reasoning models via distillation

Distillation is the practical recipe behind many tiny reasoning models. **trlm-135** (Tiny Reasoning Language Model) is a 135M-parameter model from Bojan Jakimovski (@Shekswess) "taught to think step-by-step," which started as a weekend experiment, went viral, and grew into a full technical report (source: 2025-10-24-Bojan Jakimovski-Tiny Reasoning Language Model (trlm-135).md). At 135M parameters, a model that small almost certainly acquires its step-by-step [[chain-of-thought-prompting]] behavior from a larger teacher rather than learning it from scratch — making it a concrete example of distilling reasoning into a tiny student. See [[reasoning-models]] for the broader test-time-compute context and [[open-models]] for small open releases. (Note: the bookmark links to the technical report but does not spell out the exact teacher or training recipe, so the precise distillation method for trlm-135 needs verification against the linked report.)

## On-policy distillation (OPD)

By 2026 the dominant topic in these bookmarks is **on-policy distillation (OPD)**. The defining idea: instead of training the student on the teacher's outputs over a static dataset (off-policy), you let the *student* generate the rollouts and have the teacher score or correct them — so the student learns on the distribution of states it actually visits. This puts OPD conceptually between standard distillation and [[reinforcement-learning-for-llms]].

Interest spiked in May 2026: rajan agarwal (@_rajanagarwal) noted "a lot of interesting research recently" and asked for the best reads on OPD (source: 2026-05-13-rajan agarwal-planning to deep dive OPD, seems like a.md). On the same day, Adithya S K (@adithya_s_k) recommended three "gold" articles for understanding OPD from both a fundamentals and an implementation standpoint, and pointed to **TRL** (Hugging Face's Transformer Reinforcement Learning library) as "the easiest way to get started" with a hands-on implementation (source: 2026-05-13-Adithya S K-[Must Read].md). For practitioners, TRL is therefore the concrete on-ramp, and it connects this topic to [[fine-tuning]] and [[reinforcement-learning-for-llms]] tooling.

Nathan Lambert's post-training book lecture is a useful spine for this whole arc: nominally about [[synthetic-data]], it is mostly a walk through the distillation literature from Hinton's 2015 paper to today's **multi-teacher on-policy distillation**, and it spells out the **3-4 core changes** to the original knowledge-distillation formulation that were needed to make OPD (and its variants MOPD and OPSD) mainstream and usable inside RL frameworks (source: 2026-06-23-Nathan Lambert-New lecture for the book! Nominally abou.md). The same lecture traces how synthetic data slowly took over post-training data research and reviews [[rlhf-and-alignment]] methods like Constitutional AI, AI feedback, and rubrics-as-rewards (source: 2026-06-23-Nathan Lambert-New lecture for the book! Nominally abou.md). Separately, AVB flags a "banger" article on On-Policy Distillation published on Hugging Face a few months earlier as highly recommended reading (source: 2026-06-27-AVB-There is a really banger article on On-P.md). A later bookmark names **Thinking Machines** as having a blog on On-Policy Distillation specifically (no URL in the tweet) (source: 2026-08-28-Harsh Bhatt-Thinking machine has amazing blog on On-Policy Distillation..md).

An earlier (2025-10-13) bookmark is a likely waypoint on the road to OPD: kalomaze (@kalomaze) flags the paper **"Learning by Distilling Context,"** noting that one of its authors is **Ruiqi Zhong** (formerly at Anthropic, then at Thinking Machines Lab) (source: 2025-10-13-kalomaze-@HoachuckJulien for example, Learning b.md). The lab affiliation matters: Thinking Machines Lab is associated with several of the on-policy distillation writeups that drove the May 2026 interest, suggesting continuity from "distilling context" work in late 2025 to the OPD wave in 2026. See [[ai-labs-and-industry]].

**Chronology note:** the logits/off-policy framing of the April 2025 DistillKitPlus update (source: 2025-04-28-Vision Transformers-its been an exciting few weeks finding m.md) is not contradicted by OPD, but as of mid-2026 the community's attention has clearly moved toward on-policy methods (sources: 2026-05-13-Adithya S K-[Must Read].md; 2026-05-13-rajan agarwal-planning to deep dive OPD, seems like a.md). Off-policy logits distillation remains valid and useful, but treat any "this is the standard way to distill" claim from early 2025 as only part of the picture in 2026.

## Distilling specialized experts into one checkpoint

A distinct 2026 post-training pattern is to first train several *specialized expert* models (each strong on a narrow domain or capability), then **distill them back into a single final unified checkpoint** (source: 2026-05-02-wh-Excellent blog covering the recent post.md). wh (@nrehiew_) describes this as "the recent post-training meta," i.e. a widely adopted recipe at the frontier. This is distinct from a Mixture-of-Experts architecture (where experts coexist at inference, see [[model-architectures]]) — here the experts are a *training-time* device, and the deliverable is one dense model that has absorbed all of them. It connects to [[pretraining]] and [[fine-tuning]] as a final consolidation step in the pipeline, and to [[synthetic-data]] since expert models are often used to generate the data the unified student trains on.

## Combining distillation with quantization

Distillation and [[quantization]] can be combined: **quantization-aware distillation training** trains the (often smaller, low-precision) student so that it is robust to quantization while it is learning to imitate the teacher, rather than quantizing after the fact. AVB (@neural_avb) flagged an article on this as "very high signal" and a "must must read" for practitioners interested in combining the two techniques (source: 2026-03-07-AVB-This is a very high signal article right.md). The pairing is natural: both are model-compression techniques aimed at cheaper [[inference-optimization]], and doing them jointly avoids the accuracy loss of stacking them independently. (The specific article and its quantitative results are not captured in the bookmark and would need to be retrieved to cite concrete numbers.)

## Practical takeaways

- For off-policy logits distillation, **DistillKitPlus** handles top-k logits and cross-tokenizer pairing (source: 2025-04-28-Vision Transformers-its been an exciting few weeks finding m.md).
- For on-policy distillation, **TRL** is the recommended hands-on starting point (source: 2026-05-13-Adithya S K-[Must Read].md).
- Distillation is the practical route to small reasoning models (e.g. trlm-135 at 135M params) (source: 2025-10-24-Bojan Jakimovski-Tiny Reasoning Language Model (trlm-135).md).
- At the frontier, distillation increasingly appears as the *final* post-training step — consolidating specialized experts into one checkpoint (source: 2026-05-02-wh-Excellent blog covering the recent post.md).

## Related pages

- [[fine-tuning]]
- [[reinforcement-learning-for-llms]]
- [[reasoning-models]]
- [[quantization]]
- [[synthetic-data]]
- [[tokenization]]
- [[model-architectures]]
- [[inference-optimization]]
- [[open-models]]
- [[chain-of-thought-prompting]]
- [[ai-labs-and-industry]]
