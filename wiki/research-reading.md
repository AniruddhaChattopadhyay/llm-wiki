---
# Research Papers & Reading

**Summary**: How practitioners read AI/ML papers efficiently, the reading lists and curated resources they rely on, the tools for discovering and tracking papers, and a running log of notable papers, surveys, and technical reports surfaced in the bookmarks.

**Sources**: 2024-05-07-keshav-til, Ilya sutskever gave john carmack th.md, 2024-05-25-adammaj-Here's the full repository of my effort,.md, 2024-06-14-Sophia Yang, Ph.D.-Great paper summarizing the prompt techn.md, 2024-12-11-martian-after spending many hours, it's finally.md, 2025-03-06-Abhinav Upadhyay-Everyone recommends reading research pap.md, 2025-04-03-Yuvraj Singh (smolhub.com)-Everyone use this tool to find relevant.md, 2025-04-30-Saurabh Kumar-Lilian's blogs are one of the biggest re.md, 2025-05-06-Paras Chopra-Interesting paper. httpst.cozAU33V9n.md, 2025-05-16-Dwarkesh Patel-.@huggingface papers forum is a great re.md, 2025-05-16-ℏεsam-Harvard's AI Research Experience free co.md, 2025-06-07-Paras Chopra-Strongly, strongly recommend reading thi.md, 2025-06-13-Rohan Paul-On arXiv, there's a 200+ page overview b.md, 2025-06-18-neural nets.-what are some good resources for quantiz.md, 2025-07-29-Bo-Finally, a 45 page literature review of.md, 2025-08-26-Fleetwood-Absolutely love posts like this by @Guan.md, 2025-09-04-nathan chen-some recent reads about ml that i've enj.md, 2025-09-06-Pramod Goyal-Definitely check out his other blogs. I.md, 2025-09-07-Pramod Goyal-Niche ML blogs (week 1) httpst.coVUE.md, 2025-09-09-Victor-This playlist on YouTube explains 96 mos.md, 2025-09-19-ℏεsam-We need more blog posts like this. We ne.md, 2025-10-01-Ellen Xu-Check out our work on RL exploration. It.md, 2025-10-02-himanshu-this is quite a based writeup by @johnsc.md, 2025-10-07-Pramod Goyal-My favorite thing to do, Dive deep into.md, 2025-10-11-λux-prof. jianlin's site is goldmine for res.md, 2025-10-13-kalomaze-@HoachuckJulien for example, Learning b.md, 2025-10-18-Mason Wang-(12) i felt like no one actually teache.md, 2025-10-29-juggernaut-heard somewhere that if you want to be g.md, 2025-11-26-Kangwook Lee-LLM as a judge has become a dominant way.md, 2025-12-04-Andrew Carr-Behold, the bible of code foundation mod.md, 2025-12-07-Anuja U-I made a Goodreads for academic papers!.md, 2025-12-07-James Campbell-everyone should go check out Paper Trail.md, 2025-12-08-Dwarkesh Patel-The Google Scholar PDF Reader extension.md, 2025-12-21-Rui Wang-The 2025 AI Engineer Reading List, by.md, 2025-12-28-KUNJ SHAH-Most people read research papers for ans.md, 2025-12-28-KUNJ SHAH-@prajdabre.md, 2026-01-02-stochasm-cannot express how impressedgrateful I.md, 2026-01-12-Arjun-Deep Delta Learning..md, 2026-01-17-Lucas Beyer (bl16)-Highly polished blogpost, reminiscent of.md, 2026-02-18-Yacine Mahdid-pro-tip you can fire up stardew on the s.md, 2026-02-19-Alex Wa-new blog! What methodologies do labs use.md, 2026-03-15-himanshu-based! my G @_xjdr just announced a coll.md, 2026-03-28-Philipp Schmid-Task for the next 2h hours, read.md, 2026-04-03-Deedy-This is the best blog post on LLM infere.md, 2026-04-07-surya-wrote an article breaking down the math.md, 2026-04-24-Lakshya A Agrawal-Thrilled to present GEPA as an Oral Talk.md, 2026-04-29-Lakshya A Agrawal-Excited to share that my ICLR 2026 Oral.md, 2026-05-05-Francesco Sacco-Just wrote a new high quality blog post.md, 2026-06-25-Aarno-Do yourself a favour.md, 2026-07-08-alphaXiv-Introducing the Global Researcher Map 🌎.md, 2026-07-15-Soham Ray-Research Trends at ICML 2026.md

