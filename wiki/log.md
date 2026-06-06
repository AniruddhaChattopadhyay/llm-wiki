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
