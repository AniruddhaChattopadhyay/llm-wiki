---
# RLHF & Alignment

**Summary**: How LLMs are shaped after pretraining to be helpful, harmless, and aligned with human preferences — covering Reinforcement Learning from Human Feedback (RLHF), Direct Preference Optimization (DPO), preference data, reward models, and the evolving SFT-vs-RL debate.

**Sources**: 2024-03-31-Leonie-Despite being almost a year old, this bl.md, 2025-05-07-pdawg-I’ve seen a ton of devs struggling to pi.md, 2025-05-11-Andrej Karpathy-We're missing (at least one) major parad.md, 2025-05-12-ℏεsam-if you want to learn RL but focused on L.md, 2025-05-21-Luis Serrano-I've concluded a series of videos on Rei.md, 2025-06-17-Unsloth AI-We made a complete Guide on Reinforcemen.md, 2025-07-14-Jean de Dieu Nyandwi-Reinforcement Learning of Large Language.md, 2025-09-29-Turing Post-PPO vs GRPO vs REINFORCE – a workflow br.md, 2025-10-08-Shashwat Goel-There's been confusion on the importance.md, 2025-10-15-Yacine Mahdid-ever wondered what an RLVR environment i.md, 2025-10-28-Jean de Dieu Nyandwi-Reinforcement Learning of Large Language.md, 2025-11-17-merve-officially written 28 pages over two wee.md, 2025-12-20-Daniel Tan-cool paper studying the differences betw.md, 2026-05-02-Vidit Ostwal-Another must-read by @willccbb 🧵.md, 2026-05-03-Avi Chawla-The most comprehensive RL overview I've.md, 2026-05-22-Raytar-I was definitely the first prompt engin.md, 2026-05-25-Nathan Lambert-I heard people needed clarification that.md, 2026-07-14-Raj Dabre-If you haven't already, then I strongly recommend reading the blog on abliteration. Its a neat technique to ef.md

**Last updated**: 2026-08-30

---

Alignment is the "post-training" stage that turns a raw pretrained next-token predictor into a model that follows instructions and matches human preferences. In Andrej Karpathy's framing, pretraining instills *knowledge* while finetuning (whether supervised or RL) instills *habitual behavior* (source: 2025-05-11-Andrej Karpathy-We're missing (at least one) major parad.md). This page covers the preference-learning side of post-training; the mechanics of the RL algorithms themselves live on [[reinforcement-learning-for-llms]], and the supervised stage that precedes alignment lives on [[fine-tuning]].

## Where alignment sits in the post-training pipeline

A widely shared dev roadmap places **Alignment** as stage 5 of 8 in the LLM stack — after Transformers, Pretraining, Post-training Data, and Supervised Fine-Tuning, and before Evaluation, Quantization, and miscellaneous topics. The alignment stage specifically is listed as covering **rejection sampling, DPO, PPO, and alignment monitoring** (source: 2025-05-07-pdawg-I’ve seen a ton of devs struggling to pi.md). "Post-training Data" — chat templates, [[synthetic-data]] generation, and data cleaning/filtering — is treated as its own prerequisite stage, underscoring that preference data quality drives alignment quality (source: 2025-05-07-pdawg-I’ve seen a ton of devs struggling to pi.md).

A 28-page community write-up on post-training similarly bundles RLHF, SFT, DPO, MPO (Mixed Preference Optimization), and GRPO together with parameter-efficient methods like LoRA, DoRA, and QLoRA — reinforcing that alignment in practice is intertwined with [[parameter-efficient-tuning]] (source: 2025-11-17-merve-officially written 28 pages over two wee.md).

## RLHF: the classic recipe

RLHF is the canonical alignment method: collect human preference data, train a **reward model** to predict which outputs humans prefer, then optimize the policy (the LLM) against that reward using a policy-gradient algorithm. Nathan Lambert's free book frames the full pipeline as RLHF training/fine-tuning, the ML/NLP/RL background needed, **preference data**, **reward modeling**, and **policy gradient algorithms** (source: 2025-05-12-ℏεsam-if you want to learn RL but focused on L.md). Lambert later clarified that the book is really a *post-training* book, not narrowly an RLHF one — signaling that by 2026 the field views RLHF as one technique among several rather than the whole of alignment (source: 2026-05-25-Nathan Lambert-I heard people needed clarification that.md).

The standard RLHF optimizer has historically been **PPO (Proximal Policy Optimization)**, which keeps the policy stable while learning. In the PPO setup, a trainable policy model produces an output that is scored by two *frozen* models: a **reference model** that measures how far the new output strays from original behavior via **KL divergence**, and a **reward model** that scores helpfulness, coherence, or alignment. A trainable **value model (critic)** predicts expected reward, advantages are computed with **Generalized Advantage Estimation (GAE)**, and a **clipped objective** prevents wild policy updates (source: 2025-09-29-Turing Post-PPO vs GRPO vs REINFORCE – a workflow br.md). The KL-to-reference penalty is the key alignment-specific guardrail: it stops the policy from drifting into reward-hacked, degenerate text. The detailed algorithm comparison (PPO vs GRPO vs REINFORCE) is on [[reinforcement-learning-for-llms]].