**Last updated**: 2026-08-30

---

This page collects the meta-skill of staying current with AI research: how to *read* papers, *where* to find them, *how* to track them, and *which* notable papers, surveys, and technical reports the bookmarked community flagged. It is not about any one technique — for those, follow the topic links throughout.

## How to read papers efficiently

There is broad agreement that reading research papers is a learnable skill that most people are never explicitly taught. Abhinav Upadhyay notes that "everyone recommends reading research papers, but few talk about how to do it effectively," and frames it as a skill that gets easier with practice, sharing a method he learned from others rather than invented (source: 2025-03-06-Abhinav Upadhyay-Everyone recommends reading research pap.md). Mason Wang wrote a "5-minute" framework with the same motivation — "no one actually teaches you a good framework for how to read (ML) papers well + fast." His core thesis is filtering: because so many papers are weak, the skill is going through them quickly to triage, then revisiting only the good ones in depth (source: 2025-10-18-Mason Wang-(12) i felt like no one actually teache.md).

A recurring insight is that the *limitations* section is where the real value lives. KUNJ Shah argues "most people read research papers for answers; the real value is in their limitations," and built a tool ("gapminer") to mine those limitations and research gaps automatically (sources: 2025-12-28-KUNJ SHAH-Most people read research papers for ans.md; 2025-12-28-KUNJ SHAH-@prajdabre.md).

A complementary, deeper learning method is **replication**: juggernaut repeats the advice that "if you want to be great at a domain in ML, replicate old papers and try to exactly match the results table," demonstrating it by reimplementing the 2009 "The Graph Neural Network Model" (Scarselli et al.) from scratch for subgraph matching (linear non-positional GNN, 600 graphs, 5000 epochs) (source: 2025-10-29-juggernaut-heard somewhere that if you want to be g.md). For the surrounding skills — Git, Conda, PyTorch, W&B, AWS/Colab, and "reading AI papers" itself — Harvard's free AI Research Experience course book by Pranav Rajpurkar was recommended as an end-to-end primer on doing research (source: 2025-05-16-ℏεsam-Harvard's AI Research Experience free co.md).

A concrete curriculum built on this replication idea: go to a paper-ranking site, pull the "most cited" list, and read the top ~10 at 1–2 per week — for each, read, re-read, break it down, code it, and write it back — as a way to absorb the decade's most influential work (source: 2026-06-25-Aarno-Do yourself a favour.md).

One quality signal for papers themselves: stochasm expresses gratitude for authors who keep their papers updated over many revisions, treating a long revision history as a marker of a living, well-maintained contribution (source: 2026-01-02-stochasm-cannot express how impressedgrateful I.md).

## Reading lists and curated collections

The most-cited canonical list is **Ilya Sutskever's ~30 papers** ("30u30"), which he reportedly gave to John Carmack with the claim "if you really learn all of these, you'll know 90% of what matters today" (source: 2024-05-07-keshav-til, Ilya sutskever gave john carmack th.md). Note this list dates to roughly 2020 and was already several years old when surfaced in 2024 — it predates the reasoning-model and agentic eras, so it is foundational rather than current. That same list was folded into martian's 200+ ML resource compilation, which mixes blogs and research papers and includes the unsorted Ilya list; martian planned to read one paper per week (source: 2024-12-11-martian-after spending many hours, it's finally.md).

