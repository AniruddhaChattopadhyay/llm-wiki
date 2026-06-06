---
# Datasets & Data Quality

**Summary**: Notes on curating, filtering, deduplicating, and quality-scoring datasets for LLM training, covering open dataset collections, frontier-style data pipelines, synthetic data at scale, and the linear separability of AI-generated text.

**Sources**: 2025-07-06-Adithya S K-it's strange that not many people know a.md, 2025-08-30-Rohan Paul-This Github has a very wide collection o.md, 2025-09-05-Damek-Assignment 4 filtering language modelin.md, 2025-12-07-xjdr-# Why Training MoEs is So Hard.md, 2026-03-08-Joël Niklaus-Introducing the Synthetic Data Playbook.md, 2026-03-28-Liquidity Goblin-In an effort to try stop seeing so much.md

**Last updated**: 2026-06-06

---

Data quality is increasingly treated as a first-class lever in model performance, on par with architecture and optimization. The recurring theme across these sources is that raw web and even "open" research datasets are dirtier than they look, and that aggressive filtering plus model-based quality scoring meaningfully improves results. This page collects the dataset sources, pipelines, and techniques; it sits next to [[pretraining]], [[fine-tuning]], and [[synthetic-data]].

## The core data-cleaning operations

The fundamental data-prep loop for language modeling is converting, filtering, and deduplicating raw data (source: 2025-09-05-Damek-Assignment 4 filtering language modelin.md). This is treated as a hands-on engineering skill taught in coursework (Damek's "Assignment 4: filtering language modeling data"), not just a research afterthought (source: 2025-09-05-Damek-Assignment 4 filtering language modelin.md). These same operations recur in production-grade pipelines below.

## A frontier-inspired data pipeline (xjdr)

While building a small research training library for sparse Mixture-of-Experts models, xjdr identified data quality and quantity as one of the three core challenges of training MoEs, alongside FLOP efficiency and router/load-balancing stability (source: 2025-12-07-xjdr-# Why Training MoEs is So Hard.md). Two MoE-specific data points: only a portion of experts are active per token and the active experts evolve over training, which is "what makes multi epoch training and data rephrasing so effective for MoEs" especially larger ones (source: 2025-12-07-xjdr-# Why Training MoEs is So Hard.md). See [[model-architectures]] and [[distributed-training-and-systems]] for the MoE training context.

A telling data-quality anecdote: xjdr tried the newly released OLMo-3 open data mixture (from Ai2) directly from Hugging Face and got "pretty terrible results" compared to a FineWeb-Edu baseline, because "the datasets were pretty dirty" (source: 2025-12-07-xjdr-# Why Training MoEs is So Hard.md). This motivated building a custom pipeline with three layers (source: 2025-12-07-xjdr-# Why Training MoEs is So Hard.md):

- **Heuristic pre-filters**: language ID, length filters, MinHash deduplication, n-gram repetition, perplexity outliers, and toxicity — "the standard stuff to remove obvious garbage before spending GPU cycles" (source: 2025-12-07-xjdr-# Why Training MoEs is So Hard.md).
- **SeqIO-style dynamic mixtures**: deterministic, resumable sampling that holds target ratios (e.g. 40% Common Crawl, 20% code) regardless of total token budget — important for small proxy runs (source: 2025-12-07-xjdr-# Why Training MoEs is So Hard.md).
- **Model-based quality scoring**: the most involved component (source: 2025-12-07-xjdr-# Why Training MoEs is So Hard.md).

### Model-based quality scoring via distilled classifiers

For quality scoring, xjdr followed the Seed-Coder pattern: use large oracle models to generate training labels, then distill them into a fast classifier (source: 2025-12-07-xjdr-# Why Training MoEs is So Hard.md). This is a concrete application of [[distillation]]. Oracle models tested were Kimi-K2, DeepSeek-V3.2, and gpt-oss 120B; only the 120B-class models were kept as oracles because they were "consistently the best at nuanced quality judgments" (source: 2025-12-07-xjdr-# Why Training MoEs is So Hard.md).

The oracles scored data on five dimensions for general content (helpfulness, correctness, coherence, complexity, verbosity, each 0–4) and four dimensions for code (readability, modularity, clarity, reusability, each 0–10) (source: 2025-12-07-xjdr-# Why Training MoEs is So Hard.md). A frozen gpt-oss 20B backbone then got two cheap heads (source: 2025-12-07-xjdr-# Why Training MoEs is So Hard.md):

- a **Probe head** at layer 18 (mean-pooled hidden states → Linear(2880→5)) that cheaply catches obvious garbage early, and
- a **Judge head** at layer 24 (full-sequence attention → small transformer encoder → Linear(512→5)) that catches nuanced issues.

An early-exit design skips the Judge head when the Probe head scores below threshold, saving roughly 15% compute at scale; thresholds (τ_drop, τ_keep) are calibrated on a held-out set to hit target keep rates (source: 2025-12-07-xjdr-# Why Training MoEs is So Hard.md). This pipeline is itself an [[embeddings-and-representations]]-based classifier built on a frozen backbone, and overlaps with [[llm-evaluation]] approaches that use models as judges.

The striking result: the keep rate on the OLMo-3 data was only ~30% for Common Crawl / internet sources and ~50% for code, math, and science — "a lot of filtering," but proxy-model evals showed clear improvements over the unfiltered baseline (source: 2025-12-07-xjdr-# Why Training MoEs is So Hard.md). The broader lesson: even reputable open datasets benefit from heavy re-filtering, and model-based scoring can prune more than half the data while improving quality.

## Synthetic data at scale (HuggingFace FineWeb)

The Synthetic Data Playbook from HuggingFace FineWeb distills lessons from 90 experiments that generated over 1 trillion tokens using 100k+ GPU-hours, aimed at figuring out what makes good synthetic data and how to generate it at scale (source: 2026-03-08-Joël Niklaus-Introducing the Synthetic Data Playbook.md). It is published as a Hugging Face Space (HuggingFaceFW/finephrase) (source: 2026-03-08-Joël Niklaus-Introducing the Synthetic Data Playbook.md). This is the most recent and most resource-intensive data-quality study in this set; for the dedicated treatment of generating training data, see [[synthetic-data]]. Note the tension with the AI-detection finding below: as synthetic data becomes a larger share of training corpora, the ability to cleanly separate machine-written from human-written text (next section) becomes both a quality-filtering tool and a contamination concern.

## Detecting AI-generated text in corpora

A relevant data-cleaning finding for the synthetic-data era: when training an AI-detection model, Liquidity Goblin reports that LLM-generated text and human-written text are "for the most part... linearly separable" in embedding space (source: 2026-03-28-Liquidity Goblin-In an effort to try stop seeing so much.md). The practical implication is that simple linear classifiers over [[embeddings-and-representations]] can flag AI-generated ("slop") content — useful both as a dataset-filtering signal and for de-contaminating human corpora. This is a single informal experiment, not a peer-reviewed result, so treat the "linearly separable" claim as a promising observation rather than an established fact (source: 2026-03-28-Liquidity Goblin-In an effort to try stop seeing so much.md).

## Dataset sources and collections

- **mlabonne/llm-datasets** (GitHub): a wide collection of high-quality datasets, tools, and concepts for LLM fine-tuning, where listed datasets are intended to be permissively licensed (Apache 2.0, MIT, CC-BY-4.0, etc.) and are categorized into segments like Math & Logic, Code, Conversation & Role-Play, and Agent & Function Calling (source: 2025-08-30-Rohan Paul-This Github has a very wide collection o.md). This is a good starting point for [[fine-tuning]] data, including data for [[tool-use-and-function-calling]] and [[llm-agents]].
- **OLMo-3** (Ai2): an open model release with an open-source data mixture recipe available on Hugging Face; valuable for transparency, but per xjdr's experience the raw mixture needs further cleaning before use (source: 2025-12-07-xjdr-# Why Training MoEs is So Hard.md). See [[open-models]].
- **FineWeb-Edu** (HuggingFace): used by xjdr as a quality baseline, implying it is treated as a relatively clean reference corpus (source: 2025-12-07-xjdr-# Why Training MoEs is So Hard.md).
- **India AI platform** (OfficialINDIAai): a Hugging Face-like platform for datasets and models built around Indian use cases, described as a "really cool initiative" that the author planned to contribute datasets and models to (from CognitiveLab) (source: 2025-07-06-Adithya S K-it's strange that not many people know a.md). This points to a trend of region-specific dataset hubs.

## Open questions and freshness notes

- The "AI text is linearly separable" claim (2026-03-28) is recent and from a hobbyist training run; it may not generalize across model families, domains, or as generators improve at mimicking human style (source: 2026-03-28-Liquidity Goblin-In an effort to try stop seeing so much.md).
- The India AI / OfficialINDIAai platform (2025-07-06) was described as early-stage; its current maturity as of 2026-06-06 is unverified and may have changed (source: 2025-07-06-Adithya S K-it's strange that not many people know a.md).

## Related pages

- [[synthetic-data]]
- [[pretraining]]
- [[fine-tuning]]
- [[distillation]]
- [[embeddings-and-representations]]
- [[model-architectures]]
- [[llm-evaluation]]
- [[open-models]]
- [[distributed-training-and-systems]]
- [[tool-use-and-function-calling]]
---
