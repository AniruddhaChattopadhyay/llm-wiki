---
# Model Context Protocol (MCP)

**Summary**: MCP is an open protocol that lets LLM applications (hosts/clients) connect to external tools and data through standardized servers; this page tracks its rapid 2025 adoption, the cottage industry of paid MCP servers, and the 2026 backlash arguing that skills + CLI may replace most MCPs.

**Sources**: 2025-03-10-Jason Zhou-You can build a MCP business.md, 2025-04-24-Hatice Ozen-We've been limited to Claude Desktop and.md, 2025-04-30-The Boring Marketer-how to turn Claude into your social medi.md, 2025-05-20-Jason Zhou-MCP clearly has demand,.md, 2025-05-21-Ian Nuttall-10 MCP BIZ IDEAS TO MAKE $10K+ MRR.md, 2025-08-16-Machina-this github is an AI agent goldmine RAG.md, 2026-01-05-Andy Pavlo (@andypavlo.bsky.social)-Here is my latest article on the world o.md, 2026-02-18-ℏεsam-great article. there’s a huge untapped p.md

**Last updated**: 2026-06-06

---

## What MCP is

The Model Context Protocol (MCP) is the standardized way an LLM application connects to external tools and data sources. In MCP terms, a **host/client** is the app the user talks to (Claude Desktop, Cursor, etc.), and an **MCP server** is a small program that exposes capabilities — "connect anything" — to that client (source: 2025-03-10-Jason Zhou-You can build a MCP business.md). It is the protocol layer that sits underneath [[tool-use-and-function-calling]] and is a core part of the modern [[llm-agents]] stack.

The recurring claim across these bookmarks is that the barrier to publishing a server is very low: Jason Zhou asserts you can set up your own MCP server in "just 5 lines of code" and then distribute it to thousands of people (source: 2025-03-10-Jason Zhou-You can build a MCP business.md). Treat the "5 lines" figure as marketing shorthand for "trivially easy" rather than a literal spec.

## Hosts and clients

Early on, the practical universe of MCP hosts was small. As of April 2025, Hatice Ozen framed the situation as "We've been limited to Claude Desktop and IDEs like Cursor for MCP... until now" — i.e., the two dominant clients were Anthropic's Claude Desktop and Cursor (source: 2025-04-24-Hatice Ozen-We've been limited to Claude Desktop and.md). MCP originated from Anthropic, so Claude tooling — including [[claude-code]] — was the natural first home.

