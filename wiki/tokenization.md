---
# Tokenization

**Summary**: How LLMs convert raw text into integer token IDs — covering Byte Pair Encoding (BPE), vocabularies, byte-level encoding, the "tokenizer-free" debate, common failure modes, and token-efficient data formats.

**Sources**: 2025-09-05-John Hewitt-My first NLP lectures at Columbia are in.md, 2025-09-25-Catherine Arnett-I have a new blog post about the so-call.md, 2025-09-26-Lucas Beyer (bl16)-Great blogpost walking through tokenizat.md, 2025-09-29-rayhana-Deep-dived into tokenization while worki.md, 2025-11-14-Alex Prompter-RIP JSON..md, 2025-12-18-Aritra-Tokenization is almost always overlooked.md

**Last updated**: 2026-06-06

---

## What tokenization is and why it matters

Models do not see words — they see numbers. Tokenization is the step that chops text into tokens, turns each token into an integer ID, and feeds those IDs into the model (source: 2025-09-29-rayhana-Deep-dived into tokenization while worki.md). It is easy to dismiss as a boring preprocessing step, but it is one of the biggest make-or-break design choices in building an LLM: "tiny step, huge consequences" (source: 2025-09-29-rayhana-Deep-dived into tokenization while worki.md).

The stakes are practical. Bad tokenization inflates sequence length, which matters because attention cost scales quadratically with sequence length (see [[attention-mechanisms]] and [[long-context-and-positional-encoding]]); it also makes non-English and code inputs messy. In short, tokenization quietly decides whether your GPU bill is reasonable (source: 2025-09-29-rayhana-Deep-dived into tokenization while worki.md). The same point is made from the operations side: tokenization is "almost always overlooked and then becomes THE reason why your LLM pipeline errors out," making it a common, under-examined cause of pipeline failures (source: 2025-12-18-Aritra-Tokenization is almost always overlooked.md). Tokenization is foundational enough to be one of the first two topics in an introductory NLP course — John Hewitt's first Columbia NLP lectures covered a simple word-vector language model and then tokenization of text, with notes freely available (source: 2025-09-05-John Hewitt-My first NLP lectures at Columbia are in.md). This connects naturally to [[embeddings-and-representations]], since token IDs are what get mapped into the embedding table.

## Byte Pair Encoding (BPE) and how subword vocabularies form

Most LLMs today use Byte Pair Encoding (BPE) or something similar (source: 2025-09-29-rayhana-Deep-dived into tokenization while worki.md). The intuition: common chunks of text get their own dedicated tokens (e.g. "ing", "tion", "Chat"), while rare strings get split into smaller pieces. A word like "PKMKB" is not guaranteed to stay whole — it may be broken into ["P", "K", "M", "K", "B"] — and that variability is exactly where problems start (source: 2025-09-29-rayhana-Deep-dived into tokenization while worki.md). BPE is simple and works decently until you throw weird inputs at it (source: 2025-09-29-rayhana-Deep-dived into tokenization while worki.md).

BPE is one of several tokenization algorithms in practical use; the HuggingFace ecosystem (the `tokenizers` and `transformers` libraries) is the standard tooling for applying these algorithms and for training a tokenizer on your own custom dataset (source: 2025-12-18-Aritra-Tokenization is almost always overlooked.md). Training a domain-specific tokenizer is one lever for reducing the token-bloat problems described below. This is closely tied to [[pretraining]] and [[datasets-and-data-quality]], since the corpus you train the tokenizer on determines which chunks earn their own vocabulary slots.

## Where tokenization breaks (failure modes)

The classic failure is token bloat on non-textual or non-English content. A concrete example: in `print("🌚")`, `print` is 1 token and `(` is 1 token, but the single moon emoji costs roughly four tokens (source: 2025-09-29-rayhana-Deep-dived into tokenization while worki.md). So a tiny emoji can cost as much as a whole word. Scale that up to entire codebases or Hindi text and sequence length blows up (source: 2025-09-29-rayhana-Deep-dived into tokenization while worki.md). This is the mechanism behind the well-known fairness/efficiency gap where the same content costs far more tokens in some languages and scripts than in English.

The general lesson is that tokenization choices propagate silently into compute cost, efficiency, and how friendly a model is to the real world rather than just English essays (source: 2025-09-29-rayhana-Deep-dived into tokenization while worki.md). On the engineering side, mismatched or misunderstood tokenization is a frequent silent cause of broken LLM pipelines (source: 2025-12-18-Aritra-Tokenization is almost always overlooked.md).

## The "tokenizer-free" debate: there is no free lunch

