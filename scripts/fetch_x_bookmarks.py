#!/usr/bin/env python3
"""Incrementally fetch X bookmarks into x-bookmarks/ as Markdown notes."""

from __future__ import annotations

import argparse
import asyncio
import re
import sys
from dataclasses import dataclass, field
from datetime import date, datetime
from pathlib import Path
from typing import Any, Iterable
from urllib.parse import quote

REPO_ROOT = Path(__file__).resolve().parent.parent
BOOKMARKS_DIR = REPO_ROOT / "x-bookmarks"
PROFILE_DIR = REPO_ROOT / ".x-browser-profile"
SNOWFLAKE_EPOCH_MS = 1288834974657
ID_RE = re.compile(r'^id:\s*"?(\d+)"?\s*$', re.MULTILINE)
UNSAFE_FILENAME = re.compile(r'[\\/:"*?<>|]')
BOOKMARKS_URL = "https://x.com/i/bookmarks"


@dataclass
class Bookmark:
    id: str
    author: str
    username: str
    text: str
    images: list[str] = field(default_factory=list)


def die(message: str, code: int = 1) -> None:
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(code)


def existing_ids(directory: Path = BOOKMARKS_DIR) -> dict[str, str]:
    """Map tweet id -> filename for every note already on disk."""
    found: dict[str, str] = {}
    if not directory.is_dir():
        return found
    for path in directory.glob("*.md"):
        try:
            text = path.read_text(encoding="utf-8")
        except OSError:
            continue
        match = ID_RE.search(text)
        if match:
            found[match.group(1)] = path.name
    return found


def snowflake_date(tweet_id: str) -> date:
    ms = (int(tweet_id) >> 22) + SNOWFLAKE_EPOCH_MS
    return datetime.fromtimestamp(ms / 1000).date()


def yaml_quote(value: str) -> str:
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'


def sanitize_filename_part(value: str) -> str:
    return UNSAFE_FILENAME.sub("", value).strip()


def note_filename(bookmark: Bookmark) -> str:
    day = snowflake_date(bookmark.id).isoformat()
    author = sanitize_filename_part(bookmark.author or "Unknown") or "Unknown"
    raw_title = (bookmark.text or "Bookmark").split("\n", 1)[0][:40]
    title = sanitize_filename_part(raw_title) or "Bookmark"
    return f"{day}-{author}-{title}.md"


def unique_path(directory: Path, filename: str, tweet_id: str) -> Path:
    candidate = directory / filename
    if not candidate.exists():
        return candidate
    stem = candidate.stem
    suffix = candidate.suffix
    alt = directory / f"{stem}-{tweet_id[-6:]}{suffix}"
    return alt


def large_image_url(url: str) -> str:
    base, _, query = url.partition("?")
    fmt = "jpg"
    if base.endswith(".png") or "format=png" in query:
        fmt = "png"
    elif base.endswith(".webp") or "format=webp" in query:
        fmt = "webp"
    return f"{base}?format={fmt}&name=large"


def render_note(bookmark: Bookmark, scraped: date) -> str:
    handle = bookmark.username.lstrip("@")
    url = f"https://x.com/{handle}/status/{bookmark.id}"
    encoded = quote(url, safe="")
    lines = [
        "---",
        f"id: {yaml_quote(bookmark.id)}",
        f"author: {yaml_quote(bookmark.author)}",
        f"username: {yaml_quote('@' + handle)}",
        f"scraped_date: {scraped.isoformat()}",
        f"url: {yaml_quote(url)}",
        "tags: [twitter, bookmark]",
        "---",
        "",
        f"# Tweet by {bookmark.author} (@{handle})",
        "",
        bookmark.text,
        "",
    ]
    if bookmark.images:
        for image in bookmark.images:
            lines.append(f"![]({image})")
        lines.append("")
    lines.append(
        f"[View on X]({url}) | [Open in Obsidian Webview](obsidian://x-bookmarks?url={encoded})"
    )
    lines.append("")
    return "\n".join(lines)


def deep_get(obj: Any, path: str) -> Any:
    current = obj
    for key in path.split("."):
        if not isinstance(current, dict) or key not in current:
            return None
        current = current[key]
    return current


def unwrap_tweet(result: dict[str, Any] | None) -> dict[str, Any] | None:
    if not result:
        return None
    if result.get("__typename") == "TweetWithVisibilityResults":
        return result.get("tweet") or result
    return result


def user_fields(result: dict[str, Any]) -> tuple[str, str]:
    user = deep_get(result, "core.user_results.result") or {}
    legacy = user.get("legacy") or {}
    core = user.get("core") or {}
    name = legacy.get("name") or core.get("name") or "Unknown"
    screen = (
        legacy.get("screen_name")
        or core.get("screen_name")
        or user.get("rest_id")
        or "unknown"
    )
    return str(name), str(screen)


