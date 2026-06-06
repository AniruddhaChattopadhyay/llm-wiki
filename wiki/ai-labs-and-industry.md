---
# AI Labs & Industry News

**Summary**: A running record of frontier and open AI labs (Anthropic, OpenAI, Google/DeepMind, Meta FAIR, Mistral, Moonshot/Kimi, Cerebras, Black Forest Labs and others), their launches, hiring, community programs, and the macro debates around compute, the AI "bubble," and what enterprises actually use.

**Sources**: 2024-08-01-Black Forest Labs-We are excited to announce the launch of.md, 2025-05-19-Percy Liang-What would truly open-source AI look lik.md, 2025-06-29-Deedy-This 67 page AI report on how 300 execs.md, 2025-06-30-Omar Sanseviero-Open Models Meetup in Bangalore! 🥳.md, 2025-07-13-Wu Haoning-I joined Kimi the same day R1 released..md, 2025-07-13-熊师傅 weight decay 了吗-some of my own thoughts and opinions beh.md, 2025-08-29-Saining Xie-good question... thinking back to pre-LL.md, 2025-09-04-Max Mynter-Today I signed with @MistralAI as a Rese.md, 2025-09-26-Max Mynter-You asked, I deliver (2 weeks late)..md, 2025-10-06-Elliot Arledge-80 min interview with Cerebras CEO @andr.md, 2025-12-06-Mike Maples, Jr-This is one of the better takes on the A.md, 2026-01-30-Anthropic-For more details on this research, see t.md, 2026-03-01-Peter Agboola-Anthropic has launched free courses to m.md, 2026-03-07-Claude-We're launching Claude Community Ambassa.md, 2026-03-16-张小珺 Xiaojun Zhang-和@sainingxie 一起挑战7小时播客！他刚和Yann LeCun踏上"世.md, 2026-03-19-invisible-OpenAI is giving away $1,000,000 in free.md, 2026-03-31-Chaofan Shou-Claude code source code has been leaked.md, 2026-04-04-Anjney Midha-Stanford @CS153Systems, Week 1 (Full Le.md, 2026-05-18-Samira Khan-How to land a job at a frontier lab.md, 2026-05-18-Vlad Feinberg-How to land a job at a frontier lab.md, 2026-05-22-Raytar-I was definitely the first prompt engin.md, 2026-06-02-Thariq-been asking others at Anthropic how they.md

**Last updated**: 2026-06-06

---

This page tracks who the major labs are, how they compete, and the recurring industry debates (compute scarcity, the funding "bubble," open vs. closed development). It is a companion to [[frontier-models]] (specific model releases) and [[open-models]] (open-weight ecosystem), and connects to [[scaling-laws]] and [[ai-startups]].

## The competitive landscape (who's winning enterprise)

The clearest market data point in the archive comes from a 67-page report surveying 300+ executives at software startups with revenue between $10M and $1B+ (named examples include Cursor, ElevenLabs, and Sierra). The headline finding: OpenAI is still the #1 model provider in the enterprise, with Anthropic's Claude in second place (source: 2025-06-29-Deedy-This 67 page AI report on how 300 execs.md). This is a mid-2025 snapshot of buyer preference among AI-native companies, not a measure of raw model quality; see [[llm-evaluation]] and [[frontier-models]] for capability comparisons. Note this is the only quantitative market-share data point in this archive, so treat the OpenAI-then-Anthropic ranking as a single-survey signal rather than a settled fact.

## Frontier labs and their cultures

Several sources offer windows into how the major Western labs operate and hire. A nostalgic thread from Saining Xie recalls pre-LLM (pre-2019) on-site interviews across the big labs (source: 2025-08-29-Saining Xie-good question... thinking back to pre-LL.md):

- **DeepMind** ("old DeepMind") ran brutal 2-hour "quizzes" of 100+ math/stats/ML concept questions.
- **Meta FAIR** felt like an academic interview with light coding; the highlight was discussing vision research with Piotr Dollár, Ross Girshick, and Kaiming He.
- **Google Brain/Research** was similar, with Noam Shazeer as a coding interviewer who "kept it simple" with a two-pointer question while they discussed applying the Transformer to point-cloud (visual) data — a topic almost nobody cared about at the time (see [[transformers-architecture]]).
- **OpenAI** (2018) was the most memorable: whiteboard coding, a research talk, and a ~5-hour session in a tiny room solving an RL problem (variance collapse in cross-entropy methods) from a self-contained, handwritten problem description by John Schulman, where the candidate was expected to learn, research, solve, write up, and present (see [[reinforcement-learning-for-llms]]).

