---
id: "2047332440025321796"
author: "Aksel"
username: "@akseljoonas"
scraped_date: 2026-06-06
url: "https://x.com/akseljoonas/status/2047332440025321796"
tags: [twitter, bookmark]
---

# Tweet by Aksel (@akseljoonas)

This is crazy. ml-intern just passed the @huggingface internship test in 15 minutes.

The task: replicate a research baseline from a DeepMind paper on test-time compute scaling.

Here's what the agent did:

- Read the DeepMind paper, dug into Appendix E, picked the right scoring strategy (last-step PRM prediction, not min/product — matters a lot)

- Ran 16 solutions per problem through a reward model, grouped by final answer, summed scores, picked the winner

- Went from 45% → 65% accuracy. +20pp over greedy. Beat majority vote AND standard Best-of-N

- Generated 4 plots, pushed a full results dataset to the Hub, deployed a Docker Space on T4 GPU

The funniest part: it cited @lewtun's code snippet as a reference. The intern is already citing your bosses work to look good. 

It also wrote the README, documented every design decision with paper citations, and added a co-authorship note explaining exactly which parts it did.

here's everything it produced:
full docs: https://t.co/8NPAYbG5XM
trained model: https://t.co/XGpCzAXWUe
dataset: https://t.co/Rf6x2DD5F6
the take home test: https://t.co/h3fm7ZZqNw

![](https://pbs.twimg.com/media/HGmSrcoXYAAvnPF.jpg?format=jpg&name=large)

[View on X](https://x.com/akseljoonas/status/2047332440025321796) | [Open in Obsidian Webview](obsidian://x-bookmarks?url=https%3A%2F%2Fx.com%2Fakseljoonas%2Fstatus%2F2047332440025321796)
