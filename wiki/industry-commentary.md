---
# Industry Commentary & Trends

**Summary**: A running synthesis of hot takes, predictions, and meta-commentary from the AI/ML community (2024-2026): the year-by-year shift from chat to code to environments, the "vibe coding" debate, whether AI progress is over- or under-hyped, AI-for-science breakthroughs, and recurring cultural gripes about hype, performative learning, and eroding engineering fundamentals.

**Sources**: 2025-08-02-Andrej Karpathy-2024 everyone releasing their own Chat.md, 2025-09-11-Turing Post-.@karpathy is AI's favorite wandering na.md, 2026-01-01-Simon Willison-Here's my enormous round-up of everythin.md, 2025-10-25-Nathan Lambert-A new essay on the crazy, all or nothing.md, 2026-01-18-Armin Ronacher ⇌-Weekend thoughts on Gas Town, Beads, slo.md, 2025-06-29-Deedy-This 67 page AI report on how 300 execs.md, 2026-04-15-Paras Chopra-Today we open submissions for the Confer.md, 2026-04-16-Piotr Mazurek-deepdive into the economics of DeepSeek.md, 2026-03-16-张小珺 Xiaojun Zhang-和@sainingxie 一起挑战7小时播客！他刚和Yann LeCun踏上"世.md, 2026-04-15-Nikunj Kothari-Every time I see a tweet saying "I can v.md, 2026-03-05-Arnav Gupta-Biggest unsolved problem is this. The LL.md, 2026-02-28-Alexander Doria-This is probably the scariest post so fa.md, 2025-12-15-Steve the Beaver-cool but programming is already solved s.md, 2026-03-10-naren.io-Seriously, the engineers these days find.md, 2026-05-09-Garry Tan-Personal software is coming.md, 2026-01-27-Paras Chopra-[1] A Definition of AGI.md, 2026-06-05-Markus J. Buehler-We've made a breakthrough in self-evolvi.md, 2026-03-15-Arun 🌞-Tech guy in Australia adopts a rescue do.md, 2025-09-28-Julian Schrittwieser-As a researcher at a frontier lab I'm of.md, 2026-01-13-Sarah Catanzaro-Remember when I said test time training.md, 2025-12-22-will brown-the playbook.md, 2025-12-05-Branko-Our database won't scale..md, 2026-04-23-Thoughtful-Model shaping is still a craft of a few..md, 2026-01-24-ℏεsam-TLDR; open source built a better version.md, 2025-06-21-Ian Nuttall-while cluely spend that $15m on marketin.md, 2025-06-14-Niels Rogge-Cognition, the company behind Devin, ear.md, 2026-03-05-Rohit-RIP to n8n and Zapier agencies selling $.md, 2026-02-18-Ryan Carson-Wow, I guess 1.1 million of you found th.md, 2025-12-06-John F. Wu-New blog post..md, 2025-11-26-Valeriy M., PhD, MBA, CQF-A math degree is 1000x time more useful.md, 2026-03-23-Andrew Drozdov-Not so long ago, common interview qs wer.md, 2026-01-13-Steve Yegge-It's been 12 days since I dropped Gas To.md, 2025-08-04-Sachin-I couldn't have said this better - Ever.md, 2025-10-25-typedfemale-i keep seeing weird performative studyin.md, 2025-11-30-Eli-Has a single one of these people ever ac.md, 2025-05-07-Arpit Bhayani-The fomo of not building in AI is real..md, 2025-12-06-Nirant-I suspect the 70%ile often understimates.md, 2025-12-06-Mike Maples, Jr-This is one of the better takes on the A.md, 2025-11-30-Mahdi E Kahou-Kids, I know you think RL (Reinforcement.md, 2026-05-16-Deedy-The vibes in SF feel pretty frenetic rig.md

**Last updated**: 2026-06-15

---

This page collects the field's running self-commentary: where people thought it was heading, what they mocked, and which predictions aged well. Read it as opinion, not settled fact, and weighted by date — the takes move fast.

## The year-by-year arc: chat → code → environments

