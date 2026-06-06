---
# AI Coding Tools

**Summary**: A survey of AI-assisted coding tools and workflows — Cursor, Copilot, Claude Code, Codex, Gemini CLI, and a wave of newer entrants (Gas Town, Pi, CodeWiki, Stitch) — plus the practical techniques, cost hacks, and cultural debates ("vibe coding") that surround them, drawn from X bookmarks spanning 2023–2026.

**Sources**: 2023-11-17-Andrej Karpathy-Very interesting idea. I tried a custom.md, 2024-06-02-Ivan Fioravanti ᯅ-GenAI is a total complete game changer!.md, 2025-04-26-al3rez-How we cut Cursor mistakes by 70%.md, 2025-05-16-Santiago-Zerve has been the best platform for wri.md, 2025-05-27-Brendan Jowett-This is insane..md, 2025-07-01-Paras Chopra-Forget vibecoding, I did vibe-researchin.md, 2025-09-06-Shubham Saboo-Run Claude Code, Cursor, Gemini CLI dire.md, 2025-12-15-Steve the Beaver-cool but programming is already solved s.md, 2026-01-13-Steve Yegge-It's been 12 days since I dropped Gas To.md, 2026-01-18-Armin Ronacher ⇌-Weekend thoughts on Gas Town, Beads, slo.md, 2026-01-29-am.will-This is genuinely one of the most well w.md, 2026-02-06-Aidan McLaughlin-we have an internal codex usage leaderbo.md, 2026-02-12-Zhuokai Zhao-This is a HUGE win for developers..md, 2026-02-13-Prasenjit-Google launched a brand new AI tool..md, 2026-04-06-Ben Dicken-Merkle trees are everywhere.md, 2026-04-20-Evan Luthra-The Head of Claude Code at Anthropic sai.md, 2026-04-24-banteg-@alxfazio plugging the best reversing to.md, 2026-06-04-Alejandro AO-I just recorded a deep dive into Pi's ar.md

**Last updated**: 2026-06-06

---

This page covers the landscape of AI-assisted coding products and the workflows practitioners build around them. For the terminal-native agent specifically, see [[claude-code]]; for the broader category of autonomous code-writing systems, see [[coding-agents]].

## The tool landscape, by era

The bookmarks trace a roughly two-and-a-half-year arc, and the dominant tool shifts noticeably across it.

**2024 — the IDE-assistant era.** An early practitioner stack describes Cursor as a "copilot++" replacement for VS Code, paired with Perplexity for search and Phind for coding search, claiming "at least 3X" productivity (source: 2024-06-02-Ivan Fioravanti ᯅ-GenAI is a total complete game changer!.md). At that time the favored coding model was Claude 3 Sonnet, with GPT-4o judged "fast and furious" but "maybe not yet gpt4 level" (source: 2024-06-02-Ivan Fioravanti ᯅ-GenAI is a total complete game changer!.md). Both that model assessment and the "copilot++" framing are **outdated as of 2026-06-06** — by 2026 the bookmarks center on terminal agents (Claude Code, Codex, Gemini CLI) and far newer models (GPT-5.3, GLM-5).

**2025 — Cursor matures, CLIs arrive.** Cursor was still the workhorse but practitioners had learned its failure modes on large codebases (source: 2025-04-26-al3rez-How we cut Cursor mistakes by 70%.md). In parallel, command-line agents like Gemini CLI began enabling whole new workflows beyond coding (source: 2025-07-01-Paras Chopra-Forget vibecoding, I did vibe-researchin.md), and tooling appeared to drive Claude Code, Cursor, and Gemini CLI remotely from a phone (source: 2025-09-06-Shubham Saboo-Run Claude Code, Cursor, Gemini CLI dire.md).

