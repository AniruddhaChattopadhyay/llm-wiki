---
# Speech & Audio

**Summary**: Practitioner notes on speech and audio ML from the bookmarks — automatic speech recognition (Whisper and friends), text-to-speech synthesis (Kokoro, Hinglish, production TTS), speaker diarization, accent classification, and the shift toward running these models locally (browser/WebGPU, CPU/llama.cpp).

**Sources**: 2024-03-02-Harry Coultas Blum-Speaker diarization with synthetic data.md, 2025-05-31-Ashwin Sankar-🚨 I'm releasing Notebook 0 a week earli.md, 2025-08-30-konstantinpaulus-WebGPU inference might be the most under.md, 2026-01-31-Pau Labarta Bajo-3) Audio transcription CLI.md, 2026-03-15-Kartik-Wrote about how I built a text-to-speech.md, 2026-03-17-Taarush Grover-Human accuracy on accent classification.md, 2026-05-12-harrrshall-I built an open-source Hinglish TTS that.md, 2026-06-23-Dhilip Subramanian-I've dictated almost everything for 6 mo.md

**Last updated**: 2026-06-15

---

This page collects practitioner-level knowledge on speech and audio models: transcription (ASR), synthesis (TTS), diarization, and audio classification. A through-line across the 2024-2026 bookmarks is that the building blocks — Whisper, Wav2Vec2, WavLM, Kokoro, audio-native LLMs — have become accessible enough that solo developers and students build competitive systems, and that inference is increasingly moving onto local hardware (browser, CPU, laptop GPU).

## Automatic speech recognition (ASR)

OpenAI's **Whisper** is the default workhorse model that appears across nearly every bookmark here, used both as a transcription engine and as a feature extractor. It powers in-browser captioning (source: 2025-08-30-konstantinpaulus-WebGPU inference might be the most under.md), serves as the backbone of accent-classification experiments (source: 2026-03-17-Taarush Grover-Human accuracy on accent classification.md), and was cited as an architectural inspiration for diarization as early as 2024 (source: 2024-03-02-Harry Coultas Blum-Speaker diarization with synthetic data.md).

