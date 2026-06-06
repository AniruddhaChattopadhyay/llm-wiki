---
id: "1775139142948552748"
author: "Gustavo Cid"
username: "@_cgustavo"
scraped_date: 2026-06-06
url: "https://x.com/_cgustavo/status/1775139142948552748"
tags: [twitter, bookmark]
---

# Tweet by Gustavo Cid (@_cgustavo)

I used to beg LLMs for structured outputs. 

Most of the time, they understood the job and returned valid JSONs. However, around ~5% of the time, they didn't, and I had to write glue code to avoid breaking downstream modules of my system.

Then, I found @jxnlco's instructor. instructor is a zero-cost abstraction that works by leveraging OpenAI's function calling. The steps are:

1. patch the OpenAI client with instructor.
2. define the Pydantic model for the output I expect.
3. pass the Pydantic model as an extra kwarg to my OpenAI call.

Once that's done, instructor guarantees that what I get back is a valid instance of the Pydantic model. I no longer need to write code to handle the unsuccessful cases. 

Another benefit I found of using instructor is that it is a much better way to organize my prompts. I can keep information close to the source, with doctrings, field descriptions, and examples.

The example in the screenshot is simple. However, I'm using instructor to manage close to 100 different Pydantic models, each with 3-5 layers of nested objects. And guess what? It works.

For some complex objects, though, the LLM violates some constraints on the first try. instructor also has a retry mechanism. If a constraint is violated, it sends another request to the LLM with part of the stack trace, so that the LLM can correct the output, as in the screenshot below (traces in @openlayerco).

Overall, I'm pretty satisfied with using instructor, and it solved a major issue for us. Also, excited that instructor 1.0.0 just released!

![](https://pbs.twimg.com/media/GKKPoq_WoAA0YRb.jpg?format=jpg&name=large)
![](https://pbs.twimg.com/media/GKKPoq-XgAcflIj.jpg?format=jpg&name=large)

[View on X](https://x.com/_cgustavo/status/1775139142948552748) | [Open in Obsidian Webview](obsidian://x-bookmarks?url=https%3A%2F%2Fx.com%2F_cgustavo%2Fstatus%2F1775139142948552748)