The single most-cited framing of recent AI history comes from Andrej Karpathy: "2024: everyone releasing their own Chat / 2025: everyone releasing their own Code" (source: 2025-08-02-Andrej Karpathy-2024 everyone releasing their own Chat.md). Turing Post extended the arc by synthesizing Karpathy's August 2025 posts into a roadmap: if 2024 was chat and 2025 is code, "maybe 2026 is environments" — for models *and* for the humans learning to work inside them (source: 2025-09-11-Turing Post-.@karpathy is AI's favorite wandering na.md). As of mid-2026 the "code" phase clearly arrived (see [[coding-agents]] and [[ai-coding-tools]]); the "environments" thesis is still an open prediction.

That same synthesis bundles several Karpathy threads worth knowing as recurring talking points (source: 2025-09-11-Turing Post-.@karpathy is AI's favorite wandering na.md):
- **LLMification of knowledge** — restructuring curricula as machine-legible training material: markdown exposition, problems as supervised fine-tuning pairs, exercises as RL environments. See [[synthetic-data]] and [[reinforcement-learning-for-llms]].
- **Eras of model learning** — pretraining was text, fine-tuning was conversation, RL is environments; Karpathy doubts humans learn through reward alone and gestures at memory distillation and context-driven updates as next paradigms (see [[pretraining]], [[fine-tuning]], [[distillation]]).
- **Coding in layers** — Cursor for intent, highlight-and-edit for tweaks, Claude/GPT-5 for large tasks; the new challenge is orchestrating layers without losing taste.
- **The problem of intent** — models default into "exam mode" (overthinking) when a user just wanted a glance; the missing piece is an intent channel.

For a comprehensive, dated retrospective rather than a Twitter thread, Simon Willison's third annual year-in-review, "The Year in LLMs (2025)," is the canonical reference — 26 sections covering the full year (source: 2026-01-01-Simon Willison-Here's my enormous round-up of everythin.md). It belongs in [[learning-resources]] and [[frontier-models]].

## Is AI progress over-hyped or under-hyped? (an unresolved tension)

The bookmarks contain a genuine, unresolved disagreement about where AI actually stands.

