---
# Multimodal & Vision Models

**Summary**: How vision-language models (VLMs) see, read, and reason about images — covering the CLIP/DINO foundation, spatial-reasoning failures and fixes, OCR and document AI, vision-based RAG, local/real-time deployment, and the learning resources that map the field.

**Sources**: 2024-06-04-An-Chieh Cheng-🌟Introducing 🤖SpatialRGPT Grounded S.md, 2024-09-28-Adithya S K-Vision-based(Colapli) RAG is becoming po.md, 2024-11-24-Mervin Praison-🎯 Fine-tuning Llama 3.2 Vision Model fo.md, 2025-03-07-Bilawal Sidhu-New 42 min deep dive Using Claude, Gemi.md, 2025-04-18-Sean Welleck-And to finish off, Lectures 21 - 23.md, 2025-05-02-Shiqi Chen-🚀🔥 Thrilled to announce our ICML25 pap.md, 2025-05-13-Vaibhav (VB) Srivastav-you can actually just do things - that's.md, 2025-06-15-Phillip Isola-Our computer vision textbook is now avai.md, 2025-08-26-Eugene Yan-lol I guess I have to send an image. get.md, 2025-08-28-Caglar-Video lectures, MIT MAS.S60 How To AI (A.md, 2025-08-28-Paul Liang-A bit late, but finally got around to po.md, 2025-09-05-Stanford Online-New Stanford CS231N Deep Learning for Co.md, 2025-09-11-Wevolver-A software package called Deep-Live-Cam.md, 2025-09-18-Jochem Gietema-Liked this talk by @giffmana about compu.md, 2025-10-14-merve-the team at @Alibaba_Qwen literally cook.md, 2025-10-16-Surya-To solve AGI, we must first solve Geogue.md, 2025-10-24-Parul Pandey-I had written a blog some time back on @.md, 2025-10-26-merve-friendly reminder that I have a repo ful.md, 2025-10-30-Math Cafe-UC Berkeley's Modern Computer Vision.md, 2025-11-17-Niels Rogge-This is a phenomenal video by @jbhuang06.md, 2025-11-19-Manling Li-While discussing spatial intelligence of.md, 2025-11-25-merve-just putting this out there.md, 2026-04-21-spacy-very cool writeup on applying RLM and DS.md, 2026-04-26-Linus ✦ Ekenstam-You must try this..md

**Last updated**: 2026-06-06

---

A **vision-language model (VLM)** connects a vision encoder to a language model so the system can take images (and sometimes video) as input alongside text. The bookmarks here trace the field from its representation-learning foundations through the practical 2025-2026 wave of OCR, document understanding, spatial reasoning, and locally-runnable VLMs.

## The representation-learning foundation

Modern vision models rest on a handful of seminal self-supervised and contrastive methods. A recommended 15-minute video by Jia-Bin Huang (@jbhuang0604) walks through the canonical lineage: **CLIP** (contrastive image-text pretraining), **SimCLR** (contrastive self-supervised learning), and **DINO v1/v2/v3** (self-distillation with no labels) (source: 2025-11-17-Niels Rogge-This is a phenomenal video by @jbhuang06.md). Niels Rogge highlights one curious DINO design choice — a 65k-neuron output head — as a "brilliant idea" worth studying (source: 2025-11-17-Niels Rogge-This is a phenomenal video by @jbhuang06.md). CLIP and LLaVA also anchor the academic curriculum: Sean Welleck's course devotes "Multimodal I" to CLIP/LLaVA and "Multimodal II" to VQVAE/Chameleon (source: 2025-04-18-Sean Welleck-And to finish off, Lectures 21 - 23.md). These contrastive and self-distillation methods are really about learning [[embeddings-and-representations]] that line up across modalities; the cross-modal fusion itself is built on the [[attention-mechanisms]] of the underlying [[transformers-architecture]].

## Spatial reasoning is a known weakness — and the cause is mechanistic

A recurring theme is that VLMs are surprisingly bad at spatial questions ("where is A relative to B"). This was being attacked from two angles across 2024-2025:

- **Architectural / data approach (2024):** SpatialRGPT is a region-level VLM that ingests arbitrary region proposals (bounding boxes or masks) and answers complex 2D and 3D spatial-reasoning questions (source: 2024-06-04-An-Chieh Cheng-🌟Introducing 🤖SpatialRGPT Grounded S.md).
- **Mechanistic-interpretability approach (2025):** An ICML 2025 paper, "Why Is Spatial Reasoning Hard for VLMs? An Attention Mechanism Perspective on Focus Areas," opens the black box (sources: 2025-05-02-Shiqi Chen-🚀🔥 Thrilled to announce our ICML25 pap.md; 2025-11-19-Manling Li-While discussing spatial intelligence of.md).

The 2025 finding is the sharpest claim in this collection: although visual tokens make up ~90% of the input, they receive only ~10% of the model's attention, and there is an "attention sink" effect for vision tokens analogous to the one seen in text (source: 2025-11-19-Manling Li-While discussing spatial intelligence of.md). Crucially, simply forcing the model to attend *more* to vision does not help; what works is **sharpening** attention onto the *correct* region. The authors propose **adaptive attention sharpening** (sharpen when the model is confident, smooth when unsure), which lifted accuracy on the controlled_A split of the "What's Up" benchmark from 48.2% to 98.2% (source: 2025-11-19-Manling Li-While discussing spatial intelligence of.md). The authors themselves frame this as an interpretability probe rather than a robust production method (source: 2025-11-19-Manling Li-While discussing spatial intelligence of.md). This attention-distribution finding connects directly to broader work on [[attention-mechanisms]] and attention sinks, and is a concrete entry for [[llm-evaluation]] benchmarking of spatial skills.

## OCR and document understanding became table stakes

By 2025, OCR shifted from a dedicated pipeline component to something general VLMs do out of the box. Eugene Yan offhandedly notes getting Claude to do OCR on an image as a casual, expected capability (source: 2025-08-26-Eugene Yan-lol I guess I have to send an image. get.md). Alibaba's Qwen team released a **Qwen3-VL cookbook** demonstrating a spectrum of vision tasks — OCR, object grounding, and more — in one model (source: 2025-10-14-merve-the team at @Alibaba_Qwen literally cook.md). This is a clear progression from 2024, when document-AI workflows still leaned on separate OCR engines: VARAG, a "vision-first" RAG engine from 2024, benchmarked **Simple OCR RAG** as a distinct baseline against vision-native approaches (source: 2024-09-28-Adithya S K-Vision-based(Colapli) RAG is becoming po.md). As of 2026-06-06, treating OCR as a built-in VLM feature rather than a bolt-on engine is the dominant pattern.

## Vision-based RAG and multimodal retrieval

VARAG (Vision Augmented Retrieval and Generation) is a platform built to compare four document-retrieval strategies side by side: Simple OCR RAG, VisionRAG, **ColPali**, and Hybrid ColPali (source: 2024-09-28-Adithya S K-Vision-based(Colapli) RAG is becoming po.md). ColPali-style approaches embed document *page images* directly rather than extracting text first, which matters for layout-heavy PDFs. This sits at the intersection of this page and [[retrieval-augmented-generation]] / [[vector-search]]; the multimodal embeddings it relies on are covered under [[embeddings-and-representations]]. A later (2026) writeup explores applying RLM (reasoning language models) and **DSPy** to multimodal data, suggesting the structured-prompting and reasoning toolchain is being extended from text into images (source: 2026-04-21-spacy-very cool writeup on applying RLM and DS.md) — relevant to [[reasoning-models]], [[prompting-techniques]], and [[structured-outputs]].

## RL for VLMs and emerging capabilities (geolocation, "GeoGuessr")

VLMs are now being post-trained with reinforcement learning, not just supervised fine-tuned. Surya (@sdand) built **vlm-gym**, a from-scratch RL gym in JAX for **Qwen3VL-4B**, plus a **Geospot** environment that teaches the model image geolocation (GeoGuessr-style), finding that VLMs can in fact learn to geo-guess via RL (source: 2025-10-16-Surya-To solve AGI, we must first solve Geogue.md). This is an applied instance of [[reinforcement-learning-for-llms]] carried into the visual domain. Adjacent emerging/novelty capabilities in the bookmarks: GPT Image-2 doing "palm reading" from photos given the right prompt (source: 2026-04-26-Linus ✦ Ekenstam-You must try this..md), and creative pipelines that chain Claude 3.7, Gemini, and Grok 3 for 3D city simulation, video annotation, and shot lists (source: 2025-03-07-Bilawal Sidhu-New 42 min deep dive Using Claude, Gemi.md).

