---
# Open Models & Weights

**Summary**: How the open-weight model ecosystem evolved from 2024 to 2026 — the Hugging Face Hub as the center of gravity, the rise of local inference (Ollama, llama.cpp, MLX) on consumer hardware, the push toward "truly open" development beyond just weights, and the toolchain that makes running and fine-tuning models on your own machine routine.

**Sources**: 2024-02-27-Patrick Loeber-Inspired by this tweet, I built my own l.md, 2024-08-01-Burkay Gur-Congrats on the launch frens!.md, 2025-01-07-Tommy Falkowski-I don't know why I didn't do this sooner.md, 2025-03-31-Sebastian Raschka-Coded Llama 3.2 model from scratch and s.md, 2025-04-24-Hatice Ozen-We've been limited to Claude Desktop and.md, 2025-05-13-Vaibhav (VB) Srivastav-you can actually just do things - that's.md, 2025-05-19-Percy Liang-What would truly open-source AI look lik.md, 2025-06-30-Omar Sanseviero-Open Models Meetup in Bangalore! 🥳.md, 2025-07-06-Adithya S K-it's strange that not many people know a.md, 2025-10-14-Ben Burtenshaw-nanochat day 1 sharing everything we ha.md, 2025-10-14-merve-the team at @Alibaba_Qwen literally cook.md, 2025-12-15-λux-highly recommend checking out this super.md, 2026-01-01-Joshua Batson-Because I somehow can't stop, I made a l.md, 2026-01-24-ℏεsam-TLDR; open source built a better version.md, 2026-01-31-Pau Labarta Bajo-3) Audio transcription CLI.md, 2026-02-21-Wildminder-llmfit. Useful tool that probes hardware.md, 2026-03-03-John Mai-I just implemented inference for Qwen3.5.md, 2026-03-15-Victor M-The hugging face CLI is the cheat code f.md, 2026-04-07-Prince Canuma-@abhitwt @VibhuRevadi MLX is all you nee.md, 2026-04-15-Teknium 🪽-This skill is now built in to Hermes!.md, 2026-04-21-Google Gemma-What does it take to run 3, 5, or even 1.md, 2026-04-25-Sigrid Jin 🌈🙏-i just spent yesterday deploying locally.md, 2026-05-10-Michael Guo-If you understand these terms in the art.md, 2026-06-19-0xSero-Exo.md, 2026-06-19-Riku Pasonen🌞-@alexocheema This is good place to brows.md, 2026-07-06-Ahmad-DROP EVERYTHING.md, 2026-08-02-Pau Labarta Bajo-Highly recommended presentation by the great @maximelabonne  for those interested in learning how Small LMs ar.md

**Last updated**: 2026-08-30

---

This page tracks the open-weight model ecosystem as it appeared across these bookmarks. The dominant trend is steady and one-directional: between 2024 and 2026 it became progressively easier, cheaper, and more normal to run capable models on hardware you own, and the open community moved from "open weights" toward "open everything."

## Degrees of openness: weights, code, data, development

A recurring distinction is *how* open an "open" model actually is. The most ambitious framing comes from Percy Liang, who asks "what would truly open-source AI look like?" and answers that it is "not just open weights, open code/data, but *open development*, where the entire research and development process is public *and* anyone can contribute" (source: 2025-05-19-Percy Liang-What would truly open-source AI look lik.md). His vehicle for this is **Marin**, described as an "open lab" built to fulfill that vision (source: 2025-05-19-Percy Liang-What would truly open-source AI look lik.md). This sets up a spectrum that most "open" releases sit below: weights-only at one end, fully reproducible development at the other.

**OLMo-3** from AI2 sits toward the open end of that spectrum and is highlighted via a detailed Nathan Lambert (@natolambert) explainer video recommended in late 2025 (source: 2025-12-15-λux-highly recommend checking out this super.md). For the deeper question of how open is "open enough," see [[ai-labs-and-industry]] and [[ai-safety-and-policy]].

## Hugging Face as the center of gravity

The Hugging Face Hub recurs as the default place where open models, datasets, and tokenizers live and are shared. Sebastian Raschka coded the Llama 3.2 1B and 3B models from scratch and shared "a clean, readable implementation for learning & research" on the HF Hub, arguing that small (1B–3B) models are great for experimentation (source: 2025-03-31-Sebastian Raschka-Coded Llama 3.2 model from scratch and s.md). The **nanochat** community effort similarly organized itself around a Hub org: by day one they had trained and published a tokenizer, set up an org "to share resources and discuss learning," and integrated base training with **trackio** for free experiment logging (source: 2025-10-14-Ben Burtenshaw-nanochat day 1 sharing everything we ha.md). For the from-scratch educational angle here, see [[learning-resources]], [[pretraining]], and [[tokenization]].