On the **under-hyped** side, Julian Schrittwieser — a frontier-lab researcher — argues "public discussions are unaware of current AI progress," and his September 2025 essay ("Failing to understand the exponential, again") summarizes recent gains and what to expect over the next 1-2 years (source: 2025-09-28-Julian Schrittwieser-As a researcher at a frontier lab I'm of.md). On the **bubble/skeptic** side, VC Mike Maples Jr. endorses a piece as "one of the better takes on the AI 'bubble'" — implying the bubble framing is at least worth taking seriously (source: 2025-12-06-Mike Maples, Jr-This is one of the better takes on the A.md). These two are not directly arguing with each other, but they stake out the opposite poles (exponential-and-underrated vs. bubble) that dominate the discourse; the wiki notes the contradiction rather than adjudicating it.

A more sober, insider counterweight to pure hype: Nathan Lambert's essay on the "all or nothing" work culture in AI warns of the looming human costs of overwork and the lack of a clear finish line — and he explicitly says he doesn't know how to fix it (source: 2025-10-25-Nathan Lambert-A new essay on the crazy, all or nothing.md). This connects to [[ai-labs-and-industry]] and [[ai-safety-and-policy]].

Deedy's widely-shared "vibes in SF" essay puts a human face on the same tension, describing the psychological climate of the AI boom as the worst outcome-divide he's seen: a ~10k-person group (early employees at Anthropic, OpenAI, xAI, Nvidia, Meta, plus founders) has hit $20M+ "retirement" wealth in ~5 years, while everyone outside — even those in good sub-$500k jobs — feels they can never get there (source: 2026-05-16-Deedy-The vibes in SF feel pretty frenetic rig.md). The consequences he lists: the corporate ladder feels like the wrong building to climb (founder vs. joining a frontier lab); a deep malaise about work, with "permanent underclass" talk especially among the young; middle managers paralyzed as their layer is hollowed out; and even the newly rich reporting a lack of purpose. He frames it as a societally transformative gold rush that psychologically torments people asking "am I going to make it?" — and notes it warps SF relative to the rest of the world. Treat as opinion/commentary, not fact. It is the lived-experience version of the [[career-and-interviews]] and job-displacement anxieties running through this page.

## The "vibe coding" debate

By late 2025 "vibe coding" had become both a movement and a punchline. The skeptical camp is loud:
- Steve the Beaver's sarcastic "programming is already solved so you can just vibe code this stuff right?" mocks uncritical AI-coding adoption (source: 2025-12-15-Steve the Beaver-cool but programming is already solved s.md).
- Nikunj Kothari offers the most-cited rebuttal: every time someone says "I can vibe code this in a weekend," he thinks of the Slack notification system. Simple workflows will get vibe-coded away, but "quality, depth and great systems will still have value and take time. You can't vibe code lessons" (source: 2026-04-15-Nikunj Kothari-Every time I see a tweet saying "I can v.md).
- naren.io laments engineers struggling with systems problems *even with an LLM beside them*, arguing "AI is supposed to raise the ceiling not lower the floor," and worries about a generation with "TikTok attention span and a huge cognitive debt" (source: 2026-03-10-naren.io-Seriously, the engineers these days find.md).

A concrete technical limit underlies the skepticism: Arnav Gupta names what he calls the biggest unsolved problem — LLMs "can only write more and more code, never delete code nor come up with simpler solutions" (source: 2026-03-05-Arnav Gupta-Biggest unsolved problem is this. The LL.md). This additive bias is a recurring critique of [[coding-agents]].

On the bullish side of the same trend, Ryan Carson declares "the age of the Code Factory is here" after a resource went viral with 1.1M views (source: 2026-02-18-Ryan Carson-Wow, I guess 1.1 million of you found th.md), and Steve Yegge's "Gas Town" agentic-coding release drew an "off the charts" response within 12 days (source: 2026-01-13-Steve Yegge-It's been 12 days since I dropped Gas To.md). Both feed into [[ai-coding-tools]] and [[agentic-workflows]].

The most thoughtful warning about the *downstream* effects comes from Armin Ronacher (Flask creator): AI-generated pull requests are flooding overwhelmed open-source maintainers, and "I don't think we're ready for our new powers we're wielding" (source: 2026-01-18-Armin Ronacher ⇌-Weekend thoughts on Gas Town, Beads, slo.md). This is the maintainer-side cost of the Code Factory and connects to [[open-source-projects]].

## "One person + a repo beats a billion-dollar company"

A populist theme runs through 2025-2026: individuals and open source outpacing incumbents.
- Ian Nuttall noted that while Cluely spent $15M on marketing videos, a random Reddit user open-sourced "the exact same product" (source: 2025-06-21-Ian Nuttall-while cluely spend that $15m on marketin.md).
- ℏεsam framed an open-source Siri-replacement as emblematic: "a dude and a repo fills in the cracks of billion dollar industries," noting Apple ($3.6T) "was sleeping on" it for years (source: 2026-01-24-ℏεsam-TLDR; open source built a better version.md).
- Rohit declared "RIP to n8n and Zapier agencies selling $49 workflows" now that the Google Workspace CLI plus OpenClaw can manage a workspace autonomously (source: 2026-03-05-Rohit-RIP to n8n and Zapier agencies selling $.md).

The flip side — what's *defensible* — is captured by Alexander Doria's "scariest post for any vertical SaaS": professionals are building model-assisted workflows and keeping their real moat, **judgment**, rather than technical expertise (source: 2026-02-28-Alexander Doria-This is probably the scariest post so fa.md). And Garry Tan's one-liner prediction, "Personal software is coming" (source: 2026-05-09-Garry Tan-Personal software is coming.md), is the optimistic version of the same idea — software tailored per-individual. These tie to [[ai-startups]] and [[founder-and-product-strategy]].

## Enterprise adoption: who's actually winning

For grounded data rather than vibes, Deedy summarized a 67-page report surveying 300+ execs at software startups ($10M-$1B+ revenue, e.g. Cursor, ElevenLabs, Sierra): OpenAI was the #1 enterprise model provider, with Claude second (source: 2025-06-29-Deedy-This 67 page AI report on how 300 execs.md). Note the date — this is a mid-2025 snapshot and provider rankings shift quickly, so treat it as likely partially outdated by 2026-06-06. See [[ai-labs-and-industry]].

## Inference economics as the new battleground

A maturing theme: serving cost, not just capability, decides who profits. Piotr Mazurek's deep-dive analyzes the economics of DeepSeek Sparse Attention (DSA) and how it affects profit margins when serving "Claude-Code-like products" at scale (source: 2026-04-16-Piotr Mazurek-deepdive into the economics of DeepSeek.md). This signals the discourse moving from "can the model do it" to "can you serve it profitably" — see [[inference-optimization]] and [[attention-mechanisms]].

## AI for science: from hype to concrete claims

Two bookmarks mark the AI-for-science narrative crossing from aspiration to specific results:
- A viral story: an Australian tech person used ChatGPT and AlphaFold to design a custom mRNA cancer vaccine for their rescue dog — sequencing the tumor DNA for $3,000, identifying drug targets, getting ethics approval, and reportedly shrinking the tumor (source: 2026-03-15-Arun 🌞-Tech guy in Australia adopts a rescue do.md). Read this one skeptically: it is a single unverified anecdote framed for maximum virality ("why aren't we doing this for humans?"), and the wiki flags it as **needing verification**.
- A peer-credentialed claim: MIT's Markus Buehler announced a "breakthrough in self-evolving AI scientists" moving from "search" to "principled discovery" — an AI that perceives shifts in the search space without human intervention (source: 2026-06-05-Markus J. Buehler-We've made a breakthrough in self-evolvi.md).

