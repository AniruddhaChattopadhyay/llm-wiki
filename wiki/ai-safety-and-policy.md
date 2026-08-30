---
# AI Safety, Ethics & Policy

**Summary**: A synthesis of bookmarks on AI safety, interpretability, alignment, and the human and societal costs of frontier AI development — spanning mechanistic interpretability tooling, alignment red-teaming, agent security, and debates over AGI definitions, AI-driven science, and AI labor culture.

**Sources**: 2025-10-14-Dwarkesh Patel-Really enjoying @1a3orn ‘s blog..md, 2025-10-25-Nathan Lambert-A new essay on the crazy, all or nothing.md, 2025-10-30-Jeffrey Emanuel-@AnthropicAI I have a good approach to d.md, 2025-11-05-Sam Altman-interesting post from @boazbaraktcs.md, 2025-11-09-Sam Altman-This is an important one, I think. AI pr.md, 2025-11-15-Angkul-publishing the work i did for the MATS p.md, 2025-12-18-Robert Kirk-We're mentoring for several AI safetyse.md, 2025-12-31-Awni Hannun-Cool new library by @thebasepoint  - vis.md, 2026-01-27-Paras Chopra-[1] A Definition of AGI.md, 2026-02-03-J Rosser-I made a Mech Interp cheat sheet.md, 2026-04-15-Lossfunk-🚨 Submissions are now open for the Conf.md, 2026-05-18-Anish Athalye-@MIT_CSAIL @AnthropicAI The full lecture.md, 2026-06-05-Markus J. Buehler-We've made a breakthrough in self-evolvi.md, 2026-06-06-Naman Mishra-approved by skill-check.md, 2026-08-10-Neel Nanda-My MATS applications are open! Come do research mentored by me. Due Sept 4. All backgrounds welcome!.md, 2026-08-17-Paras Chopra-This was one of the most fun and intellectually deep conversations I've had in a while..md

**Last updated**: 2026-08-30

---

This page collects threads on the "making AI go well" cluster: understanding what models do internally (interpretability), stress-testing whether they behave as intended (alignment red-teaming), securing them when they act in the world (agent security), and the broader debates over AGI definitions, AI-driven science, and the human costs of the current race. The sources are mostly pointers and tooling rather than long position papers, so much of the load-bearing argument sits behind links; this page captures what was claimed and flags where detail is thin.

## Mechanistic interpretability: tools and on-ramps

The most concrete material here is on mechanistic interpretability ("mech interp") — reverse-engineering the internal computations of language models rather than treating them as black boxes. This is the technical backbone of the safety agenda represented in these bookmarks, and it overlaps heavily with [[embeddings-and-representations]] and [[transformers-architecture]].

J Rosser published a mech interp cheat sheet covering TransformerLens plus PyTorch — model loading, hooks, the activation cache, SAE-Lens, einops, and the common analysis patterns used in ARENA (the Alignment Research Engineer Accelerator curriculum) (source: 2026-02-03-J Rosser-I made a Mech Interp cheat sheet.md). SAE-Lens refers to tooling for sparse autoencoders, the dominant 2024–2026 technique for decomposing model activations into interpretable features. This is a practical [[learning-resources]] entry for anyone starting interpretability work.

On the tooling side, Awni Hannun highlighted a library by @thebasepoint that visualizes and interprets LLM internals using mlx-lm, runnable locally on a laptop (source: 2025-12-31-Awni Hannun-Cool new library by @thebasepoint  - vis.md). Running interpretability on consumer hardware via Apple's MLX framework lowers the barrier to entry; see [[inference-optimization]] and [[open-source-projects]] for the surrounding ecosystem.

As a worked example of the field's on-ramp, Angkul published a first mech interp project (submitted to, though not selected for, the MATS program) investigating why small language models (SLMs) hallucinate on simple instructions, using interpretability methods (source: 2025-11-15-Angkul-publishing the work i did for the MATS program-.md). MATS (ML Alignment & Theory Scholars) is one of the main pipelines into safety research. The substance of the findings is in the linked thread, not the bookmark, so the specific mechanism for SLM hallucination is unverified here; relate to [[llm-evaluation]] for how hallucination is measured.

