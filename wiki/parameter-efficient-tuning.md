---
# Parameter-Efficient Tuning

**Summary**: Parameter-efficient tuning (PEFT) adapts large pretrained models by training a small number of extra or low-rank parameters instead of all weights. This page covers LoRA, QLoRA, DoRA, adapters, the "LoRA Without Regret" finding that LoRA can match full fine-tuning, and how PEFT intersects with RL and evolutionary methods.

**Sources**: 2024-06-05-Hamel Husain-..md, 2025-03-09-Abheesht Sharma-I’ll be mentoring for a Keras project fo.md, 2025-09-01-Lior Alexander-The best fine-tuning guide you'll find o.md, 2025-09-29-himanshu-&gt; Claude Sonnet 4.5.md, 2025-10-06-Sergio Paniego-A few days ago, @thinkymachines released.md, 2025-10-10-Ben Burtenshaw-deepmind just dropped a handy little col.md, 2025-10-24-Vivek-winter arc #8 (8hrs).md, 2025-10-27-Xin Qiu-Our recent ES fine-tuning paper (https.md, 2025-11-07-Yacine Mahdid-hey yo folks if you liked the evolutiona.md, 2025-11-09-kalomaze-RL LEARNING WITH LORA A DIVERSE DEEP DI.md, 2025-11-17-merve-officially written 28 pages over two wee.md, 2026-08-10-Leonie-The @liquidai  cookbook is such an underrated developer resource.md

**Last updated**: 2026-08-30

---

Parameter-efficient tuning (PEFT) is the family of techniques that adapt a large pretrained model to a new task or behavior by training only a small fraction of parameters, rather than updating every weight as in full [[fine-tuning]]. The dominant approach is LoRA (Low-Rank Adaptation) and its variants. PEFT is consistently grouped with the broader post-training toolkit -- one practitioner's 28-page write-up covers RLHF, SFT, DPO, MPO, GRPO alongside "stuff like LoRA, DoRA, QLoRA, bnb" (source: 2025-11-17-merve-officially written 28 pages over two wee.md), which is a good map of where PEFT sits relative to [[rlhf-and-alignment]] and [[reinforcement-learning-for-llms]].

## The PEFT family: LoRA, QLoRA, DoRA, adapters

The methods that recur across these bookmarks:

- **LoRA (Low-Rank Adaptation)** -- inserts small trainable low-rank matrices into a frozen base model, so only those matrices are trained. It is the default PEFT method referenced throughout (sources: 2025-09-01-Lior Alexander-The best fine-tuning guide you'll find o.md; 2025-11-17-merve-officially written 28 pages over two wee.md).
- **QLoRA** -- LoRA applied on top of a quantized base model, dramatically cutting memory so fine-tuning fits on small/consumer hardware. This connects PEFT directly to [[quantization]] (sources: 2025-09-01-Lior Alexander-The best fine-tuning guide you'll find o.md; 2025-10-10-Ben Burtenshaw-deepmind just dropped a handy little col.md; 2025-11-17-merve-officially written 28 pages over two wee.md).
- **DoRA** and **bnb** (bitsandbytes, the quantization library underpinning QLoRA) are named as part of the same post-training stack (source: 2025-11-17-merve-officially written 28 pages over two wee.md).
- **Adapters / new PEFT methods** -- frameworks like KerasHub explicitly call out "the latest PEFT methods" as an open contribution area, indicating the method space is still actively growing (source: 2025-03-09-Abheesht Sharma-I’ll be mentoring for a Keras project fo.md).

A frequently recommended learning path is Sebastian Raschka's (@rasbt) LoRA blog, cited by a self-study log as breaking "any complex topic into very simple explanation" (source: 2025-10-24-Vivek-winter arc #8 (8hrs).md). For a single broader reference, an arXiv fine-tuning survey is highlighted as covering NLP basics, PEFT/LoRA/QLoRA, Mixture of Experts, and a seven-stage fine-tuning pipeline (source: 2025-09-01-Lior Alexander-The best fine-tuning guide you'll find o.md). See [[learning-resources]] and [[research-reading]].

## "LoRA Without Regret": LoRA can match full fine-tuning

The most significant update in this archive is the September 2025 "LoRA Without Regret" (also seen as "LoRA Without Regrets") blog from Thinking Machines (@thinkymachines). Its headline claim: **LoRA can match full fine-tuning performance when configured right** (source: 2025-10-06-Sergio Paniego-A few days ago, @thinkymachines released.md). This landed the same week as Claude Sonnet 4.5 and was treated as a notable moment in the community (source: 2025-09-29-himanshu-&gt; Claude Sonnet 4.5.md).

This is a meaningful shift in conventional wisdom. An earlier (2024) framing treated LoRA as a tradeoff dial -- one of several knobs ("When should I use LoRA? Quantization? GC [gradient checkpointing]? What's the cheapest option? most accurate?") where you might sacrifice some accuracy for cost (source: 2024-06-05-Hamel Husain-..md). As of late 2025, the Thinking Machines result reframes properly-configured LoRA as not necessarily a quality compromise at all (source: 2025-10-06-Sergio Paniego-A few days ago, @thinkymachines released.md). Note the claim is conditional ("when configured right" / "configured properly") -- it is not "LoRA always matches full fine-tuning."

Importantly, the result was independently reproduced: the Hugging Face TRL team rebuilt the experiments and released a reproduction guide, lending the claim credibility beyond a single blog (source: 2025-10-06-Sergio Paniego-A few days ago, @thinkymachines released.md). This is a good example of [[ai-engineering-practices]] -- claims that get reproduced are worth more than claims that do not.

## Practical decisions: hardware, batch size, context length

PEFT is fundamentally about doing more with less compute, so the practical decisions matter. John Whitaker's (@johnowhitaker) "Napkin Math For Fine Tuning" talk, promoted by Hamel Husain, frames the core questions: when to use LoRA vs quantization vs gradient checkpointing, what is the cheapest option, what is the most accurate, what hardware, what batch size, and what context length (source: 2024-06-05-Hamel Husain-..md). These tradeoffs link to [[long-context-and-positional-encoding]], [[gpu-cuda-and-kernels]], and [[distributed-training-and-systems]].

A concrete beginner-friendly example: DeepMind released a Colab notebook fine-tuning the tiny Gemma 3 270M model for emoji generation using **QLoRA** with short sequences -- explicitly chosen as a low-resource task runnable locally or on free Colab, and deployable in a JS app via transformers.js (source: 2025-10-10-Ben Burtenshaw-deepmind just dropped a handy little col.md). This illustrates the QLoRA value proposition: a 270M-parameter model + quantization + LoRA + short context = fine-tuning that fits anywhere. See [[open-models]] and [[inference-optimization]].

## PEFT meets reinforcement learning

A 2025 trend is combining LoRA with RL training rather than only with supervised fine-tuning. A November 2025 "deep dive" titled "RL Learning with LoRA" explores RL training combined with parameter-efficient fine-tuning across various approaches and findings (source: 2025-11-09-kalomaze-RL LEARNING WITH LORA A DIVERSE DEEP DI.md). This sits at the intersection of PEFT and [[reinforcement-learning-for-llms]] (PPO, GRPO and friends -- see also [[reasoning-models]]). The same study-log culture shows people learning LoRA, GRPO/PPO, and distillation in parallel (source: 2025-10-24-Vivek-winter arc #8 (8hrs).md), reflecting how tightly these topics are now bundled. The "LoRA Without Regret" reproduction work itself was carried out with TRL, a library built primarily for RL/preference post-training (source: 2025-10-06-Sergio Paniego-A few days ago, @thinkymachines released.md).

## Adjacent: evolutionary-strategy (ES) fine-tuning

Not all efficient fine-tuning is gradient-based LoRA. An evolutionary-strategy (ES) fine-tuning method for chat LLMs is presented as a distinct, tinker-worthy alternative direction (source: 2025-11-07-Yacine Mahdid-hey yo folks if you liked the evolutiona.md). The authors released an accelerated implementation claiming a **10x speed-up in total running time**, achieved by refactoring the infrastructure to use faster inference engines -- motivated explicitly by how expensive GPU compute is for researchers (source: 2025-10-27-Xin Qiu-Our recent ES fine-tuning paper (https.md). The same 10x-faster release is echoed by a second account (source: 2025-11-07-Yacine Mahdid-hey yo folks if you liked the evolutiona.md). ES fine-tuning is gradient-free and conceptually closer to black-box optimization than to LoRA; it is included here as an adjacent "efficient adaptation" technique rather than a PEFT method in the strict low-rank sense. (Caveat: this is an early-stage research direction as of late 2025, not a production-standard method.)

## Tooling and ecosystem

- **TRL** (Hugging Face) -- used for the "LoRA Without Regret" reproduction; supports LoRA-based SFT and RL post-training (source: 2025-10-06-Sergio Paniego-A few days ago, @thinkymachines released.md). The Liquid AI cookbook uses Unsloth or TRL to fine-tune LFMs (CPT/SFT/DPO/GRPO); the full recipe sits on [[fine-tuning]] (source: 2026-08-10-Leonie-The @liquidai  cookbook is such an underrated developer resource.md).
- **KerasHub** -- houses implementations of text, vision, speech, and multimodal models that run unchanged across JAX, TF, and Torch backends, and lists adding the latest PEFT methods as a contribution area (source: 2025-03-09-Abheesht Sharma-I’ll be mentoring for a Keras project fo.md). See [[multimodal-and-vision]], [[open-source-projects]].
- **transformers.js** -- target for deploying a QLoRA-fine-tuned Gemma 3 270M model in the browser (source: 2025-10-10-Ben Burtenshaw-deepmind just dropped a handy little col.md).
- **bitsandbytes (bnb)** -- the quantization backend associated with QLoRA workflows (source: 2025-11-17-merve-officially written 28 pages over two wee.md).

## What is likely outdated as of 2026-06-06

- The 2024 "LoRA as accuracy/cost tradeoff" framing (source: 2024-06-05-Hamel Husain-..md) is partly superseded by the late-2025 reproduced finding that properly-configured LoRA can match full fine-tuning (source: 2025-10-06-Sergio Paniego-A few days ago, @thinkymachines released.md). Treat blanket "LoRA loses quality" claims with skepticism, but note the result is conditional.
- Specific model and library details (Gemma 3 270M, TRL/KerasHub APIs, ES implementation speed) move fast; verify against current releases before relying on them.

## Related pages

- [[fine-tuning]]
- [[quantization]]
- [[reinforcement-learning-for-llms]]
- [[rlhf-and-alignment]]
- [[reasoning-models]]
- [[distillation]]
- [[gpu-cuda-and-kernels]]
- [[inference-optimization]]
- [[open-models]]
- [[learning-resources]]
- [[ai-engineering-practices]]