A recurring claim is that we could escape tokenizers entirely by feeding raw bytes (e.g. UTF-8) to the model — so-called "tokenizer-free" language modeling. Catherine Arnett's September 2025 blog post argues this framing is misleading: these approaches are not tokenizer-free at all (source: 2025-09-25-Catherine Arnett-I have a new blog post about the so-call.md). The core argument, endorsed by Lucas Beyer, is that even using UTF-8 bytes inherits design choices made by other people — specifically the Unicode consortium — and it is not clear those choices are sensible for LLMs (sources: 2025-09-25-Catherine Arnett-I have a new blog post about the so-call.md; 2025-09-26-Lucas Beyer (bl16)-Great blogpost walking through tokenizat.md). In other words, byte-level modeling relocates the design decisions rather than eliminating them; you have simply outsourced your "tokenizer" to a standards body that was not optimizing for language models. The post also addresses why people hate tokenizers so much in the first place (source: 2025-09-25-Catherine Arnett-I have a new blog post about the so-call.md).

This nuance is worth flagging against the more optimistic framing elsewhere in the bookmarks. rayhana's thread describes learnable tokenizers — models that adaptively group bytes into smart chunks instead of using a fixed dictionary, figuring out better units for text, emoji, code, and multiple languages — as "still research-y, but feels like the future" (source: 2025-09-29-rayhana-Deep-dived into tokenization while worki.md). Arnett's and Beyer's argument (both September 2025) is a useful caution: dropping the explicit tokenizer for bytes does not by itself escape arbitrary, possibly suboptimal, design choices (sources: 2025-09-25-Catherine Arnett-I have a new blog post about the so-call.md; 2025-09-26-Lucas Beyer (bl16)-Great blogpost walking through tokenizat.md). The two views are not strictly contradictory — learnable byte-grouping is one proposed answer to exactly the "Unicode's choices aren't optimal for LLMs" problem — but they sit in tension on how promising "going byte-level" really is. Adaptive/learnable tokenization research overlaps with [[model-architectures]].

## Token-efficient data formats (TOON vs JSON)

A separate but related thread is reducing token cost not by changing the tokenizer but by changing the data format you feed it. A November 2025 post promotes TOON, an open-source data format pitched as a token-efficient replacement for JSON for LLM workloads (source: 2025-11-14-Alex Prompter-RIP JSON..md). The claimed benefits: 40–60% fewer tokens, cleaner reasoning, higher retrieval accuracy, zero syntactic clutter, and perfect round-trip conversion back to JSON (source: 2025-11-14-Alex Prompter-RIP JSON..md). The idea is that JSON's repeated keys and punctuation waste tokens, whereas TOON declares fields once and lists rows compactly, e.g.:

```
users[2]{id,name,role}:
  1,Alice,admin
  2,Bob,user
```

The pitch is that agents stop hallucinating field names and context budgets last longer (source: 2025-11-14-Alex Prompter-RIP JSON..md). Treat the specific numbers with healthy skepticism: these are promotional claims from a single source, the savings depend heavily on the data shape (TOON's tabular layout helps most for arrays of uniform objects and may help little for deeply nested or irregular data), and "RIP JSON" is marketing rather than an established consensus as of 2026-06-06. Still, the underlying principle — that serialization format directly affects token count and therefore cost and accuracy — is sound and relevant to anyone designing [[structured-outputs]], [[context-engineering]], or [[tool-use-and-function-calling]] payloads.

## Practical takeaways

- BPE-style subword tokenization is the default; common chunks get whole tokens, rare ones get split (source: 2025-09-29-rayhana-Deep-dived into tokenization while worki.md).
- Watch token counts for emoji, code, and non-English text — they can be far more expensive than equivalent English (source: 2025-09-29-rayhana-Deep-dived into tokenization while worki.md).
- Use the HuggingFace `tokenizers`/`transformers` stack to inspect and, when needed, train a custom tokenizer (source: 2025-12-18-Aritra-Tokenization is almost always overlooked.md).
- Do not assume byte-level = "tokenizer-free"; you inherit Unicode's choices either way (sources: 2025-09-25-Catherine Arnett-I have a new blog post about the so-call.md; 2025-09-26-Lucas Beyer (bl16)-Great blogpost walking through tokenizat.md).
- Consider compact serialization formats (e.g. TOON) to cut tokens in structured payloads, but verify claimed savings on your own data (source: 2025-11-14-Alex Prompter-RIP JSON..md).

## Related pages

- [[embeddings-and-representations]]
- [[attention-mechanisms]]
- [[long-context-and-positional-encoding]]
- [[model-architectures]]
- [[structured-outputs]]
- [[context-engineering]]
- [[pretraining]]
- [[learning-resources]]
---