That announcement was the debut of **Groq Desktop**, a new MCP host built for speed. Its pitch was that you could give non-Anthropic, open-weight models like **Llama 4 Scout** and **Qwen QwQ 32B** the ability to use tools — instantly reading PDFs, connecting to Slack, and more — over MCP (source: 2025-04-24-Hatice Ozen-We've been limited to Claude Desktop and.md). This matters because it decoupled MCP from any single vendor's model: see [[open-models]] for the model side. Note this is a fast-moving area — by 2026-06-06 the host landscape is far broader than the "Claude Desktop + Cursor only" framing of April 2025, so treat that limitation as outdated.

## What people build with MCP

The bookmarks lean heavily toward applied, consumer-facing uses rather than protocol internals:

- **Social media manager.** The Boring Marketer describes wiring Claude up with MCP "in less than 30 minutes" so it can access top posts from X, Reddit, LinkedIn, and YouTube, extract pain points / topics / trends, and combine them with brand voice and content calendars optimized per channel — branded as "vibe marketing" (source: 2025-04-30-The Boring Marketer-how to turn Claude into your social medi.md). See [[marketing-and-distribution]].
- **Tool-augmented assistants.** Reading PDFs and connecting to Slack are the canonical demo capabilities (source: 2025-04-24-Hatice Ozen-We've been limited to Claude Desktop and.md).
- **Agent reference implementations.** Machina points to a GitHub repository described as an "AI agent goldmine," containing RAG-powered assistants, MCP-integrated agents, and deep research agents as worked examples (source: 2025-08-16-Machina-this github is an AI agent goldmine RAG.md). This ties MCP into [[retrieval-augmented-generation]] and broader [[agentic-workflows]]; the specific repo name is not given in the bookmark.

## MCP as a business: paid servers

A distinct theme is that MCP servers are not just plumbing — several authors treat them as a product category and revenue opportunity.

Jason Zhou's arc captures the maturing of this idea. In March 2025 the claim was simply "You can build a MCP business" on the strength of how easy servers are to ship (source: 2025-03-10-Jason Zhou-You can build a MCP business.md). By May 2025 the framing had shifted from "MCP is easy" to "MCP clearly has demand, but monetizing it has been tricky" — an explicit acknowledgment that distribution and payments, not server code, were the hard part (source: 2025-05-20-Jason Zhou-MCP clearly has demand,.md).

The concrete monetization stack Zhou settled on for a **paid MCP server** was (source: 2025-05-20-Jason Zhou-MCP clearly has demand,.md):

1. **mcp-remote** — the package for serving MCP remotely (rather than as a local stdio process).
2. **Stripe agent toolkit** — for billing/payments.
3. **Cloudflare MCP auth** — for authentication.
4. **Helicone** — to track LLM usage (see [[llm-observability]]).

He paired this with a ready-to-use MCP template including auth and payment.

Ian Nuttall's contribution flips the question. He observes that "everybody is covering 'how' to build a paid MCP server, but 'what' do you build?" and teases a list of **10 MCP business ideas targeting $10K+ MRR**, aimed explicitly at new devs and "vibe coders" who can build but don't know what to build (source: 2025-05-21-Ian Nuttall-10 MCP BIZ IDEAS TO MAKE $10K+ MRR.md). The actual 10 ideas are not in the bookmark text — it's a teaser. This connects to [[indie-hacking-and-saas]] and [[ai-startups]]. Caveat: $10K+ MRR figures are aspirational marketing claims, not verified outcomes.

## Adoption beyond AI tooling (2026)

By early 2026, MCP had crossed into adjacent ecosystems. In his 2025 databases retrospective (published 2026-01-05), Andy Pavlo lists "MCP for everyone!" as one of the year's hot topics in databases, alongside Postgres growth, the MongoDB vs FerretDB dispute, and file formats (source: 2026-01-05-Andy Pavlo (@andypavlo.bsky.social)-Here is my latest article on the world o.md). The takeaway for this page: as of early 2026, MCP was no longer a niche AI-agent concern but something database vendors were shipping as a standard interface. See [[vector-search]] and [[developer-tools-and-languages]].

## The skills-vs-MCP debate (contradiction / likely shift)

The most contrarian source is the newest. In February 2026, ℏεsam (@Hesamation) argues there is "a huge untapped potential in interconnected markdown context vaults" for agents — i.e., CLAUDE.md-style skill files / [[context-engineering]] — and makes a strong prediction: **"Skills (+ CLI) will render out 90% of MCPs and will become the new standard"** (source: 2026-02-18-ℏεsam-great article. there’s a huge untapped p.md).

This directly contradicts the 2025 thesis that building MCP servers is a durable business. As of 2025-03 through 2025-05, the prevailing view in these bookmarks was that MCP servers were the path to monetizable agent capabilities (sources: 2025-03-10-Jason Zhou-You can build a MCP business.md; 2025-05-20-Jason Zhou-MCP clearly has demand,.md; 2025-05-21-Ian Nuttall-10 MCP BIZ IDEAS TO MAKE $10K+ MRR.md). As of 2026-02, an emerging counter-view holds that lightweight markdown "skills" plus plain CLI calls — not MCP servers — will be the dominant way to give agents capabilities (source: 2026-02-18-ℏεsam-great article. there’s a huge untapped p.md). This is a single opinionated prediction, not a settled fact; both patterns coexist as of 2026-06-06, but anyone planning an MCP-server business should weigh this risk. The "skills" pattern is closely tied to [[claude-code]] and [[agent-memory-and-knowledge]].

## Open questions / what these sources don't cover

These bookmarks are practitioner takes and announcements, not protocol documentation. They do not cover the MCP wire format, the distinction between resources / tools / prompts in the spec, transport details (stdio vs SSE vs streamable HTTP) beyond the mention of mcp-remote, or security considerations of granting servers access. Those would need primary docs from Anthropic.

## Related pages

- [[tool-use-and-function-calling]]
- [[llm-agents]]
- [[agentic-workflows]]
- [[claude-code]]
- [[context-engineering]]
- [[retrieval-augmented-generation]]
- [[llm-observability]]
- [[indie-hacking-and-saas]]
- [[ai-startups]]
- [[open-models]]
- [[developer-tools-and-languages]]
- [[marketing-and-distribution]]
---
