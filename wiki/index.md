# LLM Wiki — Index

**Summary**: Table of contents for a personal AI/ML knowledge base synthesized from 1513 X bookmarks (2023-07-31 to 2026-08-30).

**Last updated**: 2026-08-30

---

62 concept pages across 12 categories. See [[log]] for the change history.

## LLM Foundations & Architecture

- [[transformers-architecture|Transformer Architecture]] — End-to-end transformer forward pass, block components, design history, modern variants, and the 2017-still-wins debate. _(16 sources)_
- [[attention-mechanisms|Attention Mechanisms]] — Self-attention (Q/K/V), multi-head, the modern variant zoo (GQA/MLA/SWA/DSA), Flash Attention and custom kernels, paged attention, attention sinks, and VLM spatial-reasoning failures. _(23 sources)_
- [[model-architectures|Alternative Model Architectures]] — Model designs beyond the dense Transformer: sparse MoE, state-space/RNN models (Mamba, TTT), diffusion LLMs, and hybrid designs (2024-2026). _(12 sources)_
- [[tokenization|Tokenization]] — How LLMs turn text into token IDs — BPE, vocabularies, byte-level encoding, the "tokenizer-free" debate, failure modes, and token-efficient formats like TOON. _(6 sources)_
- [[embeddings-and-representations|Embeddings & Representations]] — Embedding types (dense/sparse/Matryoshka/multi-vector), long-context embedding, the LLM2Vec-Gen generative-embedding shift, and HNSW/ANN indexing. _(13 sources)_
- [[long-context-and-positional-encoding|Long Context & Positional Encoding]] — RoPE/NTK context-window extension, the "Context Rot" degradation finding, and the 2026 shift to Recursive Language Models that treat long context as an external environment. _(7 sources)_
- [[scaling-laws|Scaling Laws]] — Predictability of scaling, the four-bottlenecks/compute-scarcity framework, Ultra-Scale Playbook parallelism techniques, and scaling RL on 1T+ models. _(5 sources)_

## Training & Post-Training

- [[pretraining|Pretraining]] — How LLM base models are built: pretraining data and curation, objectives, optimizers, the full pre/mid/post pipeline, open playbooks, minimal from-scratch repos, and autonomous research tuning. _(19 sources)_
- [[fine-tuning|Fine-Tuning]] — Supervised fine-tuning and the post-training pipeline: SFT vs RL ceilings, data design, the toolchain, domain/multimodal adaptation, and what fine-tuning can't undo. _(37 sources)_
- [[parameter-efficient-tuning|Parameter-Efficient Tuning]] — LoRA, QLoRA, DoRA and adapters for adapting LLMs cheaply; the "LoRA Without Regret" finding, PEFT+RL, and ES fine-tuning. _(12 sources)_
- [[rlhf-and-alignment|RLHF & Alignment]] — Post-training alignment of LLMs: RLHF, DPO, preference data, reward models, RLVR, and the SFT-vs-RL debate. _(18 sources)_
- [[reinforcement-learning-for-llms|Reinforcement Learning for LLMs]] — PPO/GRPO/REINFORCE algorithms, RLVR for reasoning and tool use, exploration and reward-hacking failure modes, and the RL-environments tooling ecosystem. _(41 sources)_
- [[reasoning-models|Reasoning Models & Test-Time Compute]] — o1/o3/R1-style reasoning, test-time compute, GRPO and RL exploration, verifiers, KV-cache/test-time training, and serving pitfalls. _(21 sources)_
- [[distillation|Model Distillation]] — Knowledge distillation: teacher-student training, logits distillation tooling (DistillKitPlus), on-policy distillation (OPD), expert-to-unified-checkpoint, and quantization-aware distillation. _(11 sources)_
- [[synthetic-data|Synthetic Data]] — Generating training data with LLMs — synthetic SFT/RL examples, programmatic verification, scaling lessons, and mode-collapse risk. _(11 sources)_
- [[datasets-and-data-quality|Datasets & Data Quality]] — Curating, filtering, deduplicating, and model-based quality-scoring of LLM training data, plus open dataset collections and AI-text detection. _(6 sources)_

