# Wiki Log

Append-only record of all wiki operations.

---

## 2026-06-06 — Initial bulk import

- **Source**: bulk import of 1314 X (Twitter) bookmarks from `x-bookmarks/` (post dates 2023-07-31 to 2026-06-06).
- **Created**: 62 theme-based concept pages across 12 categories, plus this log and `index.md`.
- **Method**: multi-agent ingest — 33 parallel readers tagged every bookmark against a fixed 62-slug taxonomy; one synthesis agent per concept page read the assigned sources and wrote an interlinked page with inline (source: ...) citations.
- **Cross-source handling**: 202 contradictions / outdated-claim flags recorded across pages (sources span 3 years; newer claims flagged where they supersede older ones).
- **Suggested future pages** (concepts cited but without their own page): mixture-of-experts (8), kv-cache (5), flash-attention (5), test-time-training (4), vibe-coding (4), world-models (4), mechanistic-interpretability (3), recursive-language-models (3), process-reward-models (3), mlops (3), diffusion-language-models (2), toon-format (2), colbert-late-interaction (2), context-rot (2), autoresearch (2).
- **Taxonomy gaps flagged by taggers**: systems-programming (3), mechanistic-interpretability (2), robotics-and-embodied-ai (1), graph-neural-networks (1), cryptography-and-zkp (1), data-structures-and-algorithms (1), systems-programming-and-os (1), ai-for-science (1).

## 2026-06-06 — Coverage backfill + ingestion ledger

- **Backfilled** the 3 bookmarks the initial tagging pass missed, into existing pages: [[math-foundations]] (MIT "Mathematics for Computer Science", free 1048-page book), [[industry-commentary]] (Conference for AI Scientists 2026 — AI must be primary author), and [[misc-and-uncategorized]] (a "Security Concepts Every Developer Should Know" infographic). **Coverage is now 1,316 / 1,316.**
- **Added `ingest-manifest.tsv`** — an append-only ledger with one row per ingested bookmark, keyed by the tweet's stable `id:` (ASCII digits, unlike the special-character filenames). This is the source of truth for what has been ingested.
- **Incremental ingest going forward**: extract `id:` from every `x-bookmarks/*.md`, diff against column 1 of `ingest-manifest.tsv`; the difference is exactly the newly-added bookmarks. Ingest only those into the existing concept pages (or new ones from the "suggested future pages" list above), then append their ids to the manifest and add a log entry here.

## 2026-06-08 — Incremental ingest (9 new bookmarks)

- **Diff**: 1,325 bookmark ids vs 1,316 in the manifest → 9 new (post dates 2026-05-30 to 2026-06-07). Ingested directly (small batch). **Coverage is now 1,325 / 1,325.**
- **Pages updated**:
  - [[distillation]] — new "Hinton's dark knowledge" foundational section (Shuangfei Zhai on the robustness of distillation, dark14.pdf).
  - [[inference-optimization]] — added vLLM × RedHat × DeepLearning.AI free optimize→deploy→benchmark course, and Dan Kornas's `ai-inference-resources` curated study path.
  - [[distributed-training-and-systems]] — added CMU SEI "A Hitchhiker's Guide to ML Training Infrastructure" to the canonical learning resources.
  - [[ai-safety-and-policy]] — added agent-skill supply-chain security: skill-check (skills.repello.ai) for vetting skills.
  - [[learning-resources]] — added Tech with Mak's curated engineering-blogs list.
  - [[misc-and-uncategorized]] — added the "memory wall from first principles" CS guide (Abhishek).
- **No-content bookmarks**: 2 of the 9 (Machina `2060736517564477901`, monokern `2061044198418031017`) are bare t.co links with no recoverable text — recorded in the manifest as seen, but they touch no page.
- **Manifest + index**: appended 9 ids to `ingest-manifest.tsv`; bumped per-page source counts and header totals in [[index]].

## 2026-06-12 — Incremental ingest (8 new bookmarks)

