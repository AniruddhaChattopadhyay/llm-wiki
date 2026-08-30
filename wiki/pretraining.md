---
# Pretraining

**Summary**: How LLM base models are built before any alignment — the data, objectives, optimizers, and training runs that turn a mountain of text into an auto-completer, plus the open playbooks, minimal repos, and emerging autonomous-research practices that document the craft.

**Sources**: 2025-04-11-wh-If you liked this compression perspectiv.md, 2025-04-23-Raj Dabre-Here's a fun mini project for you imple.md, 2025-08-09-tokenbender-is it possible to pretrain a language mo.md, 2025-08-28-Andrej Karpathy-Transforming human knowledge, sensors an.md, 2025-09-05-Damek-Assignment 4 filtering language modelin.md, 2025-09-08-Pramod Goyal-The greatest document of all time about.md, 2025-10-05-George Grigorev-Just trained a 70M-param LLM to &lt;20 p.md, 2025-10-13-Andrej Karpathy-Excited to release new repo nanochat!.md, 2025-10-14-Ben Burtenshaw-nanochat day 1 sharing everything we ha.md, 2025-10-30-Lewis Tunstall-We've just published the Smol Training P.md, 2025-10-30-elie-Training LLMs end to end is hard. Very e.md, 2025-11-20-Elijah Kurien-Swapped AdamW with Muon and gradients ex.md, 2026-02-19-Alex Wa-new blog! What methodologies do labs use.md, 2026-03-08-Chen Liang-@karpathy Very inspiring as always! We a.md, 2026-03-10-Andrej Karpathy-Three days ago I left autoresearch tunin.md, 2026-03-18-Yuchen Jin-OpenAI just dropped a training challenge.md, 2026-03-19-Pratyush Maini-If I had to compress my PhD into one ide.md, 2026-04-18-Aadi Kulshrestha-I trained a 12M parameter LLM on my own.md, 2026-06-15-Akshay 🚀-Train your own LLM from scratch..md

**Last updated**: 2026-06-15

---