By 2026 the Hub had a mature CLI that doubles as an agent tool. Victor M calls "the hugging face CLI the cheat code for autonomous AI engineering": an agent asked to fine-tune a model for Japanese can autonomously run `hf models ls` to search (11 searches to find Qwen3.5-2B), `hf datasets info` to inspect candidates, `hf datasets sql` to audit quality (lengths, dedup, translation flags), `hf download` to pull weights and data, then curate 4,096 examples from 153K, and finally `hf upload` adapters plus a model card and `hf buckets sync` to persist artifacts (source: 2026-03-15-Victor M-The hugging face CLI is the cheat code f.md). A notable point is that giving an agent only the HF CLI (no open web browsing) keeps autoresearch "less contaminating," since the agent works from raw Hub data rather than scraping existing solutions (source: 2026-03-15-Victor M-The hugging face CLI is the cheat code f.md). This connects to [[llm-agents]], [[agentic-workflows]], [[fine-tuning]], [[parameter-efficient-tuning]] (the adapters uploaded), and [[datasets-and-data-quality]].

The Hub model has been emulated regionally: India AI (@OfficialINDIAai) is reportedly building a "Hugging Face for datasets and models based on Indian use-cases" (source: 2025-07-06-Adithya S K-it's strange that not many people know a.md). Community is also organized in person — Omar Sanseviero announced an Open Models Meetup in Bangalore with speakers from Google DeepMind's Gemma team and open-source contributors (source: 2025-06-30-Omar Sanseviero-Open Models Meetup in Bangalore! 🥳.md).

## The major open-model families

Several families show up repeatedly as the workhorses of the open ecosystem:

- **Llama** (Meta) — Llama 3.2 1B/3B reimplemented for teaching (source: 2025-03-31-Sebastian Raschka-Coded Llama 3.2 model from scratch and s.md); Llama 4 Scout cited as a tool-using model in a local MCP host (source: 2025-04-24-Hatice Ozen-We've been limited to Claude Desktop and.md).
- **Qwen** (Alibaba) — Qwen QwQ 32B as a tool-use model (source: 2025-04-24-Hatice Ozen-We've been limited to Claude Desktop and.md); a **Qwen3-VL cookbook** showing OCR through object grounding (source: 2025-10-14-merve-the team at @Alibaba_Qwen literally cook.md); and successive small reasoners — Qwen3.5-2B found by an agent in early 2026 (source: 2026-03-15-Victor M-The hugging face CLI is the cheat code f.md) and a Qwen 3.5 0.8B whose inference was implemented from scratch and run on an M1 Pro (source: 2026-03-03-John Mai-I just implemented inference for Qwen3.5.md).
- **Gemma** (Google) — by April 2026, Gemma 4 26B in an "A4B" mixture-of-experts (MoE) variant ran 10+ concurrent requests on a single MacBook Pro M4 Max at 18 tokens/sec per request, with an open-sourced demo (source: 2026-04-21-Google Gemma-What does it take to run 3, 5, or even 1.md).
- **DeepSeek** — DeepSeek-V4-Pro deployed on a 24-GPU Blackwell B300 cluster (source: 2026-04-25-Sigrid Jin 🌈🙏-i just spent yesterday deploying locally.md), representing the large-scale, frontier-class end of open weights.
- **FLUX** (Black Forest Labs) — image generation models Dev, Schnell, and Pro, launched in mid-2024 (source: 2024-08-01-Burkay Gur-Congrats on the launch frens!.md). See [[image-generation]].
- **Mistral 7B** — an early local workhorse used for a typing assistant (source: 2024-02-27-Patrick Loeber-Inspired by this tweet, I built my own l.md).
- **LFM / Liquid AI** — Liquid AI's head of post-training described building an on-device small LM that runs under 1 GB from an LFM2.5 base, via on-policy preference alignment, then agentic reinforcement learning, then curriculum training (source: 2026-08-02-Pau Labarta Bajo-Highly recommended presentation by the great @maximelabonne  for those interested in learning how Small LMs ar.md). LFM2-Audio-1.5B already appears below as a local audio model. See [[reinforcement-learning-for-llms]] and [[rlhf-and-alignment]].

Note the trajectory of small reasoners: the bar for "useful tiny model you can hack on" moved from Llama 3.2 1B/3B in early 2025 to sub-1B Qwen 3.5 models by early 2026, with from-scratch implementations remaining a popular learning device throughout (sources: 2025-03-31-Sebastian Raschka-Coded Llama 3.2 model from scratch and s.md; 2026-03-03-John Mai-I just implemented inference for Qwen3.5.md). These newer Qwen/Gemma versions supersede the Llama 3.2 examples for anyone wanting current small models; treat the specific version numbers as fast-moving and likely OUTDATED as of 2026-06-06. For the model-class context, see [[reasoning-models]], [[frontier-models]], and [[model-architectures]].

## Local inference toolchain

Running models locally went from a hobbyist trick to a default. The early pattern was **Ollama** + a small model: Patrick Loeber built a locally running typing assistant with Ollama and Mistral 7B in ~100 lines of Python (source: 2024-02-27-Patrick Loeber-Inspired by this tweet, I built my own l.md), and Tommy Falkowski sped up terminal queries to Ollama using espanso text expansion plus a bash function (source: 2025-01-07-Tommy Falkowski-I don't know why I didn't do this sooner.md).

By 2026 the toolchain had diversified:

- **llama.cpp** — used to transcribe audio locally and in real time with the LFM2-Audio-1.5B model via a CLI (source: 2026-01-31-Pau Labarta Bajo-3) Audio transcription CLI.md). See [[speech-and-audio]].
- **MLX** (Apple's ML framework) — Prince Canuma argues "MLX is all you need" for on-device inference, pointing to `mlx-lm`, `mlx-vlm`, and `mlx-audio` (installable via `pip install mlx-lm mlx-vlm mlx-audio`) (source: 2026-04-07-Prince Canuma-@abhitwt @VibhuRevadi MLX is all you nee.md). MLX is fast enough on a Mac that Joshua Batson built a mechanistic-interpretability library running on it — "90 seconds from git clone to logit lens on gemma-2," with "no ssh, no colab" (source: 2026-01-01-Joshua Batson-Because I somehow can't stop, I made a l.md). This blurs the line between [[open-models]] and [[research-reading]] / interpretability.
- **vLLM** — the serving engine for the large end: DeepSeek-V4-Pro across 24 Blackwell B300 GPUs, with the author warning that storage-path handling "almost ate the whole project" — an operational lesson that storage and filesystem layout matter as much as the model at cluster scale (source: 2026-04-25-Sigrid Jin 🌈🙏-i just spent yesterday deploying locally.md). See [[inference-optimization]], [[distributed-training-and-systems]], and [[gpu-cuda-and-kernels]].

The practical message across these is that the same open weights now run on everything from a single Mac to a Blackwell cluster, depending on the runtime you pick (sources: 2026-04-07-Prince Canuma-@abhitwt @VibhuRevadi MLX is all you nee.md; 2026-04-21-Google Gemma-What does it take to run 3, 5, or even 1.md; 2026-04-25-Sigrid Jin 🌈🙏-i just spent yesterday deploying locally.md). A free local-LLM guide covering laptop/edge, Mac, single-GPU through cluster serving (llama.cpp, MLX, vLLM, SGLang, and more) is collected on [[inference-optimization]] (source: 2026-07-06-Ahmad-DROP EVERYTHING.md).

## Picking the right model for your hardware

Choosing what will actually run is its own skill. **llmfit** probes local hardware and tells you exactly which LLMs will run — it handles MoE expert offloading, picks the best [[quantization]] for your RAM, and estimates tokens/sec *before* you download the weights (source: 2026-02-21-Wildminder-llmfit. Useful tool that probes hardware.md). **Exo** (`exo run`) takes the next step and removes the guesswork entirely: it automatically picks the best model, config, and harness for your hardware based on local AI benchmarks (source: 2026-06-19-0xSero-Exo.md); a companion benchmark browser (recommended by Riku Pasonen in reply to exo's Alex Cheema) lets you see what local inference speeds to expect on given hardware (source: 2026-06-19-Riku Pasonen🌞-@alexocheema This is good place to brows.md). Together with llmfit these form a small cluster of "will-it-run / what-to-run" local-inference tooling. See [[inference-optimization]]. The vocabulary needed to make these decisions (quantization levels, offloading, context, etc.) is itself treated as the entry point to the field: Michael Guo argues that if you understand a core set of local-LLM terms you are "already halfway into local LLMs" (source: 2026-05-10-Michael Guo-If you understand these terms in the art.md). For the deeper mechanics, see [[quantization]] and [[inference-optimization]].

## Local multimodal and tool use

Open models are no longer text-only on local hardware:

- **Vision** — a VLM running fully locally on a Mac processing webcam input in real time (source: 2025-05-13-Vaibhav (VB) Srivastav-you can actually just do things - that's.md), and the Qwen3-VL cookbook covering OCR through object grounding (source: 2025-10-14-merve-the team at @Alibaba_Qwen literally cook.md). See [[multimodal-and-vision]].
- **Audio** — real-time local transcription with LFM2-Audio-1.5B (source: 2026-01-31-Pau Labarta Bajo-3) Audio transcription CLI.md). See [[speech-and-audio]].
- **Tool use** — Groq Desktop shipped as a fast MCP host so that open models like Llama 4 Scout and Qwen QwQ 32B could read PDFs, connect to Slack, and more — explicitly breaking the prior limitation where MCP was confined to "Claude Desktop and IDEs like Cursor" (source: 2025-04-24-Hatice Ozen-We've been limited to Claude Desktop and.md). See [[model-context-protocol]], [[tool-use-and-function-calling]], and [[claude-code]].

Agent skills are also crossing into the open ecosystem: an MIT-licensed `/architecture-diagram` skill was ported directly into the open **Hermes Agent**, illustrating how permissive licensing lets capabilities flow between open agents (source: 2026-04-15-Teknium 🪽-This skill is now built in to Hermes!.md). See [[llm-agents]] and [[open-source-projects]].

## The cultural argument: open vs. incumbents

The bookmarks carry a recurring narrative that open-source individuals can out-ship large companies. Hesam's framing is the sharpest: "open source built a better version of Siri that Apple ($3.6 trillion company) was sleeping on for years... a dude and a repo fills in the cracks of billion dollar industries" (source: 2026-01-24-ℏεsam-TLDR; open source built a better version.md). This is opinion/commentary rather than a benchmarked claim, but it captures the ethos behind much of the rest of this page — see [[industry-commentary]] and [[indie-hacking-and-saas]].

## What is likely outdated

Because the field moves quickly, several specifics here should be treated as snapshots:

- Specific model versions (Llama 3.2, Qwen3-VL, Qwen 3.5 0.8B/2B, Gemma 4 26B, DeepSeek-V4-Pro) are point-in-time and will be superseded (sources: 2025-03-31-Sebastian Raschka-Coded Llama 3.2 model from scratch and s.md; 2026-03-03-John Mai-I just implemented inference for Qwen3.5.md; 2026-04-21-Google Gemma-What does it take to run 3, 5, or even 1.md; 2026-04-25-Sigrid Jin 🌈🙏-i just spent yesterday deploying locally.md).
- The 2025-04 claim that MCP was "limited to Claude Desktop and IDEs like Cursor" (source: 2025-04-24-Hatice Ozen-We've been limited to Claude Desktop and.md) was already being broken by Groq Desktop at the time of writing and is OUTDATED by 2026 standards, where MCP hosts are numerous.
- Throughput numbers (e.g., 18 tokens/sec on an M4 Max) are tied to specific 2026 hardware and runtimes and should be re-checked (source: 2026-04-21-Google Gemma-What does it take to run 3, 5, or even 1.md).

No two sources here directly contradict each other on facts; the main tension is interpretive — the "open beats incumbents" enthusiasm (source: 2026-01-24-ℏεsam-TLDR; open source built a better version.md) versus the more measured "true openness requires open development, not just open weights" standard set by Marin (source: 2025-05-19-Percy Liang-What would truly open-source AI look lik.md).

## Related pages

- [[frontier-models]]
- [[inference-optimization]]
- [[quantization]]
- [[fine-tuning]]
- [[parameter-efficient-tuning]]
- [[multimodal-and-vision]]
- [[speech-and-audio]]
- [[model-context-protocol]]
- [[llm-agents]]
- [[learning-resources]]
- [[image-generation]]
- [[ai-labs-and-industry]]
- [[open-source-projects]]
- [[datasets-and-data-quality]]
- [[industry-commentary]]
- [[reinforcement-learning-for-llms]]
- [[rlhf-and-alignment]]
