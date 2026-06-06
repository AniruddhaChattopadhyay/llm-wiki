---
# Structured Outputs

**Summary**: Techniques for getting reliable, machine-parseable data out of LLMs — function-calling, Pydantic schemas, the `instructor` library with retry-on-validation, and emerging token-efficient serialization formats like TOON.

**Sources**: 2024-04-02-Gustavo Cid-I used to beg LLMs for structured output.md, 2025-11-14-Alex Prompter-RIP JSON..md, 2025-11-14-Sam-just saw this on LinkedIn.md

**Last updated**: 2026-06-06

---

The core problem of structured outputs: an LLM produces free-form text, but the surrounding software wants a typed, validated object it can pass to downstream modules. Naively prompting a model to "return JSON" works most of the time but fails a meaningful fraction of requests — one practitioner reports valid JSON roughly 95% of the time, with the remaining ~5% forcing him to write defensive glue code so the failures didn't break his pipeline (source: 2024-04-02-Gustavo Cid-I used to beg LLMs for structured output.md). The pages below trace two distinct concerns: (1) *guaranteeing* the output conforms to a schema, and (2) *serializing* structured data efficiently in tokens.

## The instructor library: Pydantic + function-calling + retries

The most concrete tooling endorsement here is for **`instructor`** by Jason Liu (@jxnlco), described as a "zero-cost abstraction" built on top of OpenAI's function-calling (source: 2024-04-02-Gustavo Cid-I used to beg LLMs for structured output.md). The workflow is three steps (source: 2024-04-02-Gustavo Cid-I used to beg LLMs for structured output.md):

1. Patch the OpenAI client with `instructor`.
2. Define a **Pydantic model** describing the expected output.
3. Pass that Pydantic model as an extra kwarg to the OpenAI call.

`instructor` then guarantees the return value is a valid instance of that Pydantic model, eliminating the hand-written code that previously handled malformed responses (source: 2024-04-02-Gustavo Cid-I used to beg LLMs for structured output.md). A secondary benefit cited is prompt *organization*: docstrings, field descriptions, and examples live on the Pydantic model itself, keeping the prompt close to the data definition rather than scattered in a string (source: 2024-04-02-Gustavo Cid-I used to beg LLMs for structured output.md). This is essentially [[tool-use-and-function-calling]] repurposed as a schema-enforcement mechanism — the function "call" is never executed; it just constrains the shape of the model's response.

The approach scales beyond toy examples. One reported production usage managed close to 100 distinct Pydantic models, each with 3–5 layers of nested objects (source: 2024-04-02-Gustavo Cid-I used to beg LLMs for structured output.md).

### Retry on constraint violation

For complex objects the model sometimes violates a constraint on the first attempt. `instructor` has a **retry mechanism**: when validation fails, it re-issues the request to the LLM with part of the stack trace included, so the model can self-correct its output (source: 2024-04-02-Gustavo Cid-I used to beg LLMs for structured output.md). This "feed the validation error back to the model" loop is a foundational pattern for reliable structured generation and connects to broader [[ai-engineering-practices]] and [[building-llm-applications]] concerns. The cited usage paired this with tracing in Openlayer (@openlayerco) — see [[llm-observability]] for why instrumenting these retry loops matters (source: 2024-04-02-Gustavo Cid-I used to beg LLMs for structured output.md). `instructor` reached its 1.0.0 release around this time (source: 2024-04-02-Gustavo Cid-I used to beg LLMs for structured output.md).

> Note (as of 2026-06-06): This 2024 account predates the wide rollout of native **JSON mode** and provider-guaranteed structured outputs (e.g. constrained/grammar-based decoding) that became standard across major APIs afterward. The function-calling-plus-retry pattern described here is still valid, but for hard guarantees, native constrained decoding now does some of this work server-side rather than relying on retries. The sources assigned to this page do not cover that newer native tooling, so this is flagged as a likely gap rather than a documented contradiction.

## TOON: a token-efficient serialization format (2025)

A separate concern from *enforcing* schemas is *serializing* the structured data you feed into and read out of a model — this is where token cost lives. As of late 2025, a new format called **TOON** was being promoted as a JSON replacement for LLM workloads (source: 2025-11-14-Alex Prompter-RIP JSON..md). The pitch ("RIP JSON"): JSON was built for humans, TOON is built for machines (source: 2025-11-14-Alex Prompter-RIP JSON..md).

Claimed advantages over JSON (source: 2025-11-14-Alex Prompter-RIP JSON..md):

- **40–60% fewer tokens**
- Cleaner reasoning and higher retrieval accuracy
- Zero "syntactic clutter" (no repeated braces, quotes, and field names per row)
- **Perfect round-trip back to JSON** — i.e. lossless conversion
- Open source

The mechanism is tabular: instead of repeating keys on every object, TOON declares a header once and lists rows underneath, similar in spirit to CSV but with explicit length and field declarations (source: 2025-11-14-Alex Prompter-RIP JSON..md):

```
users[2]{id,name,role}:
  1,Alice,admin
  2,Bob,user
```

The argument is that this saves [[tokenization]] budget, makes [[context-engineering]] go further, and reduces a specific failure mode — agents hallucinating field names — making it relevant to [[llm-agents]] pipelines (source: 2025-11-14-Alex Prompter-RIP JSON..md). Because the per-row token cost drops, the claim is that pipelines "get cheaper overnight," which ties into [[inference-optimization]] economics (source: 2025-11-14-Alex Prompter-RIP JSON..md).

### Caveats and skepticism

These are vendor/promoter claims, not independently verified benchmarks. The 40–60% savings figure is asserted, not measured in the source, and the magnitude almost certainly depends on data shape — TOON's wins come from *uniform arrays of objects* (where repeated keys dominate), and it should help far less for deeply nested, heterogeneous, or scalar-heavy data. The "higher retrieval accuracy" and "cleaner reasoning" claims are unsubstantiated in the bookmark and should be treated as marketing until validated against [[llm-evaluation]] benchmarks.

The contemporaneous reaction confirms the format was still niche and unfamiliar in November 2025: a second bookmark from the same day is simply someone reacting "wtf is toon?" after seeing it on LinkedIn (source: 2025-11-14-Sam-just saw this on LinkedIn.md). So as of late 2025, TOON was an emerging, hyped-but-unproven format rather than an established standard — adopt with verification.

## Two layers, one goal

It's worth separating the two ideas on this page, because they operate at different layers and are complementary, not competing:

- **Schema enforcement** (`instructor` / Pydantic / function-calling / native JSON mode) ensures the model's output *parses and validates* against a contract (source: 2024-04-02-Gustavo Cid-I used to beg LLMs for structured output.md).
- **Serialization format** (JSON vs. TOON) governs *how many tokens* that structured data costs going in and out (source: 2025-11-14-Alex Prompter-RIP JSON..md).

You could plausibly enforce a Pydantic schema and then serialize the validated result as TOON for a downstream prompt. Neither source explicitly combines them, but the layering is natural.

## Related pages

- [[tool-use-and-function-calling]]
- [[building-llm-applications]]
- [[ai-engineering-practices]]
- [[context-engineering]]
- [[tokenization]]
- [[llm-agents]]
- [[llm-observability]]
- [[llm-evaluation]]
- [[inference-optimization]]
- [[prompt-patterns-and-system-prompts]]
---
