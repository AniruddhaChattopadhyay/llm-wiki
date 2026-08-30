---
id: "2083891899212206365"
author: "diva"
username: "@divaagurlxw"
published: 2026-08-02
scraped_date: 2026-08-30
url: "https://x.com/divaagurlxw/status/2083891899212206365"
tags: [twitter, bookmark]
---

# Tweet by diva (@divaagurlxw)

I spent last few months Learning LLM Inference. Here are the best resources I have come across.

1. 𝐅𝐨𝐮𝐧𝐝𝐚𝐭𝐢𝐨𝐧𝐬 𝐨𝐟 𝐋𝐋𝐌 𝐈𝐧𝐟𝐞𝐫𝐞𝐧𝐜𝐞

Understand what happens when you make an LLM call. 

Tokenisation
Forward pass
Autoregressive generation
Prefill
Decode
KV Cache
TTFT & ITL
Throughput & Latency

📌 𝐑𝐞𝐬𝐨𝐮𝐫𝐜𝐞𝐬

 AI Engieerning’s talk: https://www.youtube.com/watch?v=9tvJ_GYJA-o

Blog post: https://modelcraft.substack.com/p/the-real-reason-llms-feel-slow

𝐁𝐚𝐬𝐢𝐜 𝐓𝐫𝐚𝐧𝐬𝐟𝐨𝐫𝐦𝐞𝐫 𝐂𝐨𝐧𝐜𝐞𝐩𝐭𝐬 𝐟𝐨𝐫 𝐈𝐧𝐟𝐞𝐫𝐞𝐧𝐜𝐞

You don't need to become a transformer researcher.

But you should understand the computations that inference engines are trying to optimise.

Focus on:

Transformer block
Embeddings
Self-attention
Query, Key and Value vectors

📌 𝐑𝐞𝐬𝐨𝐮𝐫𝐜𝐞𝐬

 LLM Visualizer https://bbycroft.net/llm

3. GPU & Hardware Fundamentals

Many inference bottlenecks are caused by hardware. Understanding GPUs completely changes how you think about performance.

Topics worth learning:
GPU architecture
Streaming Multiprocessors (SMs)
HBM vs SRAM
Memory hierarchy
Memory bandwidth
FLOPS
Compute-bound vs memory-bound workloads

📌 𝐑𝐞𝐬𝐨𝐮𝐫𝐜𝐞𝐬

Making deep learning go brrr by Horrace He: https://horace.io/brrr_intro.html

4. Inference Optimisation Techniques

Understand how modern inference systems become fast by using inference optimization strategies

Quantization
PagedAttention
FlashAttention
Chunked prefill
Speculative decoding
Prompt caching
Continuous batching
Resources

NVIDIA- Mastering LLM Inference Optimization: https://developer.nvidia.com/blog/mastering-llm-techniques-inference-optimization/

Paper of each technique if you enjoy a deep dive

5. Inference Engines

See how inference engines work. Different engines excel at different workloads.

vLLM: best general-purpose, battle-tested, built for high-throughput serving

SGLang: shines when requests share context: multi-turn chat, agentic tool calls, RAG

llama.cpp: go-to for CPU and edge deployment

Resources

Inside vLLM by Aleksa Gordić, the best single deep dive I have seen https://www.aleksagordic.com/blog/vllm

Distributed LLM Inference https://www.bentoml.com/blog/the-shift-to-distributed-llm-inference

Happy learning!

[View on X](https://x.com/divaagurlxw/status/2083891899212206365) | [Open in Obsidian Webview](obsidian://x-bookmarks?url=https%3A%2F%2Fx.com%2Fdivaagurlxw%2Fstatus%2F2083891899212206365)
