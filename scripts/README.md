# X bookmark fetcher

Incrementally pulls your X bookmarks into `x-bookmarks/` as Markdown notes in the same format the old Obsidian plugin used. After a fetch, ask Claude to ingest the new files.

## One-time setup

```bash
cd /path/to/llm-wiki
python3 -m venv .venv
source .venv/bin/activate
pip install -r scripts/requirements.txt
playwright install chromium
```

Then log in once (a Chrome window opens):

```bash
python scripts/fetch_x_bookmarks.py login
```

Sign in to X in that window. When you can see your bookmarks, come back to the terminal and press Enter. The session is saved in `.x-browser-profile/` (gitignored).

## Regular use

```bash
source .venv/bin/activate
python scripts/fetch_x_bookmarks.py fetch
```

That walks bookmarks newest-first, writes only new notes, and stops after a streak of tweets you already have. Then in this repo:

> ingest new bookmarks

## Useful flags

```bash
python scripts/fetch_x_bookmarks.py fetch --dry-run
python scripts/fetch_x_bookmarks.py fetch --limit 20
python scripts/fetch_x_bookmarks.py fetch --full          # don't stop at known ids; still skip duplicates
python scripts/fetch_x_bookmarks.py status                # how many notes / ids are on disk
```

If a later fetch says you are logged out, run `login` again.

X sometimes blocks automated browsers. If the window shows a challenge, complete it during `login` and retry `fetch`.
