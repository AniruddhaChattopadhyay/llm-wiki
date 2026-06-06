---
# Prompt Patterns & System Prompts

**Summary**: Reusable prompt templates and system-prompt patterns drawn from X bookmarks — XML-tagged role/task/format scaffolds for Claude, an o3 "tutor" system prompt that catalogs 287 prompt-engineering techniques, prompt-optimizer tooling, and structured JSON prompts for image generation.

**Sources**: 2024-03-10-Matt Shumer-Here’s a Claude 3 prompt that helps you.md, 2024-03-10-Moritz Kremb-Anthropic (Claude) has a really neat too.md, 2025-04-25-Alex Prompter-Steal my o3 prompt to learn 100+ prompt.md, 2025-11-17-Emily-{.md, 2026-05-31-Machina-this is the Hermes setup top 1% operator.md

**Last updated**: 2026-06-06

---

This page collects concrete, copy-pasteable prompt patterns — the structural scaffolds people reuse rather than one-off prompts. For the underlying techniques (zero-shot, few-shot, etc.) see [[prompting-techniques]]; for step-by-step reasoning prompts see [[chain-of-thought-prompting]]; for output-shape control see [[structured-outputs]].

## The XML-tagged role / task / format pattern (Claude)

The single most reusable pattern in these sources is the XML-delimited system prompt, demonstrated by Matt Shumer with a Claude 3 prompt that turns a business idea into a startup plan (source: 2024-03-10-Matt Shumer-Here’s a Claude 3 prompt that helps you.md). The structure is worth extracting because it generalizes to almost any task:

- `<role>` — assign a persona ("a seasoned entrepreneur who has built multiple successful companies"). This is role prompting / persona prompting (source: 2024-03-10-Matt Shumer-Here’s a Claude 3 prompt that helps you.md).
- `<task>` — a one-paragraph statement of what to do ("Analyze a novel product or service idea... Validate the market opportunity, identify key risks...") (source: 2024-03-10-Matt Shumer-Here’s a Claude 3 prompt that helps you.md).
- `<response_format>` — a skeleton of named output sections (`<market_validation>`, `<value_proposition>`, `<risks_challenges>`, `<mvp_advice>`, `<customer_acquisition>`, `<monetization>`, `<idea_to_revenue>`) that the model is expected to fill in (source: 2024-03-10-Matt Shumer-Here’s a Claude 3 prompt that helps you.md).
- A final `<product_idea>[NEW PRODUCT/SERVICE IDEA]</product_idea>` slot where the user injects their input (source: 2024-03-10-Matt Shumer-Here’s a Claude 3 prompt that helps you.md).

The takeaway is the pattern, not the startup use case: separate **who the model is**, **what it should do**, and **the exact shape of the answer** into distinct XML blocks, then leave a clearly marked slot for the variable input. XML tagging is a Claude-specific affordance (Anthropic's models are trained to respect such delimiters), so this pattern carries over directly into [[structured-outputs]] and the kind of templating used in [[building-llm-applications]]. The downside of pre-defining a rigid `<response_format>` is that it constrains the model — useful when you want consistency, less so when you want exploration.

## System prompts as full programs (the o3 "prompt-engineering tutor")

By April 2025 the bookmarks show a more ambitious pattern: a system prompt that behaves like a small program with control flow, tool calls, and a fixed loop. Alex Prompter's "Ultimate Prompt Engineering Tutor" is an o3 system prompt that teaches 287 prompt-engineering techniques one lesson at a time in an interactive course (source: 2025-04-25-Alex Prompter-Steal my o3 prompt to learn 100+ prompt.md).

Its design encodes several reusable ideas:

- **A turn-gated loop**: each lesson is triggered by the user typing the keyword `continue`, and the prompt instructs the model to "Stop. Wait for the next **continue**." after each lesson — a manual pacing mechanism so the model emits one unit of work per turn (source: 2025-04-25-Alex Prompter-Steal my o3 prompt to learn 100+ prompt.md).
- **Tool-augmented grounding**: each lesson runs a web search for the primary scholarly/arXiv source, opens the most relevant hit, confirms authors and year, and fetches citation info — pushing the model to ground claims in real papers rather than recall (source: 2025-04-25-Alex Prompter-Steal my o3 prompt to learn 100+ prompt.md). This is the same grounding instinct behind [[retrieval-augmented-generation]].
- **Tree-of-Thought self-critique baked in**: the prompt tells the model to "draft key points → critique the draft → issue the refined version" before producing each lesson (source: 2025-04-25-Alex Prompter-Steal my o3 prompt to learn 100+ prompt.md). This is a system-prompt-level version of the reasoning patterns covered in [[chain-of-thought-prompting]] and [[reasoning-models]].
- **A fixed output template** per lesson: `Technique #N – <name>`, then `Overview` (~100 words), `Mechanism`, `Use Cases / Limits`, `Example`, `Practice`, and `Sources` (source: 2025-04-25-Alex Prompter-Steal my o3 prompt to learn 100+ prompt.md).
- **State management instructions**: maintain the original ordering, skip any item already taught, and say "Syllabus complete." when the list ends (source: 2025-04-25-Alex Prompter-Steal my o3 prompt to learn 100+ prompt.md).

The embedded 287-item syllabus is itself a useful index of prompt-engineering vocabulary — it spans the major families: in-context learning variants (zero/one/few-shot, exemplar selection/ordering with KNN and Vote-K), the chain-of-thought family (Zero-Shot CoT, Auto-CoT, Self-Consistency, Tree-of-Thoughts, Graph-of-Thoughts, Least-to-Most, Step-Back, Plan-and-Solve), agent patterns (ReAct, Reflexion, PAL, ToRA, Voyager, MRKL), automated prompt optimization / APO (APE, ProTeGi, TextGrad, evolutionary and gradient-based methods), and prompt-security topics (jailbreaking, prompt injection, prompt leaking) (source: 2025-04-25-Alex Prompter-Steal my o3 prompt to learn 100+ prompt.md). Many of these have dedicated treatment in [[prompting-techniques]], [[chain-of-thought-prompting]], [[llm-agents]], and [[ai-safety-and-policy]]; the syllabus is best treated as a glossary, since each entry is named but not explained in the source itself.

Note the model dependency: this prompt is written for OpenAI's o3 (a reasoning model). The list of named techniques is durable, but the assumption that o3 is a current frontier reasoning model is dated as of 2026-06-06 — see [[frontier-models]] and [[reasoning-models]] for what has since superseded it.

## Don't hand-write prompts — generate them (prompt optimizers)

A recurring meta-pattern is using a tool or another model to write the prompt for you. As of March 2024, Moritz Kremb highlighted Anthropic's prompt-optimizer tool on the Claude website, which turns a simple prompt into an advanced prompt template in three steps, and reported it "works incredibly well" (source: 2024-03-10-Moritz Kremb-Anthropic (Claude) has a really neat too.md). This is the productized form of Automated Prompt Optimization (APO), a whole family of which appears in the o3 syllabus above (APE, automatic meta-prompt generation, meta-prompting) (source: 2025-04-25-Alex Prompter-Steal my o3 prompt to learn 100+ prompt.md).

The lesson that connects the two sources: a good first move is often to write a rough prompt and let an optimizer (Anthropic's tool, or a meta-prompt) expand it into the XML-tagged role/task/format scaffold seen above, rather than authoring that structure by hand. This sits naturally alongside [[ai-engineering-practices]] and [[context-engineering]].

## Structured JSON prompts for image generation

Prompt patterns are not only text scaffolds for chat models. As of November 2025, Emily shared a fully JSON-structured prompt for image generation, decomposing the desired image into typed fields — `aesthetic_tags`, `subject_geometry` (proportions, pose), `clothing_stack` (outerwear, bottoms, footwear), and `environment_details` (location, lighting, reflections) — and then collapsing all of it into a single `final_text_prompt` string for the model to consume (source: 2025-11-17-Emily-{.md).

The reusable idea is the two-layer pattern: author the spec as structured JSON for human editability and completeness, then flatten it to natural-language prose because most image models still ingest a text prompt. This is a domain-specific cousin of the [[structured-outputs]] approach and belongs to the broader craft covered in [[image-generation]]. (The specific subject matter — a Korean street-fashion mirror selfie with exaggerated proportions — is incidental; the field taxonomy is the transferable part.)

## "Anti-slop" operator setups (low-detail)

The most recent bookmark gestures at a 2026 trend without giving enough to verify it. As of May 2026, Machina described a "Hermes setup" that "top 1% operators" use "to get rid of AI slop," but the post's substance is entirely in two attached images and contains no extractable configuration text (source: 2026-05-31-Machina-this is the Hermes setup top 1% operator.md). It signals continued demand for prompt/system-prompt recipes that suppress generic, formulaic LLM output ("AI slop"), but the actual setup cannot be reconstructed from this source and would need the images or a follow-up to document. Treat the "Hermes setup" claim as unverified pending more detail. The underlying concern — output quality and house style — relates to [[ai-product-design]] and [[llm-evaluation]].

## Cross-cutting takeaways

1. **Delimit structure explicitly.** Whether XML tags (Claude) or JSON fields (image gen), the strongest patterns separate role, task, input, and output shape into named blocks (sources: 2024-03-10-Matt Shumer-Here’s a Claude 3 prompt that helps you.md; 2025-11-17-Emily-{.md).
2. **System prompts can encode control flow.** Turn-gating, self-critique loops, tool calls, and state rules can all live in the system prompt, turning it into a lightweight program (source: 2025-04-25-Alex Prompter-Steal my o3 prompt to learn 100+ prompt.md). This shades directly into [[agentic-workflows]].
3. **Let machines write your prompts.** Prompt optimizers and meta-prompts beat hand-tuning for getting to a strong template fast (sources: 2024-03-10-Moritz Kremb-Anthropic (Claude) has a really neat too.md; 2025-04-25-Alex Prompter-Steal my o3 prompt to learn 100+ prompt.md).
4. **Patterns outlast models.** The templates here (XML scaffold, JSON-to-prose spec, lesson loop) are durable; the specific model targets — Claude 3 (2024), o3 (2025) — are not, and should be re-checked against [[frontier-models]].

## Related pages

- [[prompting-techniques]]
- [[chain-of-thought-prompting]]
- [[structured-outputs]]
- [[context-engineering]]
- [[image-generation]]
- [[llm-agents]]
- [[agentic-workflows]]
- [[reasoning-models]]
- [[building-llm-applications]]
- [[ai-engineering-practices]]
---
