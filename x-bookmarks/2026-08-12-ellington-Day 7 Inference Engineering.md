---
id: "2087393354837266876"
author: "ellington"
username: "@not_ellington"
published: 2026-08-12
scraped_date: 2026-08-30
url: "https://x.com/not_ellington/status/2087393354837266876"
tags: [twitter, bookmark]
---

# Tweet by ellington (@not_ellington)

Day 7: Inference Engineering

Went through a PyTorch refresher and remembered how to actually write the code that I stare at all day
https://sebastianraschka.com/teaching/pytorch-1h/

Sebastians blog is really really good for learning a lot of model-specific concepts for the first time.

Also did reading on SGLangs RadixAttention which is basically a really clever way of doing prefix caching in a Radix Tree data struct. https://sgl-project-sglang-93.mintlify.app/concepts/radix-attention

Third was just playing around more with vLLM tbh. Learning the difference between the GPU worker and GPU model runner (former handles actual GPU process/device itself i.e. memory, initialization, routing, communication w engine, etc.... later lives inside the worker and  handles actual model execution path i.e. preparing tensors, KV, handling prefill & decode forwards, CUDA graphs, sampling, etc.)

vLLM (and SGLang) are such massive libraries and it really takes time to understand them and map them out. I am still very very far from understanding 1% of these libraries, but my strategy has been to deploy small models on them and learn what breaks when you change lines or try to trace the lifespan of a tensor through all the different files and paths. Its quite fun

![](https://pbs.twimg.com/media/HPfo8LuXUAAKS5w.jpg?format=jpg&name=large)
![](https://pbs.twimg.com/media/HPfpDc0XQAALZzO.jpg?format=jpg&name=large)
![](https://pbs.twimg.com/media/HPfpKUXWsAAeF5t.jpg?format=jpg&name=large)

## Quoted tweet

> **ellington** (@not_ellington)
>
> Day 6: Inference Engineering
>
> There is so much talk on here about the GPU-centric inference engines (vLLM, SGLang, TensorRT-LLM, etc.) but so little about the larger orchestration software that they live inside. 
>
> These inference engines are the primary software for serving and
>
> ![](https://pbs.twimg.com/media/HPaQihkWAAAwBXN.jpg?format=jpg&name=large)
>
> ![](https://pbs.twimg.com/media/HPaSldYXgAAy1-W.jpg?format=jpg&name=large)
>
> ![](https://pbs.twimg.com/media/HPaSx31WcAE3eW3.png?format=jpg&name=large)
>
> [View on X](https://x.com/not_ellington/status/2087020261803463051)

[View on X](https://x.com/not_ellington/status/2087393354837266876) | [Open in Obsidian Webview](obsidian://x-bookmarks?url=https%3A%2F%2Fx.com%2Fnot_ellington%2Fstatus%2F2087393354837266876)
