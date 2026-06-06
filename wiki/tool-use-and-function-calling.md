---
# Tool Use & Function Calling

**Summary**: How LLMs and [[llm-agents]] call external tools, functions, and APIs — covering tool-design philosophy, browser automation as a universal tool, agents that generate their own tools, and the wave of CLIs, drivers, and database extensions purpose-built for agent consumption.

**Sources**: 2025-09-12-Nirant-For the love of all that is holy, please.md, 2025-12-03-Magnus Müller-I stopped searching for APIs. I just gen.md, 2025-12-03-Browser Use-This is so easy... it feels forbidden.md, 2026-02-05-Ishan Goswami-Are you jobless.md, 2026-02-05-Jay-there's no excuse to be unemployed, when.md, 2026-03-05-Addy Osmani-Introducing the Google Workspace CLI.md, 2026-04-24-Cua-We're open-sourcing Cua Driver - our new.md, 2026-05-05-Yoeven-We open sourced Postgres LLM.md

**Last updated**: 2026-06-06

---

Tool use is what turns a text-predicting model into an actor: instead of only emitting words, the LLM can decide to call a function, hit an API, click a button, or run a query, and then incorporate the result. This page collects practical patterns from the bookmarks. They cluster into four themes: how to design a single tool well, browser automation as the universal fallback tool, the emerging idea that agents will write their own tools, and the broader trend of infrastructure (CLIs, drivers, DB extensions) being shipped explicitly "for agents."

## Designing a single tool well

The most concrete piece of tool-design advice in the bookmarks is to expose the current date/time to an agent as a *tool* rather than baking it into the prompt. The argument is that a Python `datetime` function added as a tool helps in two ways: it is only invoked when the LLM decides it needs the current time (so it does not clutter the [[prompt-patterns-and-system-prompts]] system prompt), and it can apply locale information to customize the timestamp to the user's session (source: 2025-09-12-Nirant-For the love of all that is holy, please.md).

This generalizes to a reusable principle: prefer a tool over a static prompt injection whenever the value is (a) only sometimes needed and (b) better computed at call time than hard-coded. Putting "today is 2026-06-06" in every system prompt wastes context and goes stale; a `get_current_time(locale)` tool stays correct and is paid for only when used. This is closely tied to [[context-engineering]] — every token kept out of the always-on prompt is context budget reclaimed for the actual task.

## Browser automation as the universal tool

When a service has no API — or the API is gated, paid, or incomplete — the browser itself becomes the tool. Several bookmarks treat browser automation as a first-class capability for agents, with Exa (Exa AI Labs) for search/discovery and Browserbase for hosted browser sessions recurring as the standard stack.

The clearest worked example is the "job application agent": an agent finds relevant companies using Exa AI Labs and then applies to them on the user's behalf using Browserbase (source: 2026-02-05-Ishan Goswami-Are you jobless.md). A near-identical template frames the same pattern around scale — spinning up *concurrent* browser sessions with Exa AI Labs and Browserbase to apply to "infinite jobs" (source: 2026-02-05-Jay-there's no excuse to be unemployed, when.md). The two were posted on the same day (2026-02-05) and describe essentially the same architecture (Exa for search + Browserbase for browser execution), so they corroborate rather than contradict each other: discovery tool + execution tool is becoming a default agent shape.

The Browser Use project sits in this same space, though its bookmarked tweet ("This is so easy... it feels forbidden") is purely promotional and carries no technical content (source: 2025-12-03-Browser Use-This is so easy... it feels forbidden.md). The cultural tell across these posts — "feels forbidden," "no excuse to be unemployed" — is that browser-driving agents lower the barrier to automating tasks that previously required a human or a sanctioned API. See [[agentic-workflows]] for how these discovery-then-act loops are composed.

## Agents that create their own tools