The institutional version of this trend: Paras Chopra (Lossfunk) opened submissions for the Conference for AI Scientists 2026, whose only rule is that "an AI system MUST be the primary author" — an explicit institutional bet that AI can drive scientific discovery, not just assist it (source: 2026-04-15-Paras Chopra-Today we open submissions for the Confer.md). For the research-paradigm shift these point to, see [[reasoning-models]] and [[research-reading]].

## Predictions that landed (and the people tracking them)

- Sarah Catanzaro called test-time training "the next big thing" and later confirmed "it's here," referencing a TTT release (source: 2026-01-13-Sarah Catanzaro-Remember when I said test time training.md) — a prediction that aged well; see [[reasoning-models]].
- The "world models" bet: Saining Xie left for AMI Labs to work on world models with Yann LeCun, documented in a 7-hour podcast (source: 2026-03-16-张小珺 Xiaojun Zhang-和@sainingxie 一起挑战7小时播客！他刚和Yann LeCun踏上"世.md). World models as the next frontier connects to [[model-architectures]] and [[multimodal-and-vision]].
- Paras Chopra circulated a formal "Definition of AGI" paper (source: 2026-01-27-Paras Chopra-[1] A Definition of AGI.md), reflecting renewed 2026 effort to pin down a term that had become rhetorically slippery.
- Mahdi Kahou's teaser "RL is cool, but this is cooler" (source: 2025-11-30-Mahdi E Kahou-Kids, I know you think RL (Reinforcement.md) is the kind of "next-paradigm-after-RL" gesture that mirrors Karpathy's own doubts about reward-only learning noted above.

## "Everyone should train their own model"

Sachin endorses Clement Delangue's argument that "every tech company can and should train their own DeepSeek R1, Llama or GPT-5, just like every tech company writes its own code (AI is no more than Software 2.0)," recommending the Ultra-Scale Playbook for ML research engineers (source: 2025-08-04-Sachin-I couldn't have said this better - Ever.md). This is an aspirational/contrarian take — most companies do *not* train frontier models — but it captures the "AI as software 2.0" framing. See [[distributed-training-and-systems]] and [[learning-resources]]. A related "still-a-rare-craft" counterpoint: Thoughtful argues model post-training is "a craft of a few," and a 20-hour FrontierSWE post-training benchmark on Tinker revealed **research intuition** as the real bottleneck — which AI agents will eventually democratize (source: 2026-04-23-Thoughtful-Model shaping is still a craft of a few..md). See [[rlhf-and-alignment]] and [[llm-evaluation]].