For a more current, practitioner-oriented list, swyx published the **"2025 AI Engineer Reading List"** of key papers for AI engineers (source: 2025-12-21-Rui Wang-The 2025 AI Engineer Reading List, by.md). As of late 2025 this supersedes the older Ilya list for anyone focused on applied/engineering work rather than first-principles deep learning. Other curated reads:

- A YouTube playlist covering 96 important NLP papers, spanning Word2Vec and attention through BERT, Transformers, and GPT-4 (source: 2025-09-09-Victor-This playlist on YouTube explains 96 mos.md). See [[transformers-architecture]], [[attention-mechanisms]], and [[embeddings-and-representations]].
- adammaj's repository reframing the history of deep learning around **7 constraints**, with conceptual/mathematical intuitions and implementations for each key paper (source: 2024-05-25-adammaj-Here's the full repository of my effort,.md). Relevant to [[deep-learning-fundamentals]].
- Personal weekend/weekly reading lists from nathan chen ("recent reads about ml") and juggernaut, the latter pointing to an autoresearch hackathon writeup, a LinkedIn/PyTorch extreme-scale optimization post, and a Jane Street "reverse-engineer our neural network" challenge (sources: 2025-09-04-nathan chen-some recent reads about ml that i've enj.md; 2026-06-02-juggernaut-some things i am reading this week out o.md).
- Yacine Mahdid's "background-listening" deep learning talks: test-time training for deep exploration (Jonas Hübotter), training large-scale video models (Dilara Gökay), and continual learning for foundation models (Ameya Prabhu) (source: 2026-02-18-Yacine Mahdid-pro-tip you can fire up stardew on the s.md). Touches [[reasoning-models]] and [[multimodal-and-vision]].

## Tools for finding, reading, and tracking papers

A small ecosystem of tools recurs in the bookmarks:

- **Allen Institute Paper Finder** (paperfinder.allen.ai) for discovering relevant papers via natural-language queries (source: 2025-04-03-Yuvraj Singh (smolhub.com)-Everyone use this tool to find relevant.md).
- **Hugging Face papers forum** for filtering the best AI papers of each month — Dwarkesh Patel uses it as his AI information pipeline and was looking for equivalents in other fields (source: 2025-05-16-Dwarkesh Patel-.@huggingface papers forum is a great re.md).
- **Google Scholar PDF Reader** Chrome extension, which Dwarkesh later recommended for reading any PDF (source: 2025-12-08-Dwarkesh Patel-The Google Scholar PDF Reader extension.md).
- **Paper Trails** — a "Goodreads for academic papers" (and blog posts, Substacks, LessWrong, etc.) built by Anuja U to make engaging with research feel personal and beautiful; endorsed by James Campbell as a thoughtfully designed replacement for dumping arXiv links into a Google Doc (sources: 2025-12-07-Anuja U-I made a Goodreads for academic papers!.md; 2025-12-07-James Campbell-everyone should go check out Paper Trail.md).
- **gapminer** — KUNJ Shah's tool for automatically mining limitations/research gaps from papers (source: 2025-12-28-KUNJ SHAH-@prajdabre.md).
- **alphaXiv Global Researcher Map** — a visual landscape of AI researchers; search authors, topics, or institutions and see who is behind the work (source: 2026-07-08-alphaXiv-Introducing the Global Researcher Map 🌎.md).

## Researcher blogs and lab writeups

Several bookmarks treat high-quality blogs as a first-class research source, sometimes more readable than the papers themselves:

- **Lilian Weng**'s ML blog, credited by Saurabh Kumar as a major reason he chose ML as a career; still actively written as of 2025 (source: 2025-04-30-Saurabh Kumar-Lilian's blogs are one of the biggest re.md).
- **Jianlin Su**'s site (of RoPE fame), called a "goldmine" for researchers and learners (source: 2025-10-11-λux-prof. jianlin's site is goldmine for res.md). See [[long-context-and-positional-encoding]].
- **Thinking Machines Lab** research blog, a favorite deep-dive resource for lab content (source: 2025-10-07-Pramod Goyal-My favorite thing to do, Dive deep into.md), including a "based" writeup by co-founder John Schulman (source: 2025-10-02-himanshu-this is quite a based writeup by @johnsc.md).
- Curated series of niche/high-quality ML blogs from Pramod Goyal ("Niche ML blogs week 1," plus a researcher whose blogs "can each be a topic of research") (sources: 2025-09-07-Pramod Goyal-Niche ML blogs (week 1) httpst.coVUE.md; 2025-09-06-Pramod Goyal-Definitely check out his other blogs. I.md).
- An open collection of AI research × methodology × systems blog posts announced by @_xjdr, praised as an open-research initiative (source: 2026-03-15-himanshu-based! my G @_xjdr just announced a coll.md).
- "Attractive Code for AI Research" by @akshitwt, a hyper-niche piece on writing clean, readable research code — held up as the kind of perspective-sharing the community needs more of (source: 2025-09-19-ℏεsam-We need more blog posts like this. We ne.md). Relevant to [[ai-engineering-practices]].
- Lucas Beyer flagged a "highly polished blogpost" as a craft benchmark for how research writeups should look (source: 2026-01-17-Lucas Beyer (bl16)-Highly polished blogpost, reminiscent of.md).
- A Fleetwood-recommended deep dive by Guangxuan Xiao on an unintuitive result that "challenges dogma" in ML (source: 2025-08-26-Fleetwood-Absolutely love posts like this by @Guan.md).
- Topic-specific explainer posts: Deedy called a post on LLM inference (10x latency, >1400 tok/s via speculative decode on 2GB-SRAM Corsair chips alongside a GPU running gpt-oss-120b) the best inference post of the year (source: 2026-04-03-Deedy-This is the best blog post on LLM infere.md) — see [[inference-optimization]]; surya wrote a math walkthrough of Google Research's TurboQuant with a concrete toy example (source: 2026-04-07-surya-wrote an article breaking down the math.md) — see [[quantization]]; and Francesco Sacco wrote "What is Curiosity? Mathematically?", formalizing intrinsic motivation (source: 2026-05-05-Francesco Sacco-Just wrote a new high quality blog post.md).