Chip Huyen's blog post is a long-recommended introductory walkthrough of RLHF for those getting into [[fine-tuning]]; it was flagged as "still a great read" a year after publication, i.e., recommended as of early 2024 (source: 2024-03-31-Leonie-Despite being almost a year old, this bl.md). Given the field's pace, treat pre-2024 RLHF material as conceptually sound but operationally dated — newer methods (DPO, GRPO, RLVR) have shifted standard practice since.

## DPO and reward-model-free preference optimization

**Direct Preference Optimization (DPO)** removes the separate reward model and RL loop: it optimizes the policy *directly* on preference pairs (chosen vs. rejected responses) using a simple classification-style loss, making preference alignment much closer to ordinary supervised training. DPO appears consistently alongside PPO and GRPO across learning resources as a core alignment method (sources: 2025-05-21-Luis Serrano-I've concluded a series of videos on Rei.md; 2025-06-17-Unsloth AI-We made a complete Guide on Reinforcemen.md; 2026-05-03-Avi Chawla-The most comprehensive RL overview I've.md). Related variants include **MPO (Mixed Preference Optimization)** (source: 2025-11-17-merve-officially written 28 pages over two wee.md) and, on the RLHF side, **RLAIF (RL from AI Feedback)**, **RLOO**, and **REINFORCE++** (source: 2026-05-03-Avi Chawla-The most comprehensive RL overview I've.md).

There is active research on *how SFT and DPO actually differ* in what they learn — pointed to (without elaboration) as a "cool paper studying the differences between SFT and DPO" (source: 2025-12-20-Daniel Tan-cool paper studying the differences betw.md). This connects to the broader SFT-vs-RL debate below.

## The SFT vs. RL debate: which bits matter

A central 2025-2026 question is whether imitation (SFT) or reinforcement (RL) is the better lever for capability — sharpened by the Dwarkesh Patel podcast with Richard Sutton. The naive information-theoretic view says SFT is far more "information-dense": it imitates full sentences, whereas RL learns from a scalar reward worth only a few bits (source: 2025-10-08-Shashwat Goel-There's been confusion on the importance.md).

Shashwat Goel's rebuttal (responding to John Schulman's blog showing RL learns "surprisingly few bits") is that **not all bits are equal**. RL supervises the single *highest-order bit* — whether you succeeded or not — and saves the cost of collecting the less important ones. SFT, by contrast, effectively minimizes **Hamming distance** to a reference answer, treating every bit (including spelling) as equally important, and will "willingly sacrifice the success bit for spelling." The conclusion is nuanced rather than RL-maximalist: SFT remains the right tool when you genuinely care about *all* bits, such as injecting knowledge, where RL would be too inefficient (source: 2025-10-08-Shashwat Goel-There's been confusion on the importance.md).

willccbb's complementary framing (as of May 2026) explains *why the SFT → RL pipeline order works*: the limiting factor is which sampling distribution you compound on. **SFT's ceiling is the teacher's data distribution**; **RL's ceiling is whatever the verifier can grade**. When the student model is far below the teacher, SFT delivers cheap improvement per step; as the student closes the gap, SFT starts merely memorizing, and that is when RL — with its higher ceiling — should take over. **SFT-RS (SFT with rejection sampling)** beats plain SFT but hits the same ceiling, because its distribution is still fixed (source: 2026-05-02-Vidit Ostwal-Another must-read by @willccbb 🧵.md). This is the practical justification for the now-standard "SFT first, then RL" recipe. Note the apparent tension with Goel: Goel cautions RL is inefficient for knowledge injection, while willccbb stresses RL's superior *ceiling* — they are reconcilable (knowledge vs. graded skills) but emphasize opposite sides of the tradeoff.

## RLHF vs. RLVR: verifiable rewards

A major shift from classic RLHF is **RLVR (RL with Verifiable Rewards)**, where a programmatic verifier (e.g., a unit test or math checker) supplies the reward instead of a learned human-preference reward model. RLVR is what powers modern reasoning models, and explicitly *differs from RLHF* in its reward source. It gives outsized performance gains to small models, and building one requires writing **verifier specs** that define how outputs are graded (source: 2025-10-15-Yacine Mahdid-ever wondered what an RLVR environment i.md). UCLA's Spring 2025 course "Reinforcement Learning of Large Language Models" treats RLHF and RLVR as distinct pillars alongside RL foundations and test-time compute (sources: 2025-07-14-Jean de Dieu Nyandwi-Reinforcement Learning of Large Language.md; 2025-10-28-Jean de Dieu Nyandwi-Reinforcement Learning of Large Language.md). RLVR and the move toward verifier-graded training are covered in depth on [[reasoning-models]] and [[reinforcement-learning-for-llms]]. This is the clearest "outdated-flag" for this page: RLHF-only mental models from 2023-2024 miss that frontier post-training as of 2026 leans heavily on verifiable rewards, and reward-model-based RLHF is increasingly reserved for subjective/helpfulness dimensions where no verifier exists.

## Training character, not just behavior

Alignment increasingly targets a model's *personality*, not only its safety refusals. Anthropic's Alex Albert (self-described as likely the first prompt engineer anywhere) argues that Claude's character is **trained from the inside** as a deeper learned characteristic — it "is not just a system prompt" (source: 2026-05-22-Raytar-I was definitely the first prompt engin.md). This sits in productive tension with Karpathy's observation that Claude's ~17,000-word [[prompt-patterns-and-system-prompts|system prompt]] already encodes a large amount of behavior and explicit problem-solving strategy (e.g., counting letters step-by-step to solve "how many r's in strawberry") (source: 2025-05-11-Andrej Karpathy-We're missing (at least one) major parad.md). The reconciliation: some traits are baked into weights via RLHF/character training, while others are still steered at inference via the system prompt — and the boundary between them is itself a design choice.

A related, inverse technique is **abliteration**: use steering vectors to alter model weights and undo refusal / "uncensor" a model. The method is lightweight and roughly 2–3 years old as of this bookmark; undoing refusal tends to weaken capabilities, which can be recovered with some lightweight training (source: 2026-07-14-Raj Dabre-If you haven't already, then I strongly recommend reading the blog on abliteration. Its a neat technique to ef.md). Open questions flagged by the same source (not answered in the bookmark): whether performance degrades at all model sizes; whether deleting certain safety experts in [[model-architectures|MoE]] models has the same effect; whether an abliteration method can avoid degrading performance; and whether the method can induce new behavior rather than only removing refusal. See [[ai-safety-and-policy]].

## "System prompt learning" — a proposed new paradigm

Karpathy proposes a missing learning paradigm he tentatively calls **system prompt learning**: instead of updating weights via gradient descent (as in RLHF), the model would *edit its own system prompt* to accumulate explicit, general problem-solving strategies — "like the LLM writing a book for itself on how to solve problems." He argues this is more data-efficient than RL because a knowledge-guided review stage is a far higher-dimensional feedback channel than a scalar reward, and that problem-solving knowledge shouldn't be baked into weights immediately or hand-written by engineers (source: 2025-05-11-Andrej Karpathy-We're missing (at least one) major parad.md). This is a speculative 2025 proposal, not an established method, and overlaps with [[context-engineering]] and [[agent-memory-and-knowledge]] (he likens current LLMs to the protagonist of *Memento*, lacking a persistent scratchpad).

## Learning resources

For going deeper on alignment and RL-for-LLMs:

- **Nathan Lambert's RLHF / post-training book** — the most-recommended free resource; covers preference data, reward modeling, and policy-gradient algorithms (sources: 2025-05-12-ℏεsam-if you want to learn RL but focused on L.md; 2026-05-25-Nathan Lambert-I heard people needed clarification that.md).
- **Chip Huyen's RLHF blog post** — accessible RLHF intro (recommended as of 2024; conceptually still useful) (source: 2024-03-31-Leonie-Despite being almost a year old, this bl.md).
- **Unsloth's RL-for-LLMs guide** — covers GRPO, RLHF, DPO, reward functions, and training a local R1 model; explains why o3, Claude 4, and R1 use RL (source: 2025-06-17-Unsloth AI-We made a complete Guide on Reinforcemen.md).
- **Luis Serrano's video series** — Deep RL, RLHF, PPO, DPO, GRPO, KL divergence (source: 2025-05-21-Luis Serrano-I've concluded a series of videos on Rei.md).
- **UCLA Spring 2025 "RL of LLMs" lectures** — foundations, test-time compute, RLHF, RLVR (sources: 2025-07-14-Jean de Dieu Nyandwi-Reinforcement Learning of Large Language.md; 2025-10-28-Jean de Dieu Nyandwi-Reinforcement Learning of Large Language.md).
- **Kevin Murphy's (Google DeepMind, 128k+ citations) RL overview** — bridges classical RL with the LLM era; a dedicated "LLMs and RL" chapter covers RLHF, RLAIF, reward modeling, PPO/GRPO/DPO/RLOO/REINFORCE++, reasoning models, multi-turn agent RL, and world models (source: 2026-05-03-Avi Chawla-The most comprehensive RL overview I've.md).
- **Yacine Mahdid's RLVR environments tutorial** — hands-on verifier specs (source: 2025-10-15-Yacine Mahdid-ever wondered what an RLVR environment i.md).

See [[learning-resources]] for the broader catalog.

## Related pages

- [[reinforcement-learning-for-llms]]
- [[fine-tuning]]
- [[reasoning-models]]
- [[parameter-efficient-tuning]]
- [[synthetic-data]]
- [[prompt-patterns-and-system-prompts]]
- [[context-engineering]]
- [[learning-resources]]
- [[ai-safety-and-policy]]
- [[model-architectures]]
---
