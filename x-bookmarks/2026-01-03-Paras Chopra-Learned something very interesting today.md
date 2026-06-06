---
id: "2007334211469144133"
author: "Paras Chopra"
username: "@paraschopra"
scraped_date: 2026-06-06
url: "https://x.com/paraschopra/status/2007334211469144133"
tags: [twitter, bookmark]
---

# Tweet by Paras Chopra (@paraschopra)

Learned something very interesting today!

Random projections of a non-linearly separable data onto high dimensional spaces is enough to make it linearly separable.

Consider a dataset like XOR that you can't linearly separate. Now, if you project each 2D point onto a D (=50) dimensional space using *randomly* initialised basis vectors, each direction creates a tiny difference between the classes (e.g. gives 51-52% accuracy) because expectation of two classes differs slightly when randomly projected.

So each randomly projected feature becomes a tiny discriminator and when you aggregate it over 20-50 such discriminators, a linear classifier is able to separate them perfectly by simply learning how much to weigh each feature.

One intriguing possibility of this is that we're able to train deep networks because random projections make most of the data already separable, making the job of gradient descent easy.

![](https://pbs.twimg.com/media/G9t7096agAAmEoW.png?format=jpg&name=large)

[View on X](https://x.com/paraschopra/status/2007334211469144133) | [Open in Obsidian Webview](obsidian://x-bookmarks?url=https%3A%2F%2Fx.com%2Fparaschopra%2Fstatus%2F2007334211469144133)
