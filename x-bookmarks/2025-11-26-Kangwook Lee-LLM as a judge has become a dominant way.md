---
id: "1993438649963164121"
author: "Kangwook Lee"
username: "@Kangwook_Lee"
scraped_date: 2026-06-06
url: "https://x.com/Kangwook_Lee/status/1993438649963164121"
tags: [twitter, bookmark]
---

# Tweet by Kangwook Lee (@Kangwook_Lee)

LLM as a judge has become a dominant way to evaluate how good a model is at solving a task, since it works without a test set and handles cases where answers are not unique.

But despite how widely this is used, almost all reported results are highly biased.

Excited to share our preprint on how to properly use LLM as a judge.

🧵

===

So how do people actually use LLM as a judge?

Most people just use the LLM as an evaluator and report the empirical probability that the LLM says the answer looks correct.

When the LLM is perfect, this works fine and gives an unbiased estimator.

If the LLM is not perfect, this breaks. 

Consider a case where the LLM evaluates correctly 80 percent of the time.

More specifically, if the answer is correct, the LLM says "this looks correct" with 80 percent probability, and the same 80 percent applies when the answer is actually incorrect.

In this situation, you should not report the empirical probability, because it is biased. Why?

Let the true probability of the tested model being correct be p.

Then the empirical probability that the LLM says "correct" (= q) is
q = 0.8p + 0.2(1 - p) = 0.2 + 0.6p

So the unbiased estimate should be
(q - 0.2) / 0.6

Things get even more interesting if the error pattern is asymmetric or if you do not know these error rates a priori.

===

So what does this mean?

First, follow the suggested guideline in our preprint.
There is no free lunch. You cannot evaluate how good your model is unless your LLM as a judge is known to be perfect at judging it.

Depending on how close it is to a perfect evaluator, you need a sufficient size of test set (= calibration set) to estimate the evaluator’s error rates, and then you must correct for them.

Second, very unfortunately, many findings we have seen in papers over the past few years need to be revisited.
Unless two papers used the exact same LLM as a judge, comparing results across them could have produced false claims. The improvement could simply come from changing the evaluation pipeline slightly. A rigorous meta study is urgently needed.

===

tldr:

(1) Almost all LLM-as-a-judge evaluations in the past few years were reported with a biased estimator.

(2) It is easy to fix, so wait for our full preprint.

(3) Many LLM-as-a-judge results should be taken with grains of salt.

Full preprint coming in a few days, so stay tuned!

Amazing work by my students and collaborators.
@chungpa_lee @tomzeng200 @jongwonjeong123 and @jysohn1108

![](https://pbs.twimg.com/media/G6odbiqXwAAVAJ4.png?format=jpg&name=large)
![](https://pbs.twimg.com/media/G6odg7mWwAAOhEn.jpg?format=jpg&name=large)
![](https://pbs.twimg.com/media/G6od2DNXIAA5TOQ.jpg?format=jpg&name=large)

[View on X](https://x.com/Kangwook_Lee/status/1993438649963164121) | [Open in Obsidian Webview](obsidian://x-bookmarks?url=https%3A%2F%2Fx.com%2FKangwook_Lee%2Fstatus%2F1993438649963164121)