- **Diff**: 1,333 bookmark ids vs 1,325 in the manifest → 8 new (post dates 2026-06-04 to 2026-06-12). Ingested directly (small batch). **Coverage is now 1,333 / 1,333.**
- **Pages updated**:
  - [[math-foundations]] — Arjun Virk's handwritten ~200-page "ML foundations and math from scratch" guide (neural nets, classical ML, hardware/CUDA).
  - [[claude-code]] — Matt Pocock's `/teach` "junior-to-senior" skill, added to the skills section.
  - [[agentic-workflows]] — "Loop Engineering" explainer (Vivienne Su), an accessible framing of skills/worktrees/sub-agents/memory.
  - [[agent-memory-and-knowledge]] — Himanshu's consolidated agent-harness-and-memory resource list.
  - [[learning-resources]] — 0xkato's "LLMs explained without the math" beginner explainer.
  - [[misc-and-uncategorized]] — Abhishek's "build a VM" aha article, and shreshth mohan's Bangalore hiking-trails directory (off-topic).
- **No-content bookmark**: 1 of the 8 (Bhavya Goyal `2063297218422198424`, "need to explore the infra stuff" + image, no recoverable text) recorded in the manifest as seen but touches no page.
- **Manifest + index**: appended 8 ids to `ingest-manifest.tsv`; bumped per-page source counts and header totals in [[index]].

## 2026-06-15 — Incremental ingest (11 new bookmarks)