This is a 2025 reminiscence about 2018-era practice and is explicitly outdated as a guide to current hiring — Xie himself wonders aloud whether such interviews "still happen anywhere" (source: 2025-08-29-Saining Xie-good question... thinking back to pre-LL.md). For current advice, see the "Working at a lab" section below.

## New labs and notable spinouts

The archive captures several lab launches and founder moves:

- **Black Forest Labs** launched in August 2024 with a mission to build state-of-the-art generative deep-learning models for media, emphasizing creativity, efficiency, and diversity (source: 2024-08-01-Black Forest Labs-We are excited to announce the launch of.md). It is the team behind the FLUX image models; see [[image-generation]].
- **AMI Labs** is a new world-models startup co-founded by Yann LeCun (after his long tenure at Meta FAIR) with Saining Xie as chief scientist; the venture was framed as LeCun's "world model" bet and Xie's "escape from Silicon Valley" (recorded in Brooklyn, February 2026) (source: 2026-03-16-张小珺 Xiaojun Zhang-和@sainingxie 一起挑战7小时播客！他刚和Yann LeCun踏上"世.md). The same source names Xie's formative influences — Hou Xiaodi (侯晓迪), Kaiming He, Yann LeCun, and Fei-Fei Li. World models relate to [[model-architectures]] and [[multimodal-and-vision]].
- **Moonshot AI (Kimi)** appears through two insider posts around the launch of its **K2** model in July 2025. One employee notes they joined Kimi "the same day [DeepSeek] R1 released" and points to a colleague's blog reflecting the team's mindset (source: 2025-07-13-Wu Haoning-I joined Kimi the same day R1 released..md); a Kimi technical insider (handle "熊师傅", @bigeagle_xd) shares "thoughts and opinions behind k2" (source: 2025-07-13-熊师傅 weight decay 了吗-some of my own thoughts and opinions beh.md). The DeepSeek R1 reference situates Kimi within the wave of Chinese labs racing on reasoning models; see [[reasoning-models]], [[open-models]], and [[frontier-models]].
- **Mistral AI** continues hiring research engineers — Max Mynter announced signing there in September 2025 (source: 2025-09-04-Max Mynter-Today I signed with @MistralAI as a Rese.md).

## Open development: beyond open weights

Percy Liang argues that "truly open-source AI" should go beyond open weights and even open code/data to **open development** — making the entire research and development process public, with anyone able to contribute. This is the thesis behind **Marin**, described as an "open lab" (source: 2025-05-19-Percy Liang-What would truly open-source AI look lik.md). This is a stronger definition than the prevailing one in [[open-models]], where "open" usually means released weights (and sometimes data). The contrast: most "open" model releases are open *artifacts*; Marin proposes open *process*.

The open-model community also organizes in person — e.g. an Open Models Meetup in Bangalore featuring speakers from Google DeepMind's **Gemma** team and open-source contributors (source: 2025-06-30-Omar Sanseviero-Open Models Meetup in Bangalore! 🥳.md). Gemma is Google's open-weight family; see [[open-models]].

## Compute, scaling, and the macro picture

A Stanford CS153 (Week 1) lecture by Anjney Midha lays out why compute is the central industry constraint. Its framing: "AI Scaling, Bottlenecks, and Why Compute Isn't a Commodity Yet." Key points from the lecture outline (source: 2026-04-04-Anjney Midha-Stanford @CS153Systems, Week 1 (Full Le.md):

- A **four-bottlenecks framework** for AI progress, with the claim that "empirical proof matters" and that scaling is *predictable* (connecting directly to [[scaling-laws]]).
- A distinction between **verifiable vs. fuzzy progress** — echoing the broader theme that RL works best where rewards are checkable (see [[reinforcement-learning-for-llms]] and [[reasoning-models]]).
- A **CapEx explosion** in big tech and the argument that **chips aren't commodities**, leading to the conclusion of ongoing **compute scarcity**. Hardware specifics belong in [[gpu-cuda-and-kernels]] and [[distributed-training-and-systems]].

On the hardware side, Cerebras CEO Andrew Feldman gave an 80-minute interview on AI hardware and industry direction (source: 2025-10-06-Elliot Arledge-80 min interview with Cerebras CEO @andr.md) — Cerebras builds wafer-scale accelerators positioned against the GPU incumbents discussed in [[inference-optimization]].

The financing climate is contested: a VC (Mike Maples, Jr.) flags a linked article as "one of the better takes on the AI 'bubble'" as of December 2025, without taking a clear side himself (source: 2025-12-06-Mike Maples, Jr-This is one of the better takes on the A.md). The "bubble" debate is covered further in [[industry-commentary]] and [[ai-startups]]. Note an implicit tension: Midha's lecture argues compute scarcity and predictable scaling justify the CapEx surge (source: 2026-04-04-Anjney Midha-Stanford @CS153Systems, Week 1 (Full Le.md), while the bubble discourse questions whether that spend is sustainable (source: 2025-12-06-Mike Maples, Jr-This is one of the better takes on the A.md) — the archive surfaces both framings without resolving them.

## Anthropic: research, community, and ecosystem

Anthropic is the most-represented single lab in this slice of the archive, mostly through community and ecosystem moves in 2026:

- **Free courses with certificates** at no cost, on Anthropic's course platform (source: 2026-03-01-Peter Agboola-Anthropic has launched free courses to m.md) — see [[learning-resources]].
- **Claude Community Ambassadors**, a program inviting builders anywhere to lead local meetups and partner with the team (source: 2026-03-07-Claude-We're launching Claude Community Ambassa.md).
- A research publication promoted via the @AnthropicAI account, linking to a full paper (no further detail captured in the bookmark) (source: 2026-01-30-Anthropic-For more details on this research, see t.md). Anthropic's research themes are tracked in [[rlhf-and-alignment]] and [[ai-safety-and-policy]].
- An interview with **Alex Albert**, described as Anthropic's (and possibly the world's) first prompt engineer, arguing that Claude's personality is *trained from the inside* rather than imposed by a system prompt — i.e., character is a deeper trained characteristic, not just [[prompt-patterns-and-system-prompts]] text (source: 2026-05-22-Raytar-I was definitely the first prompt engin.md). This intersects with [[rlhf-and-alignment]] and the notion of model "character."
- An internal practice anecdote from Thariq: how Anthropic staff (specifically Suzanne) stay up to date with Claude's development and ongoing work (source: 2026-06-02-Thariq-been asking others at Anthropic how they.md).

On the product side, **Claude Code's source code was inadvertently leaked** via a map (source-map) file published to the npm registry, with the recovered code linked publicly (source: 2026-03-31-Chaofan Shou-Claude code source code has been leaked.md). See [[claude-code]] for the tool itself.

## OpenAI: recruiting through challenges

OpenAI ran a recruiting-flavored competition called the **Parameter Golf challenge**: $1,000,000 in free compute on offer, with the task of training the best AI model that fits in 16 MB, given 10 minutes on 8×H100s, over a 4-week window; top performers also get recruited to OpenAI (source: 2026-03-19-invisible-OpenAI is giving away $1,000,000 in free.md). This is a constrained-budget training problem touching [[quantization]], [[distillation]], and [[distributed-training-and-systems]] — and a notable hiring funnel in its own right.

## Working at a lab (hiring and careers)

Multiple sources converge on the recurring question of how to break into a frontier lab. Vlad Feinberg published a widely shared blog post titled "How to land a job at a frontier lab" (vladfeinberg.com, dated 2026-05-10) (source: 2026-05-18-Vlad Feinberg-How to land a job at a frontier lab.md), independently amplified the same day by Samira Khan (source: 2026-05-18-Samira Khan-How to land a job at a frontier lab.md). Separately, Max Mynter wrote up "what I did over the last 18 months to sign as a research engineer at a foundation model lab" after joining Mistral (source: 2025-09-26-Max Mynter-You asked, I deliver (2 weeks late)..md; 2025-09-04-Max Mynter-Today I signed with @MistralAI as a Rese.md). For interview-prep detail and the rest of these career resources, see [[career-and-interviews]] and [[learning-resources]].

## What's likely outdated as of 2026-06-06

- The OpenAI-then-Anthropic enterprise ranking is a mid-2025 survey snapshot and may have shifted (source: 2025-06-29-Deedy-This 67 page AI report on how 300 execs.md).
- Saining Xie's interview reminiscence describes 2018-era lab hiring and is explicitly nostalgic, not current practice (source: 2025-08-29-Saining Xie-good question... thinking back to pre-LL.md).
- The Kimi/K2 insider posts (July 2025) predate later model generations; K2 should be cross-checked against newer entries in [[frontier-models]] (source: 2025-07-13-熊师傅 weight decay 了吗-some of my own thoughts and opinions beh.md).

## Related pages

- [[frontier-models]]
- [[open-models]]
- [[scaling-laws]]
- [[ai-startups]]
- [[industry-commentary]]
- [[reasoning-models]]
- [[reinforcement-learning-for-llms]]
- [[image-generation]]
- [[claude-code]]
- [[career-and-interviews]]
- [[learning-resources]]
- [[rlhf-and-alignment]]
- [[gpu-cuda-and-kernels]]
- [[transformers-architecture]]
---
