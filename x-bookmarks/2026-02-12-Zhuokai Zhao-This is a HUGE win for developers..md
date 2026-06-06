---
id: "2021692638143951252"
author: "Zhuokai Zhao"
username: "@zhuokaiz"
scraped_date: 2026-06-06
url: "https://x.com/zhuokaiz/status/2021692638143951252"
tags: [twitter, bookmark]
---

# Tweet by Zhuokai Zhao (@zhuokaiz)

This is a HUGE win for developers.

Claude Code is excellent, but the $200/mo Max plan can be expensive for daily use.
GLM-5 works inside Claude Code, with (arguably) comparable performance at ~1/3 the cost.

Setup takes ~1 minute:
• Install Claude Code as usual
• Run `npx @z-ai/coding-helper` and follow the steps

One caveat: switching Claude Code back to Anthropic is a bit cumbersome today (would be nice if the helper tool supported this).

For now you'll need to switch back manually:
1. Open ~/.claude/settings.json
You’ll see something like:
"env": {
    "ANTHROPIC_AUTH_TOKEN": "your_zai_api_key",
    "ANTHROPIC_BASE_URL": "https://t.co/IQMv8HyBX3",
    "API_TIMEOUT_MS": "3000000"
}
2. Remove at least:
• ANTHROPIC_AUTH_TOKEN
• ANTHROPIC_BASE_URL

Either way, this is a big win—and price/performance in coding tools is indeed moving fast!

![](https://pbs.twimg.com/media/HA5Ikg1aMAAEidm?format=jpg&name=large)

[View on X](https://x.com/zhuokaiz/status/2021692638143951252) | [Open in Obsidian Webview](obsidian://x-bookmarks?url=https%3A%2F%2Fx.com%2Fzhuokaiz%2Fstatus%2F2021692638143951252)