## Recurring cultural gripes

Several bookmarks are pure community sentiment, but they recur often enough to be signal:
- **Performative learning** — typedfemale calls out "performative studying content," noting that 85 days of GPU programming should not leave you taking 2 days to write a vector-add in Triton (source: 2025-10-25-typedfemale-i keep seeing weird performative studyin.md). See [[gpu-cuda-and-kernels]].
- **Headline-bait pundits** — Eli asks whether certain commentators "have ever actually done anything or is it just headline bait" (source: 2025-11-30-Eli-Has a single one of these people ever ac.md).
- **Build FOMO** — Arpit Bhayani's terse "the FOMO of not building in AI is real" (source: 2025-05-07-Arpit Bhayani-The fomo of not building in AI is real..md).
- **Competence vs. scale** — Branko's satire: a 40GB / 12-QPS database "won't scale" until you discover the real fix is 3 indexes and fixing N+1 queries — "you don't have a scaling problem, you have a competence problem" (source: 2025-12-05-Branko-Our database won't scale..md). Nirant echoes the fundamentals gap, noting the "70th-percentile often underestimates indexing by at least 5x... despite years of education" (source: 2025-12-06-Nirant-I suspect the 70%ile often understimates.md). Both reinforce naren.io's "raise the ceiling, don't lower the floor" worry above. See [[ai-engineering-practices]].
- **The satirical playbook** — will brown's tongue-in-cheek "all you need": Karpathy videos, Cursor + Claude Opus, "1940s French philosophy," and "7 years of algorithmic game theory" (source: 2025-12-22-will brown-the playbook.md) — a joke about the absurd breadth people claim is required.

## Learning, careers, and the eroding-fundamentals worry

A coherent worry thread runs across these takes: that AI is hollowing out genuine understanding.
- John F. Wu's blog post asks what learning even looks like in the LLM era, warning that AI **sycophancy** breeds overconfidence and that using LLMs for education risks "outsourcing our thinking" (source: 2025-12-06-John F. Wu-New blog post..md).
- Andrew Drozdov notes the shift in ML interview questions: once "write the equations for CNNs/RNNs/Transformers," now possibly "write a prompt to do autoresearch," pointing to Karpathy's autoresearch prompt (source: 2026-03-23-Andrew Drozdov-Not so long ago, common interview qs wer.md). See [[career-and-interviews]] and [[prompting-techniques]].
- Valeriy M. argues "a math degree is 1000x more useful than a CS degree" (source: 2025-11-26-Valeriy M., PhD, MBA, CQF-A math degree is 1000x time more useful.md) — a contrarian take that, combined with the autoresearch-interview shift, suggests the prized skills are migrating from coding mechanics toward [[math-foundations]] and judgment.

## Labs publicly contradicting each other

A piece of meta-commentary worth preserving: Niels Rogge flagged the irony that Cognition (makers of Devin) advised *against* building multi-agents, while Anthropic published "how we built our multi-agent research system" one day later (source: 2025-06-14-Niels Rogge-Cognition, the company behind Devin, ear.md). The two are not strictly contradictory — Cognition warns against multi-agent architectures for coding tasks while Anthropic describes a research-oriented system — but it's a clean example of frontier labs publicly disagreeing on agent design. See [[multi-agent-systems]] and [[llm-agents]].

## Related pages

- [[ai-coding-tools]]
- [[coding-agents]]
- [[ai-labs-and-industry]]
- [[frontier-models]]
- [[reasoning-models]]
- [[multi-agent-systems]]
- [[inference-optimization]]
- [[ai-startups]]
- [[career-and-interviews]]
- [[ai-engineering-practices]]
- [[learning-resources]]
- [[ai-safety-and-policy]]