## Running VLMs locally and in real time

A 2025 demo shows a VLM running fully locally on a Mac, processing a webcam feed in real time (source: 2025-05-13-Vaibhav (VB) Srivastav-you can actually just do things - that's.md) — a milestone for [[open-models]] and on-device [[inference-optimization]]. Separately, the viral Deep-Live-Cam takes a single source photo and maps that face onto a live webcam feed, mirroring pose, lighting, and expressions in real time (source: 2025-09-11-Wevolver-A software package called Deep-Live-Cam.md); it is explicitly flagged as deepfake technology, which ties into [[ai-safety-and-policy]].

## Fine-tuning, distillation, and tooling

Adapting VLMs to a domain is now well-trodden. A tutorial covers fine-tuning **Llama 3.2 Vision** for medical imaging using **Unsloth** for ~2x faster training, then saving and uploading to Hugging Face (source: 2024-11-24-Mervin Praison-🎯 Fine-tuning Llama 3.2 Vision Model fo.md) — see [[fine-tuning]] and [[parameter-efficient-tuning]]. Merve Noyan maintains a repo of tutorials spanning VLMs, classic computer vision, and **Omni models**, covering everything from fine-tuning to distillation (source: 2025-10-26-merve-friendly reminder that I have a repo ful.md), the latter overlapping with [[distillation]]. On the data side, Hugging Face **AI Sheets** added vision support, letting you extract, clean, and enrich image-and-text data inside a spreadsheet using open models — pitched as a way to build small classroom-ready datasets (source: 2025-10-24-Parul Pandey-I had written a blog some time back on @.md); this is a [[datasets-and-data-quality]] and [[synthetic-data]] concern. For segmentation-driven editing, SAM3 masks can be used for image conditioning on FLUX.2-dev to do inpainting with point prompting (source: 2025-11-25-merve-just putting this out there.md), bridging this page to [[image-generation]].

## Learning resources

The collection points to a strong syllabus for vision and multimodal AI:

- **MIT computer vision textbook** — free online at visionbook.mit.edu, by Phillip Isola and collaborators, with interactive search and beta LLM integration in progress (source: 2025-06-15-Phillip Isola-Our computer vision textbook is now avai.md).
- **Stanford CS231N — Deep Learning for Computer Vision** — new lecture recordings taught by Fei-Fei Li, Ehsan Adeli, Justin Johnson, and Zane Durante (source: 2025-09-05-Stanford Online-New Stanford CS231N Deep Learning for Co.md).
- **MIT MAS.S60 — How to AI (Almost) Anything** (spring 2025), by Paul Liang — lectures on deep learning, foundation models, and multimodal AI spanning language, vision, audio, sensors, music, and art (sources: 2025-08-28-Paul Liang-A bit late, but finally got around to po.md; 2025-08-28-Caglar-Video lectures, MIT MAS.S60 How To AI (A.md).
- **UC Berkeley — Modern Computer Vision** — full lecture-video playlist on YouTube (source: 2025-10-30-Math Cafe-UC Berkeley's Modern Computer Vision.md).
- **Lucas Beyer (@giffmana) — "Computer vision in the age of LLMs"** — a talk with published summary notes by Jochem Gietema (source: 2025-09-18-Jochem Gietema-Liked this talk by @giffmana about compu.md).
- Sean Welleck's multimodal lectures on CLIP/LLaVA and VQVAE/Chameleon (source: 2025-04-18-Sean Welleck-And to finish off, Lectures 21 - 23.md).

See [[learning-resources]] and [[deep-learning-fundamentals]] for the broader course index.

## Related pages

- [[embeddings-and-representations]]
- [[attention-mechanisms]]
- [[retrieval-augmented-generation]]
- [[reinforcement-learning-for-llms]]
- [[image-generation]]
- [[fine-tuning]]
- [[open-models]]
- [[learning-resources]]
- [[llm-evaluation]]
- [[reasoning-models]]
---