Pretraining is the first and most expensive phase of building an LLM: a [[transformers-architecture]] Transformer is initialized from random weights and trained to predict the next token over a very large text corpus. As the Smol Training Playbook puts it, this is the step of "turning a mountain of text into a fancy auto-completer" before any [[fine-tuning]] or post-training "alchemy" sculpts it into something useful (source: 2025-10-30-Lewis Tunstall-We've just published the Smol Training P.md). Everything downstream — [[fine-tuning]], [[rlhf-and-alignment]], [[reasoning-models]] — builds on the representations laid down here.

## Why next-token prediction works: the compression view

A recurring intuition for *why* unsupervised next-token prediction produces capable models is the compression perspective: learning is data compression, and a model that predicts text well has implicitly compressed the structure of the world that generated that text. The commonly recommended primary source for this view is a classic Ilya Sutskever talk on compression and unsupervised learning (source: 2025-04-11-wh-If you liked this compression perspectiv.md). Historically, language modeling itself predates Transformers — n-gram models estimated next-token probabilities from corpus statistics, with perplexity as the evaluation metric and smoothing to handle unseen n-grams; reimplementing one is a recommended exercise for understanding the foundations of the field (source: 2025-04-23-Raj Dabre-Here's a fun mini project for you imple.md). See [[deep-learning-fundamentals]] and [[learning-resources]] for more.

## Pretraining data and curation

Data quality dominates. The standard modern pipeline filters, format-converts, and deduplicates raw web text before training; this is involved enough that it is its own dedicated course assignment in Stanford's CS336 ("converting, filtering, and deduplicating data") (source: 2025-09-05-Damek-Assignment 4 filtering language modelin.md). Common open pretraining corpora named across these sources include **FineWeb** (used by nanochat and by OpenAI's training challenge) and **DCLM** (source: 2025-10-13-Andrej Karpathy-Excited to release new repo nanochat!.md; 2025-10-05-George Grigorev-Just trained a 70M-param LLM to &lt;20 p.md; 2026-03-18-Yuchen Jin-OpenAI just dropped a training challenge.md). See [[datasets-and-data-quality]] for the broader treatment of corpora and filtering.

A distinct and growing input is **synthetic data**. Karpathy's "LLMification" proposal reframes pretraining sources entirely: for every textbook, extract exposition to markdown, turn worked problems into SFT examples, turn practice problems into RL environments with answer keys for an LLM judge, and use an "infinite problem generator" to synthesize unlimited variations of each problem type (e.g. generalizing "angle between clock hands at 9am" to any time, with answers computed in Python) (source: 2025-08-28-Andrej Karpathy-Transforming human knowledge, sensors an.md). This treats a corpus not as flat text to predict top-to-bottom but as structured, LLM-legible material. See [[synthetic-data]] and [[retrieval-augmented-generation]].

## The Finetuner's Fallacy: early data leaves a permanent imprint

A central, load-bearing claim about pretraining is that it is not easily reversible. Pratyush Maini distills a PhD into one idea — "the data a model sees early in training leaves an imprint on its representations that is very hard to undo later" — calling the belief that later fine-tuning can cleanly overwrite this the **Finetuner's Fallacy**, supported by work on Rephrasing the Web, Safety Pretraining, and TOFU unlearning (source: 2026-03-19-Pratyush Maini-If I had to compress my PhD into one ide.md). The practical implication: data decisions and safety/curation choices belong *in* pretraining, not bolted on afterward via [[fine-tuning]]; this connects directly to [[ai-safety-and-policy]] and to the limits of post-hoc alignment in [[rlhf-and-alignment]].

## Objectives: cross-entropy and the RL-from-scratch question

The default pretraining objective is cross-entropy (next-token prediction) loss. An open speculative question raised in the archive is whether a language model could be pretrained with **pure reinforcement learning from random weights, with no cross-entropy pretraining at all** — posed as an open exploration rather than a demonstrated result (source: 2025-08-09-tokenbender-is it possible to pretrain a language mo.md). As of 2026-06-06 the cross-entropy objective remains the established default in every concrete training run cited here; RL is applied as a *post-training* phase on top of a cross-entropy base model (see [[reinforcement-learning-for-llms]]).

## Optimizers and training stability

The default optimizer for LLM pretraining has long been **AdamW**, but **Muon** is an increasingly adopted alternative. Switching from AdamW to Muon can cause gradient explosion; a referenced blog documents a fix for exactly this failure mode and is recommended for anyone transitioning between the two optimizers (source: 2025-11-20-Elijah Kurien-Swapped AdamW with Muon and gradients ex.md). Optimizer choice, stability, and the broader hyperparameter surface are exactly what frontier labs converge on: a survey distilling 7 open-weight model reports covers architecture, stability, optimizers, data curation, and pre/mid/post-training as the shared methodology axes (source: 2026-02-19-Alex Wa-new blog! What methodologies do labs use.md; endorsed in 2026-02-21-Yacine Mahdid). More on optimizers and systems lives in [[distributed-training-and-systems]]; the architecture knobs (QK-norm, attention variants) belong to [[transformers-architecture]] and [[attention-mechanisms]].

## Mid-training and the full pipeline

The clean "pretrain then SFT" picture has, by late 2025, gained an explicit **mid-training** stage. nanochat's pipeline is pretrain on FineWeb → midtrain on user-assistant conversations (SmolTalk), multiple-choice questions, and tool use → SFT → optional RL with GRPO (source: 2025-10-13-Andrej Karpathy-Excited to release new repo nanochat!.md). The frontier-lab survey likewise treats "pre/mid/post-training" as three distinct phases (source: 2026-02-19-Alex Wa-new blog! What methodologies do labs use.md). Compared with Karpathy's earlier nanoGPT (pretraining only), this reflects how much of capability now comes from stages between raw pretraining and alignment (source: 2025-10-13-Andrej Karpathy-Excited to release new repo nanochat!.md). See [[fine-tuning]] and [[reinforcement-learning-for-llms]] for the downstream stages.

## Open playbooks and learning resources

Several comprehensive guides document the end-to-end craft:

- **Smol Training Playbook** (HuggingFace, Oct 2025): a 200+ page guide covering whether to train your own model at all, pretraining, post-training, and infrastructure ("how to debug your way out of NCCL purgatory"), illustrated throughout with the SmolLM3 model (sources: 2025-10-30-Lewis Tunstall-We've just published the Smol Training P.md; 2025-10-30-elie-Training LLMs end to end is hard. Very e.md).
- A widely praised long-form **LLM document by a senior Google director** (the author of an earlier celebrated AI Agents document) covering architecture, pre-training, reasoning, and RL (source: 2025-09-08-Pramod Goyal-The greatest document of all time about.md).
- **Stanford CS336 "Language Models from Scratch"**, where students build every component themselves, including the data-filtering assignment above (source: 2025-09-05-Damek-Assignment 4 filtering language modelin.md).

These are catalogued more fully under [[learning-resources]].

## Minimal training repos and the "from scratch" movement

A strong thread in the archive is making real pretraining accessible at hobbyist scale:

- **nanochat** (Karpathy, Oct 2025): ~8,000 lines covering tokenizer training (a new Rust implementation), pretraining on FineWeb with CORE-score evaluation, midtraining, SFT, optional GRPO RL on GSM8K, and efficient inference with a KV cache and a ChatGPT-like web UI. It is bootable on an 8×H100 node for ~$100 (~4 hours); ~12 hours surpasses GPT-2 on CORE, and a depth-30 model trained ~24 hours (≈GPT-3 Small 125M FLOPs) reaches 40s on MMLU and 70s on ARC-Easy (source: 2025-10-13-Andrej Karpathy-Excited to release new repo nanochat!.md). A community quickly formed a HuggingFace org, published a trained tokenizer, and wired base training to trackio for free experiment logging (source: 2025-10-14-Ben Burtenshaw-nanochat day 1 sharing everything we ha.md).
- A **70M-param model trained to <20 perplexity on DCLM in 5 hours on a single consumer GPU**, with a research repo of stacked sample-efficiency / convergence tricks (source: 2025-10-05-George Grigorev-Just trained a 70M-param LLM to &lt;20 p.md).
- A **"train your own LLM from scratch" repo** that builds a GPT-style Transformer from the ground up with no high-level libraries, so you see how attention, multi-head attention, the feed-forward block, embeddings, residuals, and layer norm fit together, and walks the whole path from raw data to generated text: data download/preprocessing, a training loop with eval, LR decay, and crash-safe checkpoints, and generation (source: 2026-06-15-Akshay 🚀-Train your own LLM from scratch..md). Training data is from **The Pile** (825GB across 22 sources), tokenized with tiktoken (r50k_base) and stored in HDF5, and it includes an SFT and RLHF guide for what comes after pretraining. Around **13M parameters** is where output starts producing correct grammar and spelling, trainable in ~a day on a free Colab/Kaggle T4 — the same threshold observed by the other tiny runs here (source: 2026-06-15-Akshay 🚀-Train your own LLM from scratch..md).
- A **12M-param LLM trained on a custom ML framework** — a hand-written Transformer and BPE [[tokenization]] tokenizer, a Rust backend with custom CUDA kernels (Flash Attention, fused LayerNorm, fused GELU) for ~3x throughput, and a WebGPU fallback (source: 2026-04-18-Aadi Kulshrestha-I trained a 12M parameter LLM on my own.md). The kernel work connects to [[gpu-cuda-and-kernels]].

These small-scale runs double as benchmarks. **OpenAI's "Parameter Golf" challenge** (Mar 2026) formalizes the genre: train a sub-16MB model in 10 minutes on 8×H100s to minimize held-out loss on a fixed FineWeb set — essentially the NanoGPT Speedrun — with $1M in sponsored compute (sources: 2026-03-18-Yuchen Jin-OpenAI just dropped a training challenge.md; 2026-03-19-invisible-OpenAI is giving away $1,000,000 in free.md). See [[scaling-laws]] for how these tiny runs proxy larger behavior, and [[llm-evaluation]] for metrics like CORE.

## Autonomous research: agents tuning the training run

The newest development is using agent swarms to *autonomously discover* pretraining improvements. Karpathy ran "autoresearch" on nanochat for ~2 days on a depth-12 model: it ran ~700 experiments and found ~20 changes that all transferred to a larger depth-24 model, dropping the leaderboard's "Time to GPT-2" from 2.02h to 1.80h (~11%) (source: 2026-03-10-Andrej Karpathy-Three days ago I left autoresearch tunin.md). Concrete findings included a missing scaler on parameterless QK-norm (attention too diffuse), missing regularization on value embeddings, under-tuned banded attention, broken AdamW betas, and tuned weight-decay schedule and initialization (source: 2026-03-10-Andrej Karpathy-Three days ago I left autoresearch tunin.md). His thesis: every frontier lab will do this ("the final boss battle") via swarms that tune small models and promote promising ideas to larger scales (source: 2026-03-10-Andrej Karpathy-Three days ago I left autoresearch tunin.md). A Google researcher responded that they are open-sourcing infra for **Gemini to evolve itself**, described as more complex than nanochat but closer to SOTA pre/post-training (source: 2026-03-08-Chen Liang-@karpathy Very inspiring as always! We a.md). Yuchen Jin floated pointing his own "autoresearch army" at OpenAI's Parameter Golf challenge (source: 2026-03-18-Yuchen Jin-OpenAI just dropped a training challenge.md). This intersects with [[multi-agent-systems]] and [[llm-agents]].

Note one nuance worth flagging: even Karpathy frames these autoresearch gains as fixing *oversights and under-tuned knobs* on a hand-tuned baseline rather than novel research, so as of 2026-06-06 the demonstrated value is automated hyperparameter/architecture tuning, not autonomous scientific discovery (source: 2026-03-10-Andrej Karpathy-Three days ago I left autoresearch tunin.md).

## Related pages

- [[transformers-architecture]]
- [[fine-tuning]]
- [[reinforcement-learning-for-llms]]
- [[datasets-and-data-quality]]
- [[synthetic-data]]
- [[scaling-laws]]
- [[tokenization]]
- [[distributed-training-and-systems]]
- [[gpu-cuda-and-kernels]]
- [[learning-resources]]
- [[multi-agent-systems]]
- [[llm-evaluation]]
- [[rlhf-and-alignment]]