A forward-looking claim is that agents will stop *searching* for APIs and start *generating* them. One bookmark describes a tool that records a browser workflow once, reverse-engineers the underlying HTTP calls, and emits a reusable API from them — the author reports building a YouTube-download API in under a minute (paste a URL, get the video in seconds) and argues that "agents will use tools they create themselves" and that "UI is dead" (source: 2025-12-03-Magnus Müller-I stopped searching for APIs. I just gen.md).

This is the logical extension of browser automation: rather than re-driving a brittle UI on every run, the agent observes the network traffic once and crystallizes it into a stable, callable tool. As of 2026, this is an aspirational/demo-stage claim rather than a proven production pattern — it was posted the same day (2025-12-03) as the Browser Use promo and shares that project's "feels forbidden" framing, so treat the "UI is dead" rhetoric as marketing-flavored prediction, not established practice. Still, the underlying mechanic (workflow recording → HTTP capture → generated tool) is concrete and connects to [[building-llm-applications]] and the broader question of where an agent's tool catalog comes from.

## Infrastructure built for agents

A distinct 2026 trend is that platform vendors are shipping interfaces designed for *both* humans and agents to consume — effectively pre-packaging tool surfaces.

- **Google Workspace CLI** (open source, `github.com/googleworkspace/cli`) is announced as "built for humans and agents," exposing Google Drive, Gmail, Calendar, and every Workspace API, and bundling 40+ agent skills out of the box (source: 2026-03-05-Addy Osmani-Introducing the Google Workspace CLI.md). A CLI is an especially agent-friendly tool surface because coding agents already know how to invoke shell commands and read their output. Compare this with the schema-first approach of the [[model-context-protocol]], which standardizes tool exposure rather than shipping a CLI.

- **Cua Driver** (open source, by Cua) is a macOS driver that lets *any* agent — Claude Code, Codex, or a custom loop — drive any macOS app in the background, with built-in multi-player and multi-cursor support (source: 2026-04-24-Cua-We're open-sourcing Cua Driver - our new.md). Where Browserbase gives agents a browser, Cua Driver gives them the whole desktop, and the background/multi-cursor design means a human and an agent (or several agents) can share a machine without fighting over the single OS cursor. This is OS-level computer use as a reusable tool. See also [[claude-code]] and [[coding-agents]].

- **Postgres LLM** (open source, by Yoeven) inverts the usual direction: instead of giving an agent a tool, it embeds the LLM call *inside the database*. It is a Postgres extension that runs LLMs asynchronously inside SQL, with primitives and auth, so the common developer pattern "upsert row → API call → process with AI → update row" collapses into the database itself. It is fully async (does not block any transaction), works with any model, and integrates with Supabase so you can start from the dashboard or hand it to an agent (source: 2026-05-05-Yoeven-We open sourced Postgres LLM.md). This blurs the line between "LLM calls a tool" and "a system calls an LLM," and is relevant to [[building-llm-applications]] and [[agentic-workflows]].

The common thread: in 2026, "for agents" has become a first-class design target. Whether the surface is a CLI (Google Workspace), an OS driver (Cua), a hosted browser (Browserbase), or a database function (Postgres LLM), vendors are increasingly shipping tools that an agent can pick up and call directly rather than leaving the integration work to application developers.

## What's missing / open questions

None of these bookmarks dig into the *mechanics* of function calling — JSON schemas, tool-choice forcing, parallel tool calls, error/retry handling, or how the model is trained to emit well-formed calls. For reliably parsing what the model returns, see [[structured-outputs]]; for the standardized way to register tools across clients, see [[model-context-protocol]]; for how tool-use fits into longer plans, see [[agentic-workflows]] and [[reasoning-models]].

## Related pages

- [[llm-agents]]
- [[agentic-workflows]]
- [[model-context-protocol]]
- [[structured-outputs]]
- [[context-engineering]]
- [[building-llm-applications]]
- [[coding-agents]]
- [[claude-code]]
- [[prompt-patterns-and-system-prompts]]
---