**2026 — the agent/CLI era and a Cambrian explosion.** By 2026 the conversation is about Claude Code and OpenAI's Codex as primary drivers (sources: 2026-02-12-Zhuokai Zhao-This is a HUGE win for developers..md; 2026-02-06-Aidan McLaughlin-we have an internal codex usage leaderbo.md), plus a rush of new entrants: Steve Yegge's Gas Town (source: 2026-01-13-Steve Yegge-It's been 12 days since I dropped Gas To.md), the minimalist Pi agent (source: 2026-06-04-Alejandro AO-I just recorded a deep dive into Pi's ar.md), Google's CodeWiki (source: 2026-02-13-Prasenjit-Google launched a brand new AI tool..md), and Google's Stitch UI designer (source: 2025-05-27-Brendan Jowett-This is insane..md).

## Cursor

Cursor is the most-discussed IDE-based assistant in these bookmarks, framed early on as a VS Code replacement (source: 2024-06-02-Ivan Fioravanti ᯅ-GenAI is a total complete game changer!.md). Its recurring weakness is large codebases: one team reported Cursor "kept messing up with big context files" (source: 2025-04-26-al3rez-How we cut Cursor mistakes by 70%.md). Under the hood, Cursor uses Merkle trees for codebase sync — the same data structure Git uses for repo integrity and ZFS uses for corruption detection — to efficiently detect which files changed and keep its index current (source: 2026-04-06-Ben Dicken-Merkle trees are everywhere.md). This is a [[vector-search]]- and indexing-adjacent concern: keeping an up-to-date representation of a large repo is central to making these tools work.

### Workflow: cutting Cursor mistakes ~70%

One concrete, reproducible recipe claims a 70% reduction in Cursor errors on a large project (source: 2025-04-26-al3rez-How we cut Cursor mistakes by 70%.md):

1. Use Google AI Studio with the 16x Prompt app, selecting key files/folders.
2. Ask Gemini 2.5 to map out the full project structure; upload the PRD to surface missing features.
3. Save the resulting structure into `.cursor/rules` and tell Cursor to always sync with it.
4. Track missing features in a second file; point Cursor at both when building.

The division of labor — "Gemini 2.5 maps the plan, Claude 3.7/3.5 builds the pieces" (O3 as an alternative) — is an early example of using a strong planning model to scaffold [[context-engineering]] before a builder model writes code (source: 2025-04-26-al3rez-How we cut Cursor mistakes by 70%.md). The `.cursor/rules` mechanism is the precursor to today's per-project memory/rules files, a recurring theme in [[ai-engineering-practices]]. Note the specific models named (Gemini 2.5, Claude 3.7/3.5, O3) are **superseded as of 2026-06-06** by GPT-5.3, GLM-5, and current Claude/Gemini generations cited in later bookmarks.

## Terminal agents and the CLI shift

By 2025–2026 the center of gravity moves from IDE plugins to command-line agents. A single open-source tool lets you control Claude Code, Cursor, and Gemini CLI running on your local machine from your phone, anywhere in the world (source: 2025-09-06-Shubham Saboo-Run Claude Code, Cursor, Gemini CLI dire.md). Gemini CLI also expands the use case beyond coding: one writeup goes "from an idea to a (mini) paper in under 1 hour," coining "vibe-researching" as the research analogue of vibe coding (source: 2025-07-01-Paras Chopra-Forget vibecoding, I did vibe-researchin.md). These terminal-first agents are the subject of the dedicated [[coding-agents]] and [[claude-code]] pages; this section notes the products as they appear in the AI-coding-tools landscape.

### OpenAI Codex

OpenAI's Codex is a leading CLI agent in the 2026 bookmarks. An internal OpenAI usage leaderboard reportedly had one user ("karel") out-using everyone on the team by ~10x, with shared tips on getting the most out of GPT-5.3 for coding (source: 2026-02-06-Aidan McLaughlin-we have an internal codex usage leaderbo.md). Codex also shows up in adjacent niches — e.g. a reverse-engineering tool noted to pair well with it (source: 2026-04-24-banteg-@alxfazio plugging the best reversing to.md). The leaderboard anecdote reinforces a recurring claim across these sources: outcomes vary enormously by operator skill, not just by model.

### Gas Town (Steve Yegge)

