---
id: "1970820769543262649"
author: "Victoria Slocum"
username: "@victorialslocum"
scraped_date: 2026-06-06
url: "https://x.com/victorialslocum/status/1970820769543262649"
tags: [twitter, bookmark]
---

# Tweet by Victoria Slocum (@victorialslocum)

How does HNSW actually work?

𝗛𝗶𝗲𝗿𝗮𝗿𝗰𝗵𝗶𝗰𝗮𝗹 𝗡𝗮𝘃𝗶𝗴𝗮𝗯𝗹𝗲 𝗦𝗺𝗮𝗹𝗹 𝗪𝗼𝗿𝗹𝗱 (𝗛𝗡𝗦𝗪) is the algorithm behind most modern vector databases, but the algorithm can seem pretty complex.

Here's the breakdown of how it works, and why so many vector databases use it:

𝗕𝘂𝗶𝗹𝗱𝗶𝗻𝗴 𝘁𝗵𝗲 𝗜𝗻𝗱𝗲𝘅
HNSW creates a hierarchy of layers to speed up traversal of the nearest neighbor graph.
- Top layers contain only long-range connections
- Bottom layer contains ALL vectors with dense local connections
- Each layer down includes more vectors and shorter-range connections

𝗛𝗼𝘄 𝗦𝗲𝗮𝗿𝗰𝗵 𝗪𝗼𝗿𝗸𝘀
Searching through HNSW is exactly like planning international travel:
1. Start with a long-distance flight (top layer) to get close to your destination
2. Take a train (middle layers) to get to the right town
3. Hop on a bike (bottom layer) to reach your exact destination

The algorithm searches each layer to create a list of nearest neighbors, then uses that list to guide the search in the next layer down. Since higher layers have fewer objects, HNSW can 'jump' over tons of irrelevant data 𝘸𝘪𝘵𝘩𝘰𝘶𝘵 𝘦𝘷𝘦𝘯 𝘩𝘢𝘷𝘪𝘯𝘨 𝘵𝘰 𝘴𝘤𝘰𝘳𝘦 𝘪𝘵.

𝗞𝗲𝘆 𝗣𝗮𝗿𝗮𝗺𝗲𝘁𝗲𝗿𝘀 𝘁𝗼 𝗧𝘂𝗻𝗲
𝗺𝗮𝘅𝗖𝗼𝗻𝗻𝗲𝗰𝘁𝗶𝗼𝗻𝘀: How densely connected your graph is (default: 32). More connections = better accuracy but slower search
𝗲𝗳/𝗲𝗳𝗖𝗼𝗻𝘀𝘁𝗿𝘂𝗰𝘁𝗶𝗼𝗻: Size of the "dynamic list" during search and indexing. Higher values improve accuracy at the cost of speed
𝗱𝗶𝘀𝘁𝗮𝗻𝗰𝗲: the distance metric used to compare how close vectors are

All in all, it's basically a high-dimensional skip list that lets you quickly find the right neighborhood before doing a comprehensive local search! This is why it’s sooo fast, even at the billion scale.

![](https://pbs.twimg.com/media/G1nDC4NWgAAs0sr.jpg?format=jpg&name=large)

[View on X](https://x.com/victorialslocum/status/1970820769543262649) | [Open in Obsidian Webview](obsidian://x-bookmarks?url=https%3A%2F%2Fx.com%2Fvictorialslocum%2Fstatus%2F1970820769543262649)