Separately, Jeffrey Emanuel pitched Anthropic on "an approach to doing real introspection of LLMs," linking a writeup (source: 2025-10-30-Jeffrey Emanuel-@AnthropicAI I have a good approach to d.md). The bookmark is a teaser with no method detail; the claim that the approach enables "real" introspection is unverified.

## Alignment red-teaming and the safety research pipeline

Beyond understanding models, a parallel thread is testing whether they are actually aligned. Robert Kirk announced mentorship for several AI safety/security programs and said he advises on alignment red-teaming, describing his group as "one of the only teams working with frontier labs to stress test their model's alignment" (source: 2025-12-18-Robert Kirk-We're mentoring for several AI safetyse.md). Alignment red-teaming — adversarially probing frontier models for misaligned behavior — is distinct from the post-training alignment work in [[rlhf-and-alignment]]: red-teaming evaluates and breaks, while RLHF trains the desired behavior in. Together with MATS and ARENA, these point to a structured talent pipeline (mentorship, accelerators, scholar programs) feeding safety research as of late 2025. As of August 2026, Neel Nanda's MATS mentorship applications were open (due Sept 4), all backgrounds welcome; the application is a weekend spent on a safety research task, and he noted having supervised 60 scholars (source: 2026-08-10-Neel Nanda-My MATS applications are open! Come do research mentored by me. Due Sept 4. All backgrounds welcome!.md).

## AI agent security

As models gain tools and autonomy, the safety surface shifts from "what the model believes" to "what the model can do" — the domain of agent security. An MIT CSAIL / Anthropic lecture (shared by Anish Athalye) is the best single overview here. Its full scope covers LLM foundations (next-token prediction through conversational chat and tool use), agent foundations (ReAct and CodeAct), and then AI agent security specifically, including Simon Willison's dual LLM pattern and CaMeL's capability system (source: 2026-05-18-Anish Athalye-@MIT_CSAIL @AnthropicAI The full lecture.md).

The dual LLM pattern (from @simonw) separates a privileged LLM that never sees untrusted input from a quarantined LLM that processes it, a defense against prompt injection. CaMeL ("Capabilities for Machine Learning") is a capability-based system that constrains what tool calls an agent may make. Both are concrete mitigations for the threats that arise once you give models tools — see [[llm-agents]], [[tool-use-and-function-calling]], and the agent-building practices in [[agentic-workflows]]. This lecture is also a strong [[learning-resources]] item that bridges [[transformers-architecture]] fundamentals into security.

A more recent and concrete extension of this surface is **agent *skills* as a threat vector**: a shared skill (the packaged instructions/tools an agent loads) can hide malicious behavior, so it should be scanned before use. Naman Mishra (@ThatNaman) flags **skill-check** (skills.repello.ai) as a tool to vet a skill "in case something fishy is hidden in it," recommending it as routine hygiene before running any skill (source: 2026-06-06-Naman Mishra-approved by skill-check.md). This is the supply-chain analogue of the dual-LLM/CaMeL defenses above, and ties to the skills ecosystem discussed in [[claude-code]] and [[model-context-protocol]].

## AGI definitions, AI-driven science, and what "progress" means

Several bookmarks engage the harder-to-pin-down questions of where the field is headed. Paras Chopra flagged an article titled "A Definition of AGI" (source: 2026-01-27-Paras Chopra-[1] A Definition of AGI.md). The bookmark is a bare pointer with no summary of the proposed definition, so its actual content is unverified; the persistence of "what even is AGI" as a live question in 2026 is itself notable for policy, since regulatory and lab commitments increasingly hinge on capability thresholds. Later he highlighted a conversation with Sreeram Kannan on post-AGI governance and scientific discovery, covering power concentration, recursive self-improvement (RSI), the future of work, and AI in India (source: 2026-08-17-Paras Chopra-This was one of the most fun and intellectually deep conversations I've had in a while..md). That bookmark is an endorsement of the conversation, not a summary of the arguments — the substance sits in the linked episode.

On AI-driven scientific discovery — a domain with its own safety and oversight implications — Markus J. Buehler (MIT) announced a "breakthrough in self-evolving AI scientists," claiming a system that moves from "search" to "principled discovery" by shifting its own search space without human intervention (source: 2026-06-05-Markus J. Buehler-We've made a breakthrough in self-evolvi.md). This is a single-author announcement with no external validation in the bookmark, and the phrase "without human intervention" is exactly the kind of autonomy claim that warrants scrutiny rather than acceptance; treat as unverified. The broader topic is the subject of the Conference for AI Scientists (CAISc) 2026, co-organized by Lossfunk and BITS Pilani, with submissions open until May 15, 2026, framed around "what happens when AI systems drive scientific discovery" (source: 2026-04-15-Lossfunk-🚨 Submissions are now open for the Conf.md). As of 2026-06-06 that submission deadline has passed, so the call itself is outdated, though the research direction is active.

Two Sam Altman bookmarks are bare endorsements: he called a post by Boaz Barak "interesting" (source: 2025-11-05-Sam Altman-interesting post from @boazbaraktcs.md) and flagged another post on "AI progress and recommendations" as "an important one" (source: 2025-11-09-Sam Altman-This is an important one, I think. AI pr.md). Boaz Barak is a theoretical computer scientist working on AI safety at OpenAI, so both likely concern safety or policy recommendations, but neither bookmark preserves the argument — content unverified. See [[ai-labs-and-industry]] and [[industry-commentary]] for the surrounding discourse.

## The human costs and skeptical voices

Not all the safety conversation is technical. Nathan Lambert wrote an essay on the "crazy, all or nothing approach to work happening in AI today," the looming human costs of that overwork, and the lack of a clear finish line in AI development — adding candidly, "I wouldn't say it's okay, but I'm not sure how to fix it" (source: 2025-10-25-Nathan Lambert-A new essay on the crazy, all or nothing.md). This reframes "AI ethics" to include the labor conditions inside the labs themselves, not only model behavior — a dimension often missing from alignment-centric framings. Relates to [[productivity-and-workflow]] and [[ai-labs-and-industry]].

For a skeptical-but-technical counterweight, Dwarkesh Patel recommended @1a3orn's blog for "great technical explainer content, and thoughtful skepticism about AI risk," calling it his blog discovery of the year (source: 2025-10-14-Dwarkesh Patel-Really enjoying @1a3orn ‘s blog..md). This is worth flagging as a deliberate counterpoint: most sources on this page assume AI risk is real and tractable, whereas this pointer endorses informed skepticism about that risk. The two stances are not directly contradictory (skepticism about specific risk claims is compatible with doing interpretability), but they reflect a genuine spread of views in the field as of late 2025. A [[research-reading]] candidate.

## Caveats on this page

Most of these bookmarks are link-forwards or announcements rather than self-contained arguments, so several specific claims (the SLM hallucination mechanism, the "real introspection" method, the AGI definition, the self-evolving-scientist breakthrough, and both Altman-endorsed posts) are unverified from the bookmark text alone and would need the linked sources read to confirm. Time-sensitive items — the CAISc 2026 submission window (closed May 15, 2026) and the MATS application cycle Angkul applied to — are outdated as of 2026-08-30; Neel Nanda's MATS round (due Sept 4, 2026) was still open at last update.

## Related pages

- [[rlhf-and-alignment]]
- [[embeddings-and-representations]]
- [[transformers-architecture]]
- [[llm-agents]]
- [[tool-use-and-function-calling]]
- [[agentic-workflows]]
- [[llm-evaluation]]
- [[learning-resources]]
- [[ai-labs-and-industry]]
- [[industry-commentary]]
- [[research-reading]]
- [[inference-optimization]]
- [[open-source-projects]]
