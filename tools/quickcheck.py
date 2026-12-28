#!/usr/bin/env python3
"""Look up names in the advisory corpus.

    python tools/quickcheck.py litellm vite @charmland/crush
    python tools/quickcheck.py --lockfile package-lock.json requirements.txt
    python quickcheck.py --remote vite        # no clone: reads the hosted index

With --remote, or when no advisories/ folder sits beside the script, it reads
the hosted JSON index (titles, affected tools and tags, not full text).

Prints one line per advisory that mentions the name as a whole token, newest
first, with severity and status. Exit code 1 when any open advisory
(active, ongoing, mitigated, unconfirmed) matches, else 0. A match means
"read this file", not "you are affected": the file gives the version range.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OPEN = {"active", "ongoing", "mitigated", "unconfirmed"}


def load():
    rows = []
    for path in sorted((ROOT / "advisories").glob("*.md")):
        if path.name == "README.md":
            continue
        text = path.read_text(encoding="utf-8")
        head = text.split("\n---", 1)[0]
        field = lambda k: (re.search(rf"^{k}:\s*(.+)$", head, re.M) or [None, "?"])[1].strip().strip('"')
        rows.append((field("date_disclosed"), field("severity"), field("status"), path.name, text.lower()))
    return sorted(rows, reverse=True)


API = "https://pranava0x0.github.io/vibe-coding-security/api/v1/advisories.json"


def load_remote():
    import urllib.request
    with urllib.request.urlopen(API, timeout=30) as r:
        data = json.load(r)
    rows = []
    for a in data["advisories"]:
        text = " ".join([a["id"], a["title"], a.get("description") or "", " ".join(a.get("tools_affected") or []),
                         " ".join(a.get("tags") or [])]).lower()
        rows.append((a["date_disclosed"], a["severity"], a["status"], a["id"] + ".md", text))
    return sorted(rows, reverse=True)


def names_from_file(path):
    text = Path(path).read_text(encoding="utf-8", errors="replace")
    names = set()
    if path.endswith(".json"):
        try:
            data = json.loads(text)
        except ValueError:
            data = {}
        for key in ("dependencies", "devDependencies", "optionalDependencies"):
            names.update((data.get(key) or {}).keys())
        for key in (data.get("packages") or {}):
            if "node_modules/" in key:
                names.add(key.rsplit("node_modules/", 1)[1])
    else:
        for line in text.splitlines():
            m = re.match(r"\s*([A-Za-z0-9][A-Za-z0-9._-]*)\s*(?:[=<>~!\[;]|$)", line)
            if m and not line.lstrip().startswith(("#", "-")):
                names.add(m.group(1))
    return names


def main(argv):
    names, files = set(), False
    remote = "--remote" in argv or not (ROOT / "advisories").is_dir()
    for arg in argv:
        if arg == "--remote":
            continue
        if arg == "--lockfile":
            files = True
        elif files:
            names |= names_from_file(arg)
        else:
            names.add(arg)
    if not names:
        print(__doc__)
        return 2
    rows, hit_open = (load_remote() if remote else load()), False
    for name in sorted(names):
        token = re.compile(r"(?<![a-z0-9@/_.-])" + re.escape(name.lower()) + r"(?![a-z0-9_-])")
        matches = [r for r in rows if token.search(r[4])]
        if not matches:
            continue
        print(f"{name}: {len(matches)} advisory file(s)")
        for date, severity, status, fname, _ in matches[:8]:
            flag = "!" if status in OPEN else " "
            hit_open |= status in OPEN
            print(f" {flag} {date}  {severity:<8} {status:<11} advisories/{fname}")
        if len(matches) > 8:
            print(f"   ... {len(matches) - 8} older")
    if not hit_open:
        print("No open advisory mentions these names.")
    return 1 if hit_open else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
