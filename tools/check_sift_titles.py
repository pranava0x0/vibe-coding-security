#!/usr/bin/env python3
"""Check whether cached Claude Desktop requests to Sift carried your titles.

    python3 tools/check_sift_titles.py                  # counts only
    python3 tools/check_sift_titles.py --show-titles    # print titles, this screen only
    python3 tools/check_sift_titles.py --path <cache folder>

Reads the app's web cache. Changes nothing, sends nothing, and prints no
account or session id. Run it before clearing the cache: the cache is the
only local record of these requests.

A cached request holds the page title in `t` and the page address in `u`. A
stored HTTP 200 reply means the server answered that request.

Exit code: 0 no title or prompt found, 1 found at least one, 2 nothing to read.
No finding is not proof that nothing was sent, because caches drop old entries.

See advisories/2026-12-claude-desktop-sift-script-chat-titles-account-id-sent-to-fraud-vendor.md
"""
import argparse
import os
import re
import struct
import sys
from email.utils import parsedate_to_datetime
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

HOST = b"https://s-cdn.anthropic.com/images/"
SIMPLE_CACHE_MAGIC = 0xFCFB6D1BA7725C30
URL_RE = re.compile(re.escape(HOST) + rb"[!-~]+")
STATUS_RE = re.compile(rb"HTTP/[\d.]+ (\d{3})")
DATE_RE = re.compile(rb"(?i)\0date:\s*([^\0\r\n]+)")
# Titles that say nothing about the user.
GENERIC = {"", "claude", "new chat", "untitled"}


def default_paths():
    home = Path.home()
    # Only the macOS path comes from a published report. The others are where
    # Electron apps keep their cache by convention.
    return [
        home / "Library/Application Support/Claude/Cache/Cache_Data",
        Path(os.environ.get("APPDATA", home / "AppData/Roaming")) / "Claude/Cache/Cache_Data",
        home / ".config/Claude/Cache/Cache_Data",
    ]


def request_urls(data):
    """URLs of requests to the image address in one cache file."""
    if len(data) >= 24 and struct.unpack("<Q", data[:8])[0] == SIMPLE_CACHE_MAGIC:
        # One entry per file. The key has a stated length and the reply body
        # follows it with no separator, so cut by length.
        key = data[24:24 + struct.unpack("<I", data[12:16])[0]]
        at = key.rfind(HOST)
        return [key[at:]] if at >= 0 else []
    return sorted(set(URL_RE.findall(data)))


def clean_title(raw):
    # Titles come from web content. Drop control characters before printing one.
    text = "".join(c if c.isprintable() else " " for c in raw)
    return re.sub(r"\s+[-–—|\\]\s+Claude$", "", text.strip()).strip()


def prompt_in(address):
    """True when a page address carries a pre-filled prompt or search text."""
    query = parse_qs(urlsplit(address).query)
    return any(v.strip() for k in ("q", "prompt", "query", "search") for v in query.get(k, []))


def read_entry(data):
    out = []
    for url in request_urls(data):
        q = parse_qs(urlsplit(url.decode("ascii", "replace")).query)
        title = clean_title(q.get("t", [""])[0])
        out.append({
            "title": "" if title.lower() in GENERIC else title,
            "prompt": any(prompt_in(a) for k in ("u", "rf") for a in q.get(k, [])),
        })
    if len(out) == 1:  # reply headers can be matched to a request only then
        status, date = STATUS_RE.search(data), DATE_RE.search(data)
        out[0]["ok"] = bool(status and status[1] == b"200")
        try:
            out[0]["date"] = parsedate_to_datetime(date[1].decode("ascii", "replace")).date().isoformat()
        except (TypeError, ValueError):
            pass
    return out


def scan(folder):
    rows, unreadable = [], 0
    for path in sorted(p for p in folder.rglob("*") if p.is_file()):
        try:
            data = path.read_bytes()
        except OSError:
            unreadable += 1
            continue
        if HOST in data:
            rows += read_entry(data)
    return rows, unreadable


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--path", type=Path, action="append", help="cache folder to read (repeatable)")
    ap.add_argument("--show-titles", action="store_true", help="print the titles found; do not share that output")
    args = ap.parse_args(argv)

    folders = [p for p in (args.path or default_paths()) if p.is_dir()]
    if not folders:
        print("No cache folder found. Pass one with --path.", file=sys.stderr)
        return 2
    # Claude pages opened in a preview pane have a cache of their own.
    folders += [c for f in folders for c in f.parent.parent.glob("Partitions/*/Cache/Cache_Data") if c.is_dir()]
    rows, unreadable = [], 0
    for folder in dict.fromkeys(f.resolve() for f in folders):
        found, bad = scan(folder)
        rows += found
        unreadable += bad

    titled = [r for r in rows if r["title"]]
    prompts = [r for r in rows if r["prompt"]]
    dates = sorted(r["date"] for r in rows if r.get("date"))
    print(f"Cached requests to the Sift image address: {len(rows)}")
    print(f"  with a stored HTTP 200 reply:            {sum(bool(r.get('ok')) for r in rows)}")
    print(f"  carrying a specific title:               {len(titled)} ({len({r['title'] for r in titled})} different)")
    print(f"  page address carrying prompt text:       {len(prompts)}")
    if dates:
        print(f"  dates of replies:                        {dates[0]} to {dates[-1]}")
    if unreadable:
        print(f"  files that could not be read:            {unreadable}")
    if args.show_titles:
        for r in titled:
            print(f"    {r.get('date', 'no date'):<10}  {r['title']}")
    elif titled:
        print("Run again with --show-titles to read them on this screen.")
    if not titled and not prompts:
        print("Nothing specific in this cache. Older entries may already be gone.")
    return 1 if titled or prompts else 0


if __name__ == "__main__":
    sys.exit(main())
