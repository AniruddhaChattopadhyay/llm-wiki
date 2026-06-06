---
# Image Generation & Diffusion

**Summary**: How diffusion and flow-based models generate images and video — the core math (DDPM, rectified flows, U-Net), the model/tool landscape (FLUX, Sora 2, GPT image API, SAM3-conditioned inpainting), generative world models, and learning resources. Also covers the economic and social fallout of cheap synthetic media.

**Sources**: 2024-08-01-Black Forest Labs-We are excited to announce the launch of.md, 2024-08-01-Burkay Gur-Congrats on the launch frens!.md, 2025-03-27-Stutii-me trying to make Ghibli art without cha.md, 2025-04-05-Piyush 100x-Image Generation Models Are Stupid Simpl.md, 2025-04-08-Xiaolong Wang-Test-Time Training (TTT) is now on Video.md, 2025-04-26-Ollin Boer Bohan (✈️ CVPR June 3-7)-I trained a neural network to mimic a fo.md, 2025-04-26-matt palmer-I created a prompt library for the new G.md, 2025-05-15-Paras Chopra-Don't know who wants to hear this, but I.md, 2025-06-04-Hashmitha-☆83.md, 2025-09-11-Wevolver-A software package called Deep-Live-Cam.md, 2025-10-01-GREG ISENBERG-i've been thinking about sora 2 (what it.md, 2025-10-14-eigenron-btw, @isaacbautistas has an awesome vide.md, 2025-11-12-himanshu-this has to be the goated blog on diffus.md, 2025-11-17-Emily-{.md, 2025-11-25-merve-just putting this out there.md, 2025-12-02-Adithya S K-These youtube videos are a banger to und.md, 2026-01-16-Alec Helbling-I wrote an interactive article explainin.md, 2026-02-25-himanshu-on a side note, the founders of inceptio.md

**Last updated**: 2026-06-06

---

This page collects what the bookmark archive says about generating images and video with diffusion and flow models — the underlying math, the practical model/tool stack, generative world models, and the second-order effects on creators and society. The sources span the explosive 2024-2026 period when text-to-image went mainstream and text-to-video crossed into usable quality.

## The core math: diffusion, DDPM, and flows

The recurring intuition in the archive is that, despite their reputation, image-generation models are conceptually simpler than people assume (source: 2025-04-05-Piyush 100x-Image Generation Models Are Stupid Simpl.md). A diffusion model is trained to reverse a gradual noising process: noise is added to an image step by step, and the network learns to denoise, so that at inference time you can start from pure noise and walk back to a clean sample.

The original framing comes from **statistical mechanics**. One recommended explainer (a video by @isaacbautistas) covers the stat-mech inspiration behind diffusion and walks through an implementation of **DDPM** (Denoising Diffusion Probabilistic Models), described as the first resource that made diffusion click intuitively (source: 2025-10-14-eigenron-btw, @isaacbautistas has an awesome vide.md). The denoising network is most often a **U-Net**, the encoder-decoder-with-skip-connections architecture originally designed for biomedical image segmentation; one study log pairs U-Net papers/videos directly with a first introduction to diffusion models, which is the natural learning order (source: 2025-06-04-Hashmitha-☆83.md).

A newer perspective reframes generation as learning a **flow** — a continuous trajectory from the noise distribution to the data distribution. **Rectified Flows** are the key idea here. The geometric intuition (as of 2026-01): flow models tend to learn *curved* trajectories from noise to image, and curvature is bad because it forces you to take many small integration steps at sampling time, hurting latency. "Rectifying" the flow straightens these trajectories so you can sample in fewer steps (source: 2026-01-16-Alec Helbling-I wrote an interactive article explainin.md). This straight-path framing is part of why the field moved from the many-step DDPM samplers of ~2020 toward the faster flow-matching models that dominate by 2026 — worth flagging that pure step-by-step DDPM sampling is now the slow baseline, not the state of the art. The math here connects to broader [[deep-learning-fundamentals]] and [[math-foundations]].

**Language/text diffusion** is a related branch: instead of denoising pixels, you denoise tokens, generating text non-autoregressively. The archive points to Julia Turc's (@juliarturc) YouTube channel as an underrated, visually rich resource for understanding language diffusion models (source: 2025-12-02-Adithya S K-These youtube videos are a banger to und.md). This overlaps with [[model-architectures]] as a non-autoregressive alternative to standard [[transformers-architecture]] decoding.

## Image-generation models and tools

**FLUX** from **Black Forest Labs** is the open-weights image-generation family that anchors this archive. Black Forest Labs launched in August 2024 with a mission to advance state-of-the-art generative models for media along axes of creativity, efficiency, and diversity (source: 2024-08-01-Black Forest Labs-We are excited to announce the launch of.md). At launch the family came in three tiers — **FLUX Dev**, **FLUX Schnell** (the fast/distilled variant), and **FLUX Pro** — all immediately runnable on the **fal** inference platform (source: 2024-08-01-Burkay Gur-Congrats on the launch frens!.md). The Schnell tier being a distilled "fast" model is a concrete instance of [[distillation]] applied to diffusion. By late 2025 the family had advanced to **FLUX.2-dev** (source: 2025-11-25-merve-just putting this out there.md), so any references to the original FLUX tiers should be read as the 2024 generation.

On the closed side, **OpenAI's GPT image API** and ChatGPT image generation appear repeatedly. The viral early-2025 "Ghibli-style" trend is referenced humorously — making Ghibli art was effectively gated behind a ChatGPT subscription (source: 2025-03-27-Stutii-me trying to make Ghibli art without cha.md). Developers built tooling on top of the GPT image API, e.g. a vibe-coded prompt-library app (built with Replit Agent) that saves prompts, runs multi-variant generations, supports batch uploads, and makes parallel calls to OpenAI for throughput (source: 2025-04-26-matt palmer-I created a prompt library for the new G.md). See [[ai-coding-tools]] and [[building-llm-applications]] for the build side of this.

### Conditioning and inpainting

Modern image models are increasingly *controllable* rather than pure text-to-image. A concrete 2025-11 recipe: use **SAM3** segmentation masks for image conditioning on FLUX.2-dev to do **inpainting with point prompting** — click a point, SAM3 produces a mask, and FLUX regenerates only that region (source: 2025-11-25-merve-just putting this out there.md). This is a clean example of composing a [[multimodal-and-vision]] segmentation model with a generator. Segmentation foundation models like SAM are not yet covered elsewhere in this wiki.

### Prompting for image models

Prompt engineering for images has drifted toward highly structured, almost-schema-like prompts. One example is a fully **JSON-formatted prompt** specifying aesthetic tags, subject geometry (pose, proportions), a "clothing stack," environment, and lighting — alongside a flattened natural-language `final_text_prompt` for models that expect prose (source: 2025-11-17-Emily-{.md). This mirrors the [[structured-outputs]] trend on the text side and is a practical sub-case of general [[prompting-techniques]].

## Video generation and long-horizon coherence

Text-to-video's hard problem is *coherence over time* — keeping characters, scenes, and physics consistent across many frames. **Test-Time Training (TTT)** is one 2025 approach: a TTT module is an RNN-style block whose hidden state is itself a small ML model updated via gradient descent *at inference time*, giving the model an explicit, efficient memory mechanism. Combined with a **Diffusion Transformer (DiT)**, TTT was used to generate a full **one-minute Tom and Jerry cartoon** from an unseen text script — notable because most contemporaneous demos were only ~5 seconds (source: 2025-04-08-Xiaolong Wang-Test-Time Training (TTT) is now on Video.md). The "update the hidden state at test time via gradient descent" idea connects TTT to the broader [[reasoning-models]] theme of test-time compute, and the DiT backbone ties back to [[transformers-architecture]]. (One-minute coherence was a 2025 frontier; treat the specific length claim as a fast-moving benchmark.)

**Sora 2** (OpenAI's video model, ~late 2025) marks the point where synthetic video became good enough to flood social feeds. The archive's main Sora 2 source is a 22-point speculation thread on where the money and disruption land (source: 2025-10-01-GREG ISENBERG-i've been thinking about sora 2 (what it.md):

- **Cost of creation → zero**, so value migrates to *distribution* and *curation*; owners of big accounts/media pages "tax the flood," and distribution curators become the new gatekeepers (akin to VCs).
- **Likeness markets**: people rent their own faces ("rent my face for $99/month"); talent agencies pivot into "likeness funds" that securitize actors' faces and voices like IP portfolios. The Scarlett Johansson dispute is framed as the first domino, and a $1B+ likeness lawsuit is predicted to set legal precedent.
- **A "no-AI Instagram"** — networks that ban AI content and add verification layers — is predicted to be a $100M-$1B opportunity as feeds drown in Sora spam.
- **Tooling gold rush**: watermarking, copyright detection, and brand overlays become choke points when the world drowns in video.
- **Vertical content studios**: packaged prompts + workflows + export buttons for niches (Sora-for-real-estate, Sora-for-fitness), plus synthetic "how-to" teachers (Khan Academy cloned 1,000x).

These are speculative predictions, not facts — but they sketch the [[founder-and-product-strategy]], [[marketing-and-distribution]], and [[ai-safety-and-policy]] surface area around generative video. The verification/anti-AI-feed angle overlaps directly with deepfake concerns below.

## Generative world models

A distinct branch generates *interactive, navigable* environments rather than fixed clips — the model learns the dynamics of a world and lets you act within it. Two hobbyist reproductions in the archive:

- A neural network trained to **emulate a real forest trail** near the author's apartment, with a playable web demo — "world emulation via DNN" (source: 2025-04-26-Ollin Boer Bohan (✈️ CVPR June 3-7)-I trained a neural network to mimic a fo.md).
- A **tiny reproduction of Google's Genie** paper — which learns end-to-end interactive worlds purely from game video — rebuilt for **Atari Breakout** (source: 2025-05-15-Paras Chopra-Don't know who wants to hear this, but I.md).

Both show that learned, controllable world simulators are now within reach of individuals, not just frontier labs (see [[frontier-models]]). World models are an emerging area without a dedicated page in this wiki yet.

## Deepfakes and the verification problem

The flip side of cheap synthetic media is its misuse. **Deep-Live-Cam** went viral in 2025: an open-source tool that takes a single photo of a person and applies that face to a *live webcam feed* in real time, mirroring pose, lighting, and expressions (source: 2025-09-11-Wevolver-A software package called Deep-Live-Cam.md). Real-time, single-photo face-swapping is exactly the capability that makes the Sora-thread predictions about verification layers, likeness rights, and "no-AI" networks feel urgent (source: 2025-10-01-GREG ISENBERG-i've been thinking about sora 2 (what it.md). This is core [[ai-safety-and-policy]] territory and connects to [[open-source-projects]].

## Learning resources

The archive is rich in pointers for learning diffusion (collected here and cross-listed under [[learning-resources]]):

- **@isaacbautistas** — video on the math behind diffusion, stat-mech inspiration, and a DDPM implementation; recommended as an intuitive first resource (source: 2025-10-14-eigenron-btw, @isaacbautistas has an awesome vide.md).
- A "goated" diffusion **blog** that reportedly gives a new perspective on every reread (source: 2025-11-12-himanshu-this has to be the goated blog on diffus.md).
- **Julia Turc (@juliarturc)** YouTube channel — well-structured, visually rich videos on language diffusion models (source: 2025-12-02-Adithya S K-These youtube videos are a banger to und.md).
- A free, comprehensive **deep generative models course** by the founders of **Inception Labs**, combining videos, slides/notes, papers, and projects (source: 2026-02-25-himanshu-on a side note, the founders of inceptio.md).
- **U-Net** videos + the biomedical-segmentation paper as a prerequisite to diffusion (source: 2025-06-04-Hashmitha-☆83.md).
- Alec Helbling's interactive article on the geometric intuition of **Rectified Flows** (source: 2026-01-16-Alec Helbling-I wrote an interactive article explainin.md).

## Related pages

- [[multimodal-and-vision]]
- [[model-architectures]]
- [[transformers-architecture]]
- [[distillation]]
- [[reasoning-models]]
- [[structured-outputs]]
- [[prompting-techniques]]
- [[ai-coding-tools]]
- [[ai-safety-and-policy]]
- [[learning-resources]]
- [[deep-learning-fundamentals]]
- [[founder-and-product-strategy]]
---