The more recent direction (2026) is **audio-native LLMs that do transcription as one of many tasks**. Pau Labarta Bajo demonstrates the **LFM2-Audio-1.5B** model (Liquid AI's small audio model) running under **llama.cpp** to transcribe audio files locally and in real time from the command line (source: 2026-01-31-Pau Labarta Bajo-3) Audio transcription CLI.md). This is notable because llama.cpp is primarily a text/LLM runtime, and seeing a 1.5B audio model run on it via the CPU-friendly toolchain signals that ASR is converging with the broader [[open-models]] ecosystem rather than living in a separate audio-only stack. Compare this with the older Whisper-on-WebGPU approach below: as of early 2026, you have a genuine choice between a dedicated ASR model (Whisper) and a general audio LLM (LFM2-Audio) for the same transcription job.

## Text-to-speech (TTS)

TTS is the most heavily represented topic in this set, with three distinct angles: a learning curriculum, a from-scratch open-source build, and a production-serving war story.

**Learning the fundamentals.** Ashwin Sankar (@_iunravel) released a "modern TTS tutorial series," starting with a "Notebook 0" soft intro grounded in **signal processing concepts** and why they matter for speech synthesis (source: 2025-05-31-Ashwin Sankar-🚨 I'm releasing Notebook 0 a week earli.md). The framing — that you need DSP grounding (spectrograms, mel scales, framing) before the neural parts make sense — is the recurring prerequisite for everyone working in audio, and connects to [[deep-learning-fundamentals]] and [[learning-resources]].

**Building a TTS model from scratch.** harrrshall (@HarshalsinghCN) built an **open-source Hinglish (Hindi + English) TTS** system and claims it "beats every model on the market," explicitly noting he had **zero research background** (source: 2026-05-12-harrrshall-I built an open-source Hinglish TTS that.md). The project began as reverse-engineering the stack behind the "Ira AI companion" product, and the author documented every dead end, architectural decision, and mistake in a full open build log. Two takeaways: (1) code-switched / low-resource language TTS (Hinglish) is an underserved niche where a focused open model can plausibly outperform general models, and (2) the "beats every model" claim is self-reported and unbenchmarked in the bookmark — treat it as a hypothesis pending independent evaluation ([[llm-evaluation]]). This is a strong example of the [[open-source-projects]] and [[indie-hacking-and-saas]] pattern applied to audio.

**Serving TTS in production.** Kartik (@code_kartik) wrote up running a TTS system for **25,000 daily users "without melting a server,"** with the hard lessons concentrated in **caching, concurrency, and audio processing** (source: 2026-03-15-Kartik-Wrote about how I built a text-to-speech.md). The implication is that the model is rarely the bottleneck at scale — the engineering problems are deduplicating/caching repeated synthesis requests, managing concurrent audio generation, and the CPU cost of audio post-processing. These are [[inference-optimization]] and [[building-llm-applications]] concerns more than modeling ones.

## Diarization (who spoke when)

Speaker diarization — segmenting audio by speaker identity — was approached by Harry Coultas Blum (@harrycblum) by borrowing ideas from three places at once: **Karpathy's nanoGPT** (minimal transformer training), **Whisper** (audio encoder/seq2seq framing), and **pix2seq** (casting a structured prediction problem as sequence generation), all trained on **synthetic data** (source: 2024-03-02-Harry Coultas Blum-Speaker diarization with synthetic data.md). The interesting move is treating diarization as a sequence-generation task — a [[transformers-architecture]] applied to a labeling problem — rather than as classical clustering of speaker embeddings. The use of [[synthetic-data]] (programmatically mixing speakers to create labeled multi-speaker audio) sidesteps the scarcity of hand-annotated diarization corpora, a common bottleneck in [[datasets-and-data-quality]]. Note this bookmark is from 2024 and is more a pointer to an approach than a reproducible result.

## Audio classification: accents

A CS229 (Stanford ML) project trained a model to distinguish **12 regional British accents**, reaching **98.6% accuracy versus 58% for humans** (source: 2026-03-17-Taarush Grover-Human accuracy on accent classification.md). The pipeline combined three pretrained audio backbones as feature extractors / fine-tuning bases: **OpenAI's Whisper, Meta's Wav2Vec2, and Microsoft's WavLM** (source: 2026-03-17-Taarush Grover-Human accuracy on accent classification.md). Two points worth flagging:

- The headline "98.6% vs 58% human" comparison should be read carefully — the model is evaluated on a fixed 12-class set, while the human 58% is on the same forced-choice task; superhuman accuracy on a narrow closed-set classification problem is common and does not imply general superhuman audio perception ([[llm-evaluation]]).
- The model lineup (Whisper, Wav2Vec2, WavLM) is the standard 2026 toolbox for any **speech representation / fine-tuning** task, not just ASR. Wav2Vec2 and WavLM are self-supervised audio [[embeddings-and-representations]] models, while Whisper is supervised seq2seq — they are often ensembled or compared as in this project, and fine-tuned via [[fine-tuning]] for downstream audio tasks.

## Local and on-device inference

A clear 2025-2026 trend in these bookmarks is **pushing speech models onto the user's own hardware** instead of cloud APIs.

- **Browser / WebGPU (2025):** konstantinpaulus (@konstipaulus) generated an entire audiobook *in the browser* on an **M1 MacBook Pro**, using **Kokoro 82M** for TTS and **Whisper Base** for transcription/captions, calling **WebGPU inference "the most underrated tech in AI"** and noting it runs fast enough that users won't realize it's happening locally (source: 2025-08-30-konstantinpaulus-WebGPU inference might be the most under.md). Kokoro 82M is a notably small, high-quality TTS model that makes this in-browser approach viable.
- **CPU / llama.cpp CLI (2026):** the LFM2-Audio-1.5B + llama.cpp transcription CLI does the equivalent for ASR on the command line, locally and in real time (source: 2026-01-31-Pau Labarta Bajo-3) Audio transcription CLI.md).
- **Local dictation / voice input (2026):** a real usage signal for on-device speech-to-text — after 6 months on the paid cloud tool Wispr Flow (44,414 words, 161 wpm, top 0.1% of users), Dhilip Subramanian switched to **FluidVoice**: open-source, runs locally on a Mac, corrects as you speak with no API key, and handles slang well — and cancelled his paid plan (source: 2026-06-23-Dhilip Subramanian-I've dictated almost everything for 6 mo.md). The pattern mirrors the browser/CLI cases above: a local open model displacing a paid cloud service for everyday transcription. See the [[open-models]] local-inference theme.

Both point the same direction — small audio models (82M-1.5B) plus efficient runtimes (WebGPU, llama.cpp) make private, zero-marginal-cost, offline speech processing practical. This intersects strongly with [[inference-optimization]], [[quantization]], and the [[open-models]] movement. For someone building a TTS product, the konstantinpaulus browser approach and Kartik's server approach (source: 2026-03-15-Kartik-Wrote about how I built a text-to-speech.md) represent two opposite deployment philosophies — push compute to the client vs. centralize and cache on the server — and the right choice depends on latency, privacy, and cost tradeoffs rather than model quality.

## Practical takeaways

- For ASR in 2026, you have two live options: dedicated Whisper, or an audio LLM like LFM2-Audio-1.5B — both runnable locally (sources: 2025-08-30-konstantinpaulus-WebGPU inference might be the most under.md; 2026-01-31-Pau Labarta Bajo-3) Audio transcription CLI.md).
- For TTS, Kokoro 82M is the small-model reference point for on-device synthesis (source: 2025-08-30-konstantinpaulus-WebGPU inference might be the most under.md); production pain is in caching/concurrency, not the model (source: 2026-03-15-Kartik-Wrote about how I built a text-to-speech.md).
- The standard speech-representation backbones are Whisper, Wav2Vec2, and WavLM; learn signal processing first (sources: 2026-03-17-Taarush Grover-Human accuracy on accent classification.md; 2025-05-31-Ashwin Sankar-🚨 I'm releasing Notebook 0 a week earli.md).
- Synthetic data + sequence-generation framing is a viable path for diarization where labels are scarce (source: 2024-03-02-Harry Coultas Blum-Speaker diarization with synthetic data.md).

## Related pages

- [[multimodal-and-vision]]
- [[open-models]]
- [[inference-optimization]]
- [[synthetic-data]]
- [[embeddings-and-representations]]
- [[transformers-architecture]]
- [[building-llm-applications]]
- [[fine-tuning]]
- [[deep-learning-fundamentals]]
- [[open-source-projects]]
---
