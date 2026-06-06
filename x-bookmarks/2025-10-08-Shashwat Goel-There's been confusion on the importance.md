---
id: "1975939253680120152"
author: "Shashwat Goel"
username: "@ShashwatGoel7"
scraped_date: 2026-06-06
url: "https://x.com/ShashwatGoel7/status/1975939253680120152"
tags: [twitter, bookmark]
---

# Tweet by Shashwat Goel (@ShashwatGoel7)

There's been confusion on the importance of RL after @johnschulman2's excellent blog showing it learns surprisingly less bits of information. Here's my blog on what we might be missing:

Not all bits are made equal.

Some bits of information matter more than others. This observation is simple, yet has big implications for both exploration and learning. In humans, and AI. 

Take the simple example of trying to estimate a large number. The hundreds place matters millions of times less as the number nears a billion.  

And yet, we worry too much about the number of bits of information. This is too linear a view. When it comes to real-world uncertainty, the higher order bits matter exponentially more. A detailed history of Donald Trump’s favourite car make, that’s thousands of bits. Who cares? Is he the US President? Now that one bit can change the world.

Implication for AI

Consider Imitation vs Reinforcement—the hottest question in AI right now since @dwarkesh_sp's podcast with @RichardSSutton. LLM RL learns from scalar rewards, a small number of bits of information in comparison to SFT, which imitates full sentences. On the surface, the latter is far more “information-dense”. 

However, the one bit that RL teaches is the most important one. Whether you succeeded, or not. This is the power of RL over imitation in the limit. It supervises the highest order bit, and saves you the cost of collecting the less important ones. 

On the other hand, SFT, in a way, minimizes the hamming distance to a reference answer. For SFT, each bit of difference matters equally. Potato, potahto? For SFT, it means the world. It would willingly sacrifice the success bit for speling.  Of course, SFT is still important when you *do* care about all bits, such as when gathering “knowledge”. In that case, RL may be too inefficient. This is why I am not yet an RL "maximalist".

A funny coincidence is that the Hamming distance measures the opposite of Richard Hamming's take on making decisions.

In his influential lecture, You and Your Research, he tells us to to use the highest order bit principle to guide our research. In research, there are very many interesting questions—an endless list of phenomena yet to be explained. However, some questions are more important than others. These are the higher order bits. Given you, my reader, have finite time, these are the ones you should desperately prioritize. In Hamming's words:

“If you do not work on an important problem, it’s unlikely you’ll do important work.”

![](https://pbs.twimg.com/media/G2uykeEWkAA-Lqi.jpg?format=jpg&name=large)

[View on X](https://x.com/ShashwatGoel7/status/1975939253680120152) | [Open in Obsidian Webview](obsidian://x-bookmarks?url=https%3A%2F%2Fx.com%2FShashwatGoel7%2Fstatus%2F1975939253680120152)