def tweet_text(result: dict[str, Any]) -> str:
    note = deep_get(result, "note_tweet.note_tweet_results.result.text")
    if note:
        return str(note)
    legacy = result.get("legacy") or {}
    return str(legacy.get("full_text") or legacy.get("text") or "")


def tweet_images(result: dict[str, Any]) -> list[str]:
    legacy = result.get("legacy") or {}
    media = deep_get(legacy, "extended_entities.media") or deep_get(legacy, "entities.media") or []
    images: list[str] = []
    for item in media:
        if not isinstance(item, dict):
            continue
        if item.get("type") not in (None, "photo"):
            continue
        url = item.get("media_url_https") or item.get("media_url")
        if url:
            images.append(large_image_url(str(url)))
    return images


def bookmark_from_result(result: dict[str, Any]) -> Bookmark | None:
    result = unwrap_tweet(result)
    if not result:
        return None
    tweet_id = str(result.get("rest_id") or (result.get("legacy") or {}).get("id_str") or "")
    if not tweet_id.isdigit():
        return None
    author, screen = user_fields(result)
    return Bookmark(
        id=tweet_id,
        author=author,
        username=screen,
        text=tweet_text(result),
        images=tweet_images(result),
    )


def iter_timeline_entries(payload: Any) -> Iterable[dict[str, Any]]:
    if isinstance(payload, dict):
        entries = payload.get("entries")
        if isinstance(entries, list):
            for entry in entries:
                if isinstance(entry, dict):
                    yield entry
        for value in payload.values():
            yield from iter_timeline_entries(value)
    elif isinstance(payload, list):
        for item in payload:
            yield from iter_timeline_entries(item)


def extract_bookmarks(payload: Any) -> list[Bookmark]:
    found: list[Bookmark] = []
    seen: set[str] = set()
    for entry in iter_timeline_entries(payload):
        entry_id = str(entry.get("entryId") or "")
        if not entry_id.startswith("tweet-"):
            continue
        result = deep_get(entry, "content.itemContent.tweet_results.result")
        if result is None:
            result = deep_get(entry, "content.content.itemContent.tweet_results.result")
        bookmark = bookmark_from_result(result) if isinstance(result, dict) else None
        if bookmark and bookmark.id not in seen:
            seen.add(bookmark.id)
            found.append(bookmark)
    return found


def is_bookmarks_graphql(url: str) -> bool:
    path = url.split("?", 1)[0]
    return "/graphql/" in path and "Bookmark" in path


async def launch_context(playwright: Any, *, headless: bool):
    PROFILE_DIR.mkdir(exist_ok=True)
    kwargs = {
        "user_data_dir": str(PROFILE_DIR),
        "headless": headless,
        "viewport": {"width": 1280, "height": 900},
        "args": ["--disable-blink-features=AutomationControlled"],
        "locale": "en-US",
    }
    try:
        return await playwright.chromium.launch_persistent_context(
            channel="chrome", **kwargs
        )
    except Exception:
        return await playwright.chromium.launch_persistent_context(**kwargs)


async def cmd_login(headless: bool = False) -> None:
    try:
        from playwright.async_api import async_playwright
    except ImportError:
        die("playwright is not installed. See scripts/README.md")

    async with async_playwright() as playwright:
        context = await launch_context(playwright, headless=headless)
        page = context.pages[0] if context.pages else await context.new_page()
        await page.goto(BOOKMARKS_URL, wait_until="domcontentloaded")
        print("A browser window opened at your X bookmarks.")
        print("Log in if prompted. When you can see the bookmarks list, return here.")
        await asyncio.to_thread(input, "Press Enter to save the session... ")
        await context.close()
    print(f"Session saved in {PROFILE_DIR}")