Note a contrast: blogs are praised both as more *accessible* than papers (Lilian Weng, Jianlin Su) and as original research in their own right (Pramod Goyal's "can each be a topic of research"). The bookmarks treat the blog/paper line as blurry rather than fixed.

## Surveys, overview books, and technical reports

Surveys and long overview documents recur as efficient on-ramps to a field. Note that surveys go stale fast — a 2024-era survey of any fast-moving area should be cross-checked against newer work:

- **"The Prompt Report"** — a survey cataloging 58 text-only prompting techniques (zero-shot, few-shot, thought generation, ensembling, self-criticism, decomposition), with sections on prompt engineering automation, answer engineering, agents, security (prompt injection, jailbreaking), and alignment; few-shot CoT performed best among the benchmarked methods (source: 2024-06-14-Sophia Yang, Ph.D.-Great paper summarizing the prompt techn.md). See [[prompting-techniques]] and [[chain-of-thought-prompting]].
- A **200+ page arXiv overview book** on AI and LLM fundamentals covering essentially the whole field (source: 2025-06-13-Rohan Paul-On arXiv, there's a 200+ page overview b.md).
- A nearly **200-page survey on code foundation models** and program synthesis paradigms, from over a dozen institutions with 1000+ references, dubbed "the bible of code foundation models" (source: 2025-12-04-Andrew Carr-Behold, the bible of code foundation mod.md). See [[coding-agents]].
- A **45-page literature review of text embedding models**, datasets, evaluation, and training methods (source: 2025-07-29-Bo-Finally, a 45 page literature review of.md). See [[embeddings-and-representations]] and [[vector-search]].
- A request, still partly open in the bookmarks, for good **quantization** resources/papers from @cneuralnetwork (source: 2025-06-18-neural nets.-what are some good resources for quantiz.md) — see [[quantization]].
- Alex Wa's blog distilling **7 open-weight model training reports** from frontier labs into one methodology overview (architecture, stability, optimizers, data curation, pre/mid/post-training, RL, safety) (source: 2026-02-19-Alex Wa-new blog! What methodologies do labs use.md). See [[pretraining]], [[open-models]], and [[ai-labs-and-industry]].
- Philipp Schmid's short report-reading list: Chroma Context-1, Cursor Composer 2, and Kimi K2.5 technical reports (source: 2026-03-28-Philipp Schmid-Task for the next 2h hours, read.md) — see [[frontier-models]] and [[ai-coding-tools]].

## Notable individual papers flagged

A scattering of specific papers the community singled out:

- **GEPA**, a prompt/agent optimization technique presented as an ICLR 2026 Oral (with the talk later posted to YouTube), explaining why it outperforms prior optimization methods (sources: 2026-04-24-Lakshya A Agrawal-Thrilled to present GEPA as an Oral Talk.md; 2026-04-29-Lakshya A Agrawal-Excited to share that my ICLR 2026 Oral.md). See [[prompting-techniques]] and [[agentic-workflows]].
- **ICML 2026** (Seoul): ~6,800 accepted papers, with every major lab in attendance. Soham Ray presented tau-bench papers there and wrote up research trends from the week (source: 2026-07-15-Soham Ray-Research Trends at ICML 2026.md). See [[llm-evaluation]] for Tau-Bench as an agent benchmark.
- **Set-RL** (Stanford), a framework that trains policies over *sets* of generations to quantify and preserve exploration/creativity diversity, addressing collapse in policy-gradient RL (source: 2025-10-01-Ellen Xu-Check out our work on RL exploration. It.md). See [[reinforcement-learning-for-llms]].
- **"Learning by Distilling Context"**, noted partly as a who's-who signal (author Ruiqi Zhong moved from Anthropic to Thinking Machines Lab) (source: 2025-10-13-kalomaze-@HoachuckJulien for example, Learning b.md). See [[distillation]] and [[context-engineering]].
- **"Deep Delta Learning"** by Yifan Zhang et al. (source: 2026-01-12-Arjun-Deep Delta Learning..md).
- A Michael Levin paper on biological intelligence/cognition that Paras Chopra "strongly, strongly" recommended reading multiple times and chasing the references (source: 2025-06-07-Paras Chopra-Strongly, strongly recommend reading thi.md), plus a second unlabeled paper he simply called "interesting" (source: 2025-05-06-Paras Chopra-Interesting paper. httpst.cozAU33V9n.md).

## Caveat: trust paper results carefully

Reading papers critically increasingly means scrutinizing their *evaluation* methodology. Kangwook Lee's preprint argues that LLM-as-a-judge — now a dominant evaluation method because it needs no fixed test set and handles non-unique answers — produces **biased win-rate estimates** whenever the judge is imperfect. If a judge is correct 80% of the time, the reported probability q relates to the true accuracy p by q = 0.2 + 0.6p, so the unbiased estimate is (q − 0.2)/0.6; correcting requires a calibration set to estimate the judge's error rates. The strong implication: many LLM-as-a-judge results from the past few years should be revisited, and cross-paper comparisons using different judges may be invalid (source: 2025-11-26-Kangwook Lee-LLM as a judge has become a dominant way.md). This is essential context for reading any recent eval-heavy paper — see [[llm-evaluation]].

## Related pages

- [[learning-resources]]
- [[deep-learning-fundamentals]]
- [[llm-evaluation]]
- [[prompting-techniques]]
- [[ai-engineering-practices]]
- [[reinforcement-learning-for-llms]]
- [[open-models]]
- [[frontier-models]]
- [[ai-labs-and-industry]]
- [[embeddings-and-representations]]