## Inference & Systems

- [[quantization|Quantization]] — Low-precision LLM inference: INT8/4-bit, GGUF/AWQ/GPTQ/EXL2/FP8 formats, KV-cache compression (TurboQuant), and the llama.cpp/bitsandbytes/vLLM tooling stack. _(17 sources)_
- [[inference-optimization|Inference Optimization & Serving]] — Making LLMs fast and cheap to serve: KV cache and its compression, paged attention, continuous batching, prefix/prompt caching, speculative decoding, prefill/decode disaggregation, vLLM/SGLang, and throughput/latency tradeoffs. _(76 sources)_
- [[gpu-cuda-and-kernels|GPUs, CUDA & Kernels]] — GPU hardware mental models, matmul/kernel optimization, CUDA/Triton/Mojo/ThunderKittens, and the learning path for GPU performance engineering. _(51 sources)_
- [[distributed-training-and-systems|Distributed Training & ML Systems]] — Parallelism strategies (DP/TP/PP/EP/FSDP/ZeRO), memory and communication tricks, cluster infra (NVLink/InfiniBand/Slurm/k8s/containers), MoE training pain points, vLLM serving internals, and the canonical scaling learning resources. _(33 sources)_

## Prompting & Context

- [[prompting-techniques|Prompting Techniques]] — General prompt engineering: the technique taxonomy (zero/few-shot, ICL, ensembling, self-criticism), practical tricks, automated prompt optimization (APE/SSPO/GEPA), and Karpathy's proposed "system prompt learning." _(18 sources)_
- [[chain-of-thought-prompting|Chain-of-Thought & Reasoning Prompts]] — Prompt-time step-by-step reasoning — standard CoT, the self-verifying Reverse CoT (RCoT) variant, and the canonical guides (Google's whitepaper) that teach them. _(3 sources)_
- [[prompt-patterns-and-system-prompts|Prompt Patterns & System Prompts]] — Reusable prompt scaffolds: XML role/task/format templates for Claude, a 287-technique o3 tutor system prompt, prompt optimizers, and JSON-structured image prompts. _(5 sources)_
- [[structured-outputs|Structured Outputs]] — Getting reliable typed data from LLMs: instructor + Pydantic + function-calling with retries, and the token-efficient TOON serialization format. _(3 sources)_
- [[context-engineering|Context Engineering]] — Curating what goes in the context window: context rot, KV-cache tactics, token-efficient skills, recursive workarounds, and self-managing context. _(13 sources)_

## Agents & Tools

- [[llm-agents|LLM Agents]] — Core LLM agent concepts and design — ReAct/CodeAct, the agent loop and harness, tools and skills, memory and continual learning, autonomy, and self-improving research agents. _(33 sources)_
- [[agentic-workflows|Agentic Workflows & Patterns]] — How agentic systems are wired and run in practice: agent loops, deep/planning agents, multi-agent orchestration, harness/skills engineering, eval loops, and 2026 autonomous autoresearch. _(41 sources)_
- [[tool-use-and-function-calling|Tool Use & Function Calling]] — How LLMs call tools/APIs: tool-design philosophy, browser automation, self-generated tools, and agent-first CLIs/drivers/DB extensions. _(8 sources)_
- [[model-context-protocol|Model Context Protocol (MCP)]] — Open protocol connecting LLM hosts to external tools via servers; covers 2025 adoption, paid-server businesses, and the 2026 skills-vs-MCP debate. _(8 sources)_
- [[multi-agent-systems|Multi-Agent Systems]] — Orchestrator-worker hierarchies, sub-agent fan-out, adversarial debate, and swarm simulation — plus the open debate over when multi-agent beats a single deep agent and the tooling (worktrees, shared filesystems, terminals) that makes it work. _(20 sources)_
- [[coding-agents|Coding Agents]] — How autonomous/assisted coding agents (Claude Code, Codex, Cline, OpenClaw) work, what they build end-to-end, plus patterns, memory, and honest limitations. _(35 sources)_
- [[claude-code|Claude Code]] — Anthropic's terminal coding-agent CLI: agentic-search architecture, skills/plugins/hooks/MCP extensibility, CLAUDE.md discipline, cost workarounds, and real-world multi-agent workflows. _(42 sources)_
- [[ai-coding-tools|AI Coding Tools]] — Survey of AI coding tools (Cursor, Copilot, Claude Code, Codex, Gemini CLI, Gas Town, Pi, CodeWiki) and the workflows, cost hacks, and vibe-coding debates around them, 2023-2026. _(18 sources)_

## Retrieval & Memory

- [[retrieval-augmented-generation|Retrieval-Augmented Generation (RAG)]] — RAG pipelines, chunking, hybrid search, reranking, graph/multimodal RAG, and the 2026 agentic-search-vs-RAG debate. _(27 sources)_
- [[vector-search|Vector Databases & Search]] — Embedding types, HNSW/ANN indexing, quantization, late-interaction (PLAID/ColBERT), and the retrieval-quality techniques that beat swapping embedding models. _(12 sources)_
- [[agent-memory-and-knowledge|Agent Memory & Knowledge]] — Long-term agent memory: CoALA memory types, two-tier and hierarchical architectures, knowledge graphs, self-improving "dreaming" systems, and the memory-vs-continual-learning debate. _(19 sources)_

## Building & Evaluating LLM Apps

- [[building-llm-applications|Building LLM Applications]] — End-to-end LLM app building: software-first architecture, structured outputs, RAG, caching, observability, the evolving stack, and learning paths. _(32 sources)_
- [[llm-evaluation|LLM Evaluation & Benchmarks]] — Measuring LLM and agent quality — eval datasets, LLM-as-judge calibration, agent/coding benchmarks (SWE-bench, Tau-Bench), RAG evals, hallucination, and tooling. _(24 sources)_
- [[llm-observability|LLM Observability & Monitoring]] — Tracing, logging, and monitoring LLM/agent systems — from MLOps/SRE stacks (Prometheus, OpenTelemetry) to LLM-native platforms, insight engines, and AI-SRE. _(9 sources)_
- [[ai-product-design|AI Product Design]] — UX and product thinking for AI features: prompt-as-interface, personal software, AI-native education, generated artifacts, and judgment as the human moat. _(9 sources)_
- [[ai-engineering-practices|AI Engineering Best Practices]] — Production engineering discipline for AI systems: reliability, cost control (prompt caching), RAG/caching gotchas, backend/infra skills, and the limits of vibe coding. _(32 sources)_

## Modalities

- [[multimodal-and-vision|Multimodal & Vision Models]] — VLMs and vision: CLIP/DINO foundations, spatial-reasoning failures and attention-sharpening fixes, OCR/document AI, vision RAG (ColPali), RL for VLMs, local/real-time deployment, and learning resources. _(24 sources)_
- [[speech-and-audio|Speech & Audio]] — ASR (Whisper, LFM2-Audio), TTS (Kokoro, Hinglish, production serving), diarization, accent classification, and on-device speech inference via WebGPU/llama.cpp. _(8 sources)_
- [[image-generation|Image Generation & Diffusion]] — Diffusion and flow-based image/video generation — DDPM, rectified flows, U-Net; FLUX, Sora 2, GPT image API; world models; deepfakes; and learning resources. _(18 sources)_

## Models, Labs & Ecosystem

- [[frontier-models|Frontier Model Releases]] — Chronicle of frontier/near-frontier model launches 2024-2026 (Claude, GPT, Gemini, Kimi, GLM, DeepSeek, INTELLECT-3, Mercury 2 diffusion LLM, Gemma 4) with scale, capabilities, and shifting competitive picture. _(26 sources)_
- [[open-models|Open Models & Weights]] — Open-weight model families (Llama, Qwen, Gemma, DeepSeek, FLUX), the Hugging Face ecosystem, and the 2024-2026 rise of local inference via Ollama, llama.cpp, MLX, and vLLM. _(27 sources)_
- [[ai-labs-and-industry|AI Labs & Industry News]] — Frontier and open AI labs (Anthropic, OpenAI, Google/DeepMind, Meta FAIR, Mistral, Kimi, Cerebras, AMI Labs), their launches and hiring, plus macro debates on compute scarcity and the AI bubble. _(22 sources)_

## Learning & Career

- [[learning-resources|Learning Resources]] — Curated index of the highest-signal free courses, textbooks, lectures, blogs, roadmaps, and hands-on projects for learning AI/ML, LLMs, math, and systems engineering. _(96 sources)_
- [[math-foundations|Mathematical Foundations]] — Linear algebra, calculus, probability, stats and optimization for ML — key results (matrices as graphs, why regularization works, mode connectivity, random projections, attention as kernel regression) plus a curated map of recommended books and roadmaps. _(25 sources)_
- [[deep-learning-fundamentals|Deep Learning Fundamentals]] — Neural net basics, backprop, optimizers, loss-landscape geometry, and the build-from-scratch ethos for understanding deep learning. _(32 sources)_
- [[research-reading|Research Papers & Reading]] — How to read AI/ML papers efficiently, curated reading lists, paper discovery/tracking tools, researcher blogs, surveys, and notable papers from the bookmarks. _(50 sources)_
- [[career-and-interviews|Career & Interview Prep]] — ML/SWE interview prep, job hunting, and career advice — the shift from reciting attention to implementing it live, the DSA/LLD/HLD/behavioral stack, AI-engineer roadmaps, and frontier-lab hiring. _(50 sources)_
- [[productivity-and-workflow|Productivity & Workflow]] — AI-augmented personal knowledge management, Python/terminal tooling, learning workflows (reading papers, escaping tutorial hell), and the case for writing and high agency. _(34 sources)_

## Business & Startups

- [[ai-startups|AI Startups & Fundraising]] — Founder-facing tactics for building AI startups: idea sourcing, pre-seed checks and accelerators, productized AI services, MCP/agent businesses, and the Sora-2 opportunity landscape. _(20 sources)_
- [[founder-and-product-strategy|Founder & Product Strategy]] — Founder lessons across bootstrap vs. raise, pre-seed funding paths, AI-assisted idea-finding, distribution, and a curated index of who to learn from. _(16 sources)_
- [[marketing-and-distribution|Marketing, Growth & Distribution]] — Zero-budget growth playbooks from indie makers: launch platforms, short-form video, SEO/directories, ASO, trend research, and emerging agentic "AI CMO" marketing. _(18 sources)_
- [[indie-hacking-and-saas|Indie Hacking & SaaS]] — Bootstrapped/solo-founder playbooks: idea validation, zero-budget distribution, short-form video, ASO/SEO directories, pricing, cheap infra, and the 2026 AI-wrapper wave. _(15 sources)_

## Tools, Industry & Misc

- [[developer-tools-and-languages|Developer Tools & Languages]] — Languages (Python, TS/JS, C/C++, Rust, Go, Mojo), their tooling/frameworks, and the database, OS, and concurrency substrate behind modern backend dev. _(40 sources)_
- [[open-source-projects|Notable Open-Source Projects]] — Catalog of specific OSS AI/ML and dev tools — vLLM, mini-SGLang, Nanobot, PufferLib, RAG-Anything, ty, DumPy and more — with snapshot/outdated flags. _(37 sources)_
- [[ai-safety-and-policy|AI Safety, Ethics & Policy]] — Interpretability tooling, alignment red-teaming, agent security, AGI-definition debates, AI-driven science, and the human costs of frontier AI development. _(16 sources)_
- [[industry-commentary|Industry Commentary & Trends]] — Hot takes, predictions and meta-commentary on AI: the chat→code→environments arc, the vibe-coding debate, over-hyped vs bubble tension, AI-for-science, and eroding-fundamentals worries. _(39 sources)_
- [[misc-and-uncategorized|Miscellaneous]] — Catch-all for off-topic bookmarks: remote-work/visa job lists, reading and podcast recommendations, CS/systems fundamentals, health protocols, and AI-in-surprising-domains curiosities. _(30 sources)_