- **Diff**: 1,344 bookmark ids vs 1,333 in the manifest → 11 new (post dates 2026-06-06 to 2026-06-14). Ingested directly. **Coverage is now 1,344 / 1,344.**
- **Pages updated** (4 content-bearing bookmarks):
  - [[claude-code]] — enriched the Matt Pocock `/teach` skill entry: built from "10 years of teaching," general-purpose ("can teach you anything," Rubik's-cube example), not just programming.
  - [[career-and-interviews]] — "LeetCode for Software Design" practice platform (javinpaul), and vivek's free AI-fellowships guide.
  - [[learning-resources]] — Siddarth Pai's foundation-models study path (Wisconsin CS639, MIT 6.824 distributed systems).
- **No-content bookmarks**: 7 of the 11 are bare "Bookmark"/image-only/link-only tweets with no recoverable text (Xiuyu Li `2063295181131247674`, Lance Martin `2064397389189071163`, vivek `2064686372737454155`, Parth Jadhav `2065705939509133515`, Harsh `2065801122494001516`, deep `2066162762531958963`, Aakash Mallik `2066170638965125282`) — recorded in the manifest as seen, but they touch no page.
- **Manifest + index**: appended 11 ids to `ingest-manifest.tsv`; bumped per-page source counts and header totals in [[index]].

## 2026-06-15 — Incremental ingest (70 new bookmarks, multi-agent)

- **Diff**: 1,414 bookmark ids vs 1,344 in the manifest → 70 new (post dates span to 2026-06-30). **Coverage is now 1,414 / 1,414.** (Note: some new bookmark filenames carry post dates later than the ingest date — a scraper quirk; the index range end was set to the max filename date, 2026-06-30.)
- **Method**: large batch, so used a **multi-agent workflow** — 6 subagents, each owning a disjoint set of concept pages (no file conflicts); the main agent verified every dispatched filename landed in its target page, then centrally updated [[index]], the manifest, and this log. 49 content-bearing bookmarks folded across **24 pages**; ~21 bare link/image/one-liner stubs recorded in the manifest only.
- **Pages updated**:
  - [[inference-optimization]] (+6) — DeepLearning.AI×RedHat vLLM course details, Amazon latency talk, inference-engines↔datacenters compilation, GLM-5.2 280 tok/s (Dynamo+NVFP4+MTP), LMCache-on-MacBook, kernel/memory-level talk.
  - [[quantization]] (+1) — FP8 pretraining scaling (per-tensor / blockwise / MXFP8).
  - [[gpu-cuda-and-kernels]] (+4) — Decompose-K Triton kernel, CMU Modern GPU Programming book, GPU Mode, Awesome GPU Engineering.
  - [[distributed-training-and-systems]] (+1) — Jino Rohit's ML-systems notes.
  - [[distillation]] (+2) — Nathan Lambert's OPD/synthetic-data lecture; AVB's HF OPD article.
  - [[scaling-laws]] (+1) — Lilian Weng's scaling-laws post (Kaplan vs Chinchilla).
  - [[pretraining]] (+1) — Akshay's GPT-from-scratch repo.
  - [[reinforcement-learning-for-llms]] (+2) — AVB's SLM/GRPO video; OnlyLabs RL-env hiring tracker.
  - [[long-context-and-positional-encoding]] (+2) — Arcee AFM-4.5B → 64k context.
  - [[llm-agents]] (+1) — Yu Su's open near-frontier Deep Research Agent.
  - [[agentic-workflows]] (+2) — Andrew Ng "loops" prediction; NeetCode's plain-English loops explainer.
  - [[coding-agents]] (+1) — xjdr's agent-native SCM ("ncode") critique of git/GitHub.
  - [[claude-code]] (+1) — Matt Pocock's `/writing-great-skills`.
  - [[ai-engineering-practices]] (+1) — inference-gateway shadow-traffic model migration (Sam Hogan).
  - [[llm-evaluation]] (+1) — Hamel/Shreya "design for evaluability" post.
  - [[learning-resources]] (+11) — 2026 YouTube-channels list; DL PDF; PlanetScale/Ben Dicken + Kingsbury distsys + Brendan Gregg + OSTEP systems shelf; Dan Kornas LLM-Internals & Transformer Explainer.
  - [[career-and-interviews]] (+5) — Sarvam interview experience; DeepMind Feinberg talk (enrich); résumé-blind hiring; two LLM-systems interview Qs (vLLM KV-cache OOM; multi-agent pipeline latency).
  - [[research-reading]] (+1) — top-cited-papers reading method.
  - [[math-foundations]] (+1) — Orabona's "Online Learning" (Cambridge UP).
  - [[industry-commentary]] (+1) — Deedy's SF AI-wealth-divide essay.
  - [[open-source-projects]] (+1) — "Ponytail" write-less-code agent tool.
  - [[speech-and-audio]] (+1) — FluidVoice local Mac dictation.
  - [[open-models]] (+2) — Exo local-inference auto-config + benchmark browser.
- **No-content stubs (manifest only, ~21)**: bare t.co links (Ahmad, Addy Osmani, Nav Toor, Movez, mem0, Anirudha Majumdar, George, Shreyansh Singh, Philip Kiely, Amit Shekhar, PostHog, Justin Angel, Harrison Chase), image-only/one-liners (Himanshu Pune event, Aarchi Gandhi, Hardeep essays-thread, Harsh. DL-paper joke, Julian AI-consciousness blog, two AVB video-teasers, Philip Kiely kernel note) — recorded as seen, touch no page.
- **Manifest + index**: appended all 70 ids to `ingest-manifest.tsv`; bumped the 24 affected per-page source counts and the header total (→1414) / date range (→2026-06-30) in [[index]].

## 2026-08-30 — Incremental ingest (99 new bookmarks, multi-agent)

- **Diff**: 1,513 bookmark ids vs 1,414 in the manifest → 99 new (post dates 2026-06-27 to 2026-08-30, including today's Alvaro Videla / @old_sound fetch). **Coverage is now 1,513 / 1,513.**
- **Method**: large batch, so used a **multi-agent workflow** — 3 taggers then 6 synthesis agents with disjoint page ownership; the main agent appended the manifest, updated [[index]], added the missed ADS-STE100 note on [[prompting-techniques]], and wrote this log.
- **Pages updated** (content-bearing bookmarks folded across **28 pages**):
  - [[inference-optimization]] (+20) — anshuman first-principles note; vLLM Anatomy scheduler; PagedAttention vs RadixAttention; Grok-on-100K-GPUs P/D + expert sharding; Modular Inference Handbook; Kiely / Muser / time-to-first-token books; Magnitude CLI; mini-SGLang "read this first"; local-stack guide (llama.cpp/MLX/vLLM/SGLang/TRT-LLM).
  - [[learning-resources]] (+20) — Stanford GPU/CUDA playlist; Smola Columbia inference course; Tianqi Chen *Modern GPU Programming For MLSys*; Under the Hood v2; Berkeley CS162 + CS185/285; Stanford CS140e; Georgia Tech CS8803; byhand.ai; learn-inference.com; Kleppmann / Yale / TUM / PKU systems pointers; Hamel/Shreya 13-session notes; Jeff Dean lecture.
  - [[gpu-cuda-and-kernels]] (+5) — Volkov latency hiding; CUDA Handbook (free text); Tianqi/Stanford cross-links.
  - [[distributed-training-and-systems]] (+3) — Gordić TPU/GPU collectives; Umar Jamil from-scratch PP/DP/FSDP/TP/CP/EP video.
  - [[attention-mechanisms]] (+2) — interview variants MLA/MHA/GQA/MLHA; serving-side Paged/Radix pointer.
  - [[career-and-interviews]] (+9) — job-kit spreadsheets; AI-infra skill list; Phil Chen loss-function career advice; liquidslr system-design notes; 25 LLM-foundations Qs; AI system-design repo; breakscale load sim.
  - [[coding-agents]] (+5) — Geoffrey Litt "understand agent code" + explain-diff; LangChain OpenWiki; explore-unknowns skill; de-slop +503/−13,682 PR.
  - [[claude-code]] (+1) — itr-wala Indian tax-return example.
  - [[productivity-and-workflow]] (+1) — ten terminal habits for agent-driven work.
  - [[agentic-workflows]] (+1) — Lilian Weng harness engineering for self-improvement.
  - [[llm-agents]] (+1) — Waku Agent harness (loop/memory/eval).
  - [[fine-tuning]] (+3) — open SFT→RL→test-time recipe; Liquid AI cookbook; O’Reilly *Post-Training AI* (SFT/GRPO from scratch).
  - [[parameter-efficient-tuning]] (+1) — Unsloth/TRL pointer from the Liquid cookbook.
  - [[reinforcement-learning-for-llms]] (+3) — 90-min classical RL intro; Wolfe upcoming RL-for-LLMs guide; GRPO-from-scratch cross-link.
  - [[reasoning-models]] (+1) — Raschka low/medium/high-effort reasoning.
  - [[rlhf-and-alignment]] (+1) — abliteration (steering-vector refusal undo).
  - [[distillation]] (+1) — Thinking Machines on-policy distillation pointer.
  - [[model-architectures]] (+1) — Kuleshov how-to-build a diffusion LM (d1/d2).
  - [[llm-evaluation]] (+2) — knowledge-cutoff benchmark (OpenAI/Anthropic vs ≥12mo lag; one author's test); Parlance Labs 200-page evals reader.
  - [[research-reading]] (+2) — alphaXiv Global Researcher Map; ICML 2026 (~6,800 papers).
  - [[math-foundations]] (+1) — floating point from scratch (Hard Mode).
  - [[open-models]] (+2) — Liquid LFM2.5 on-device SLM <1GB; local-LLM guide cross-link.
  - [[open-source-projects]] — Magnitude CLI + cRL catalog lines (Sources line recount 37).
  - [[ai-safety-and-policy]] (+2) — Neel Nanda MATS (due Sept 4); Chopra/Kannan post-AGI governance conversation.
  - [[marketing-and-distribution]] (+1) — rankhonestly.com waitlist (product pointer, not a playbook).
  - [[developer-tools-and-languages]] (+1) — Vicent Martí engineering blog.
  - [[deep-learning-fundamentals]] (+1) — harshbhatt7585/cRL from-scratch C RL library.
  - [[prompting-techniques]] (+1) — ADS-STE100 Simplified Technical English as a "less slop" style constraint.
- **No-content / skipped stubs (manifest only)**: image-only or unnamed (Abhik Sarkar, Dylan Bowman, Roy Carrilho ×2, Wayne playlist, datavorous reading-list image, Madison Kanna follow, Dan Adler Cerebras quote, Tech with Mak blogs-with-no-list, steve unlinked repo, Shubham Saboo Excalidraw stub, Mrinal endorsement of Phil Chen, Mario Zechner URL-only, Harsh Bhatt OPD with no URL already cited as a named pointer). Recorded as seen.
- **Manifest + index**: appended all 99 ids to `ingest-manifest.tsv`; bumped affected per-page source counts and the header total (→1513) / date range (→2026-08-30) in [[index]].
