---
id: "2088883954040639619"
author: "voxium"
username: "@v0xium"
published: 2026-08-16
scraped_date: 2026-08-30
url: "https://x.com/v0xium/status/2088883954040639619"
tags: [twitter, bookmark]
---

# Tweet by voxium (@v0xium)

LLM Inference Engineering: Everything You Need to Know Before Optimizing a Model

1.  Inference Engineering is about making models faster, less costly, and serving them reliably. The focus here is performance + quality. Before doing that, we need to understand the models we're dealing with.

2.  GenAI models are big neural networks that have a long history behind them. They started from binary classification, perceptrons, then backprop came in, RNNs, LSTMs, and so on.

3.  Everything changed with the paper "Attention is All You Need." Every LLM today is working on the foundations set by that paper. But they work for other modalities too, like image and video.

4.  Two types of transformer-based models:
-   Autoregressive Token Generation: Given a sequence of tokens, predict the next one.
-   Denoising: Start from random noise and refine towards the most likely output via diffusion.

5.  There are 3 types of layers in a NN:
-   Input: The first layer, takes/processes the input.
-   Hidden: Every layer between the first and the last.
-   Output: The final layer, does the prediction.

6.  Hidden states are like an internal representation of data, learning various patterns in it. For text, we may increase the dimensionality. For images, we may reduce it from millions of pixels to some thousands.

7.  Two types of NNs used in this scenario:
-   Encoder: Converts input into some sort of internal representation + semantic meaning.
-   Decoder: Takes the internal representation to generate an output.

8.  You can try various permutations and combinations of Encoder and Decoder types of models.

9.  Modern LLMs are decoders. Whisper (TTS) uses an encoder to take in audio and a decoder to generate text tokens.

10.  We all know that the most important operation in a neural network is a MATRIX MULTIPLICATION (it's gonna take our jobs, folks!!!). A Linear layer is the simplest form of matmul.

11.  LLMs generate new tokens based on the previous context (tokens). Modern ones use subword tokenization - each token is a word/fraction of a word. This process does not require a NN. Some models have ~100K tokens in their vocab.

12.  Inference is usually a combination of input, reasoning, and output sequences of tokens. But these are limited to the model's context window. LLMs know how to handle different types of role-based input (user/system). Chat templates handle it.

13.  There are two main phases of inference:
-   Prefill: Process the input seq, calculate attention for each token, and store it in the KV cache.
-   Decode: Perform the forward pass to generate tokens.

14.  The output layer, during decoding, generates a vector of logits. We normalize it, which gives the probability of each potential token in the vocab being the correct output.

15.  Temperature: Adjust the logits before normalization. Top-K: Selects the k most likely tokens, and then renormalizes among them. Top-P: Selects the smallest set of tokens whose probs add to P.

16.  Parameter count, variants (base + instruct), fine-tuning, all of these decisions are made during training.

17.  The main body of an LLM is made of many transformer blocks, which can contain these layers:
-   Embedding: This is the input layer, takes in the tokens and returns embeddings.
-   The main transformer blocks: Attention blocks, MHA, Layer Norms, feed-forward layers, activations, all of them are here.
-   Output Layer: Also called LMHead, converts hidden states to logits.

18.  These models use Attention to relate each given token to one another. (There are many resources on this; I will not write it in notes.)

19.  LLMs use self-attention with a causal mask to prevent looking at future tokens. As context increases, attention slows (quadratic nature); in practice, it is linear due to KV Cache.

20.  Denser networks retain more information. Sparser layers take less compute and memory.

21.  Mixture of Experts adds sparsity to linear layers. It has many smaller matrices & routes input to a small selection of experts. (Expert activation)

(Part 1/n, these notes will be continued in later posts)

Source: Inference Engineering Book by Philip Kiely
Image Source: A Guide to AI Inference Engineering by ByteByteGo

![](https://pbs.twimg.com/media/HP00VslawAELjKl.png?format=jpg&name=large)

[View on X](https://x.com/v0xium/status/2088883954040639619) | [Open in Obsidian Webview](obsidian://x-bookmarks?url=https%3A%2F%2Fx.com%2Fv0xium%2Fstatus%2F2088883954040639619)
