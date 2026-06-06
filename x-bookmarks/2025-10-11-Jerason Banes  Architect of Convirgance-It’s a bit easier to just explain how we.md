---
id: "1976830085253480662"
author: "Jerason Banes / Architect of Convirgance"
username: "@ClassicGamerTWR"
scraped_date: 2026-06-06
url: "https://x.com/ClassicGamerTWR/status/1976830085253480662"
tags: [twitter, bookmark]
---

# Tweet by Jerason Banes / Architect of Convirgance (@ClassicGamerTWR)

It’s a bit easier to just explain how we got here.

In the old days, memory and CPU ran at the same speed. The laws of physics make it incredibly hard to ramp up the MHz of the CPU while keeping physically separated memory chips in sync. The distance is just too far for the electricity to travel in time available.

The solution was to manufacture a small amount of memory on the chip that is in sync with the chip. Then access the rest of the memory as an external device. Sort of like a linear hard drive. That on-chip memory became the L1 cache and the external chips became DRAM main memory as we know it today.

The second problem was the sheer size of RAM was making it hard to keep the CPU fed. The amount of RAM in the L1 cache was too small. And making it bigger wasn’t a very good option from a price and scaling perspective. 

So a faster bit of RAM that was physically closer to the CPU was invented. Slower than L1, but faster than main memory. This sped up operations that were too large to fit in the L1. 

Thus L2 was born and eventually moved onto the CPU die rather than being a separate chip on the motherboard.

The final piece of the puzzle isn’t about individual CPU performance at all. As CPUs became multi-core, the cores would fight over which one was accessing main memory. A bit of a “dining philosopher’s” problem. 

Even worse, if data was moved between cores, the first core had to send it all the way back to main memory before the second core could read it.

The solution was to create a large chunk of fast memory that was shared between the cores. This acted as a staging point to share memory, and also acted as a place to buffer copies from main memory. The staging point could request a bit more than needed from main memory under the theory that reads would stream from main memory. That way data was available before the core even needed it.

This space became the L3 cache. The only singular cache in today’s CPUs. Each core has their own L1 and L2 caches, meaning there are as many copies of L1 and L2 as there are cores.

And that’s how we got to today’s 3-level cache.

![](https://pbs.twimg.com/media/G26qXn1bwAADCtp?format=jpg&name=large)

[View on X](https://x.com/ClassicGamerTWR/status/1976830085253480662) | [Open in Obsidian Webview](obsidian://x-bookmarks?url=https%3A%2F%2Fx.com%2FClassicGamerTWR%2Fstatus%2F1976830085253480662)