Gas Town is an AI coding tool/system released by Steve Yegge in early 2026; 12 days after launch he reported an "off the charts" response and published a "survival guide" for early adopters (source: 2026-01-13-Steve Yegge-It's been 12 days since I dropped Gas To.md). It is mentioned alongside "Beads" by Armin Ronacher (source: 2026-01-18-Armin Ronacher ⇌-Weekend thoughts on Gas Town, Beads, slo.md). The bookmarks do not contain detailed mechanics for Gas Town beyond these references.

### Pi

Pi is described as a "minimalist AI coding agent with a beautiful design," with a video deep-dive into its architecture and how it actually works (source: 2026-06-04-Alejandro AO-I just recorded a deep dive into Pi's ar.md). It represents a counter-trend to heavyweight agents: a clean, small-surface-area design — relevant to anyone studying [[agentic-workflows]] internals.

## Cost optimization: drop-in model backends

A 2026 theme is decoupling the agent harness from the model provider to cut cost. Because Claude Code reads `ANTHROPIC_BASE_URL` and `ANTHROPIC_AUTH_TOKEN` from `~/.claude/settings.json`, you can point it at a third-party endpoint. One writeup runs `npx @z-ai/coding-helper` to route Claude Code to GLM-5, claiming "(arguably) comparable performance at ~1/3 the cost" of the $200/mo Claude Max plan; reverting requires manually removing those env vars (source: 2026-02-12-Zhuokai Zhao-This is a HUGE win for developers..md). The author's own caveat — comparability is "arguably" true — and the explicit note that "price/performance in coding tools is indeed moving fast" mean any specific price/quality ratio here should be treated as **time-sensitive and likely outdated soon after 2026-02-12** (source: 2026-02-12-Zhuokai Zhao-This is a HUGE win for developers..md). See [[open-models]] for GLM and other open-weight alternatives, and [[inference-optimization]] for the serving economics behind these cost claims.

## Code comprehension and design generation

Two tools in the set are not code-writers but code/UI generators:

- **Google CodeWiki** takes a GitHub repo URL and turns the codebase into an interactive guide with diagrams, explanations, walkthroughs, and a chatbot that "knows the code" — aimed at onboarding to large repos (source: 2026-02-13-Prasenjit-Google launched a brand new AI tool..md). The "biggest upgrade GitHub has had in years" framing is the bookmarker's enthusiasm, not a verified claim. This is conceptually a [[retrieval-augmented-generation]] application over a codebase.
- **Google Stitch** generates app code directly from a natural-language description of the UI (source: 2025-05-27-Brendan Jowett-This is insane..md) — a design-to-code tool relevant to [[ai-product-design]].

## Data-science notebooks: Zerve

For data science specifically, Zerve is promoted as a web-based alternative to Jupyter ("100x better"), organizing code as a DAG where each block inherits prior state, running on serverless infra, supporting multiple languages and parallel block execution, with a specialized **fine-tuned** AI assistant (source: 2025-05-16-Santiago-Zerve has been the best platform for wri.md). The post makes a notable claim worth flagging: "a generalist model will never be better than a specialized one" (source: 2025-05-16-Santiago-Zerve has been the best platform for wri.md). This is a **contested generalization** — much of the 2026 trend in these very bookmarks runs the other way, with generalist frontier models (GPT-5.3, Claude, GLM-5) dominating coding via better prompting and harnesses rather than domain fine-tunes (sources: 2026-02-06-Aidan McLaughlin-we have an internal codex usage leaderbo.md; 2026-01-29-am.will-This is genuinely one of the most well w.md). The post is also a sponsored partnership, so treat the boosterism accordingly (source: 2025-05-16-Santiago-Zerve has been the best platform for wri.md). See [[fine-tuning]] for the specialization-vs-generalist tradeoff.

## "Fix your prompts, not your tools"

A through-line is that disappointing results usually trace to the operator, not the model. An endorsed article argues poor coding-project outcomes stem from **ambiguous prompts**, not from a bad model or a bad harness — "it's not because the model sucks... the problem is in the mirror... the problem is ambiguity," and "fix your prompts, fix your problems" (source: 2026-01-29-am.will-This is genuinely one of the most well w.md). The slot-machine metaphor — every vague prompt is "another tug on the slot machine handle" — captures the non-determinism beginners fight. This directly connects to [[prompting-techniques]], [[prompt-patterns-and-system-prompts]], and [[context-engineering]]. The Cursor `.cursor/rules` recipe above is essentially this lesson operationalized: give the tool the project's structure so it stops guessing (source: 2025-04-26-al3rez-How we cut Cursor mistakes by 70%.md).

A much earlier, smaller observation foreshadows this human-in-the-loop framing: GPT is "surprisingly good at correcting minor typos," so you can write fast, ignore mistakes, and let the model clean up — an early note that LLMs are good at forgiving sloppy input (source: 2023-11-17-Andrej Karpathy-Very interesting idea. I tried a custom.md).

## "Vibe coding" and the skill debate

"Vibe coding" — building software by loosely prompting an AI and accepting its output — is referenced both earnestly and sarcastically. The earnest extreme: the head of Claude Code at Anthropic reportedly hasn't written code by hand in months and shipped 49 full features in 2 days, 100% AI-written, with a 30-minute talk on his method (source: 2026-04-20-Evan Luthra-The Head of Claude Code at Anthropic sai.md). Note the "worth more than any $500 vibe coding course" framing is promotional, and the 49-features-in-2-days figure is an unverified secondhand claim.

The skeptical counterpoint: a sarcastic "programming is already solved so you can just vibe code this stuff right?" mocks uncritical AI-coding adoption (source: 2025-12-15-Steve the Beaver-cool but programming is already solved s.md). These two sit in **explicit tension**: one source treats fully-AI coding as a proven productivity frontier, the other ridicules the assumption that coding is "solved." The bookmarks taken together suggest the truth is operator-dependent — the same period that produced the "49 features in 2 days" claim also produced the "fix your prompts" article insisting most failures are user error (sources: 2026-04-20-Evan Luthra-The Head of Claude Code at Anthropic sai.md; 2026-01-29-am.will-This is genuinely one of the most well w.md). See [[industry-commentary]] for more on this debate.

## Risks: slop and maintainer overload

The most cautionary note comes from Flask creator Armin Ronacher, who worries about "AI-generated PRs flooding overwhelmed maintainers" and "slop AI browsers," concluding "I don't think we're ready for our new powers we're wielding" (source: 2026-01-18-Armin Ronacher ⇌-Weekend thoughts on Gas Town, Beads, slo.md). As agents make it trivial to generate code and open pull requests at scale, the bottleneck shifts to human review capacity in open source — a second-order effect of the productivity gains the other sources celebrate. This is the [[ai-safety-and-policy]] / [[open-source-projects]] flip side of cheap AI code generation.

## Cross-cutting takeaways

- **Tools churn fast; techniques persist.** Specific products (Cursor → CLI agents) and models (Claude 3 Sonnet → GPT-5.3/GLM-5) turn over in months, but the durable lessons — scaffold project context, disambiguate prompts, separate planning from building — recur across years (sources: 2024-06-02-Ivan Fioravanti ᯅ-GenAI is a total complete game changer!.md; 2025-04-26-al3rez-How we cut Cursor mistakes by 70%.md; 2026-01-29-am.will-This is genuinely one of the most well w.md).
- **Operator skill dominates.** The 10x-usage leaderboard and the "fix your prompts" thesis both point to large skill gaps between users of the same tool (sources: 2026-02-06-Aidan McLaughlin-we have an internal codex usage leaderbo.md; 2026-01-29-am.will-This is genuinely one of the most well w.md).
- **The harness is becoming model-agnostic.** Swapping GLM-5 into Claude Code shows agents and models are decoupling, turning cost into a configuration choice (source: 2026-02-12-Zhuokai Zhao-This is a HUGE win for developers..md).

## Related pages

- [[coding-agents]]
- [[claude-code]]
- [[prompting-techniques]]
- [[context-engineering]]
- [[agentic-workflows]]
- [[ai-engineering-practices]]
- [[open-models]]
- [[retrieval-augmented-generation]]
- [[ai-product-design]]
- [[industry-commentary]]
- [[ai-safety-and-policy]]
- [[fine-tuning]]