async def cmd_fetch(
    *,
    limit: int | None,
    full: bool,
    dry_run: bool,
    headless: bool,
    stop_after_known: int,
    verbose: bool,
) -> None:
    try:
        from playwright.async_api import async_playwright
    except ImportError:
        die("playwright is not installed. See scripts/README.md")

    known = existing_ids()
    print(f"Found {len(known)} existing bookmark ids in {BOOKMARKS_DIR}")

    collected: list[Bookmark] = []
    seen: set[str] = set()
    known_streak = 0
    stop = False

    def ingest_payload(payload: Any) -> None:
        nonlocal known_streak, stop
        for bookmark in extract_bookmarks(payload):
            if bookmark.id in seen:
                continue
            seen.add(bookmark.id)
            if bookmark.id in known:
                known_streak += 1
                if verbose:
                    print(f"  already have {bookmark.id}")
                if not full and known_streak >= stop_after_known:
                    stop = True
                continue
            known_streak = 0
            collected.append(bookmark)
            print(f"  + {bookmark.id}  @{bookmark.username.lstrip('@')}  {bookmark.text[:60]!r}")
            if limit is not None and len(collected) >= limit:
                stop = True

    async with async_playwright() as playwright:
        context = await launch_context(playwright, headless=headless)
        page = context.pages[0] if context.pages else await context.new_page()

        async def on_response(response: Any) -> None:
            if response.status != 200 or not is_bookmarks_graphql(response.url):
                return
            try:
                payload = await response.json()
            except Exception:
                return
            if verbose:
                print(f"graphql {response.url.split('?')[0]}")
            ingest_payload(payload)

        page.on("response", on_response)
        await page.goto(BOOKMARKS_URL, wait_until="domcontentloaded")
        await page.wait_for_timeout(4000)

        if "login" in page.url.lower() or "/i/flow/login" in page.url:
            await context.close()
            die("X is showing a login page. Run: python scripts/fetch_x_bookmarks.py login")

        stable = 0
        last_seen = 0
        for _ in range(200):
            if stop:
                break
            await page.evaluate(
                """() => {
                    const column = document.querySelector('[data-testid="primaryColumn"]');
                    const target = column || document.scrollingElement || document.body;
                    target.scrollBy(0, target.clientHeight || 900);
                }"""
            )
            await page.wait_for_timeout(1600)
            if len(seen) == last_seen:
                stable += 1
                if stable >= 5:
                    break
            else:
                stable = 0
                last_seen = len(seen)

        await context.close()

    if not collected:
        print("No new bookmarks.")
        if not seen:
            print("Saw 0 bookmark tweets. If the window looked empty, run login again.")
        return

    BOOKMARKS_DIR.mkdir(exist_ok=True)
    scraped = date.today()
    written: list[Path] = []
    for bookmark in collected:
        path = unique_path(BOOKMARKS_DIR, note_filename(bookmark), bookmark.id)
        body = render_note(bookmark, scraped)
        if dry_run:
            print(f"dry-run would write {path.name}")
            continue
        path.write_text(body, encoding="utf-8")
        written.append(path)

    newest = collected[0]
    oldest = collected[-1]
    action = "Would write" if dry_run else "Wrote"
    print(
        f"{action} {len(collected)} new notes. "
        f"Newest {snowflake_date(newest.id)} @{newest.username.lstrip('@')}; "
        f"oldest new {snowflake_date(oldest.id)} @{oldest.username.lstrip('@')}."
    )
    if not dry_run:
        print("Next: ask Claude to ingest new bookmarks.")


def cmd_status() -> None:
    ids = existing_ids()
    files = list(BOOKMARKS_DIR.glob("*.md")) if BOOKMARKS_DIR.is_dir() else []
    print(f"{len(files)} markdown files in {BOOKMARKS_DIR}")
    print(f"{len(ids)} files have a tweet id")
    missing = len(files) - len(ids)
    if missing:
        print(f"{missing} files have no parseable id")
    print(f"login profile: {'yes' if PROFILE_DIR.exists() else 'no'} ({PROFILE_DIR})")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Fetch X bookmarks into x-bookmarks/ as Markdown notes."
    )
    sub = parser.add_subparsers(dest="command", required=True)

    login = sub.add_parser("login", help="Open a browser, log in to X, save the session")
    login.add_argument("--headless", action="store_true", help="unused; login is always headed")

    fetch = sub.add_parser("fetch", help="Pull new bookmarks and write Markdown notes")
    fetch.add_argument("--limit", type=int, default=None, help="max new notes to write")
    fetch.add_argument(
        "--full",
        action="store_true",
        help="keep paging past known ids (still skips duplicates)",
    )
    fetch.add_argument("--dry-run", action="store_true", help="print new tweets, write nothing")
    fetch.add_argument(
        "--headless",
        action="store_true",
        help="run the browser without a window (X may block this)",
    )
    fetch.add_argument(
        "--stop-after-known",
        type=int,
        default=5,
        help="stop after this many known ids in a row (default 5)",
    )
    fetch.add_argument("--verbose", action="store_true")

    sub.add_parser("status", help="Count existing bookmark notes")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    if args.command == "login":
        asyncio.run(cmd_login(headless=False))
    elif args.command == "fetch":
        asyncio.run(
            cmd_fetch(
                limit=args.limit,
                full=args.full,
                dry_run=args.dry_run,
                headless=args.headless,
                stop_after_known=args.stop_after_known,
                verbose=args.verbose,
            )
        )
    elif args.command == "status":
        cmd_status()
    else:
        die(f"unknown command {args.command}")


if __name__ == "__main__":
    main()
