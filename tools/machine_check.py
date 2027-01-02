#!/usr/bin/env python3
"""Compare the developer tools on this computer with the advisories.

    python3 tools/machine_check.py          # inside a stated range, and a reading list
    python3 tools/machine_check.py --all    # every advisory behind each line

Collects names and versions of AI apps, editor extensions, global npm and uv
tools, MCP server packages and common command-line tools. It downloads the
public advisory index (or reads it from this clone) and compares on this
computer. Nothing about the computer is sent. MCP server names, settings and
keys are never printed.

  UPDATE  the installed version is inside a range the advisory states
  READ    open advisories from the last 180 days name the product and state
          no range this script can compare. One line per product, newest first.

An empty result is not a clean bill of health: advisories cover the incidents
in this repository, not every CVE. Project lockfiles: use tools/quickcheck.py.
Exit code: 0 no UPDATE, 1 at least one UPDATE, 2 no advisory data.
"""
import argparse
import json
import plistlib
import re
import shutil
import subprocess
import sys
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://pranava0x0.github.io/vibe-coding-security"
OPEN = {"active", "ongoing", "mitigated", "unconfirmed"}
RECENT = timedelta(days=180)
# command -> names advisories use for it
COMMANDS = {
    "node": ["node.js"], "git": ["git"], "gh": ["github cli", "gh"], "npm": ["npm cli", "npm"], "pnpm": ["pnpm"],
    "bun": ["bun"], "deno": ["deno"], "uv": ["uv"], "docker": ["docker desktop", "docker engine"], "ollama": ["ollama"],
    "claude": ["claude code", "@anthropic-ai/claude-code"], "codex": ["codex cli", "openai codex cli", "@openai/codex"], "gemini": ["gemini cli", "@google/gemini-cli"],
    "opencode": ["opencode"],
}
# macOS app name -> names advisories use for it
MAC_APPS = {
    "Claude": ["claude desktop"], "ChatGPT": ["chatgpt desktop", "chatgpt/codex desktop", "codex desktop"],
    "Codex": ["codex desktop", "chatgpt/codex desktop"], "Antigravity": ["google antigravity", "antigravity"],
    "Antigravity IDE": ["google antigravity", "antigravity"], "Cursor": ["cursor", "cursor desktop"],
    "Visual Studio Code": ["vs code", "visual studio code"], "Windsurf": ["windsurf"], "Docker": ["docker desktop"],
    "GitHub Copilot": ["github copilot app"], "Ollama": ["ollama"], "LM Studio": ["lm studio"],
}
VERSION = r"\d+(?:\.\d+)+"
PRE = r"(?:[-.]?(?:(?:alpha|beta|rc|dev|canary|next|nightly|preview|insiders)(?:[.-]?\w+)*|(?:a|b)\d+))?"
FULL = VERSION + PRE


def num(v):
    """Sortable version: four numbers, then the prerelease part.

    1.2.0-beta.2 sorts before 1.2.0-beta.10, and both sort before 1.2.0.
    """
    m = re.match(r"\D*(\d+(?:\.\d+)*)(.*)", v)
    if not m:
        return None
    numbers = [int(x) for x in m[1].split(".")][:4]
    tail = re.match(PRE, m[2])[0] or (m[2].split("+")[0] if m[2].startswith("-") else "")
    parts = tuple((0, int(x), "") if x.isdigit() else (1, 0, x.lower()) for x in re.findall(r"\d+|[A-Za-z]+", tail))
    return tuple(numbers + [0] * (4 - len(numbers))), (0, parts) if parts else (1, ())


def output(*cmd):
    if not shutil.which(cmd[0]):
        return ""
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=20).stdout
    except (OSError, subprocess.SubprocessError):
        return ""


# Options of npx, uvx and similar whose next argument names a package.
PACKAGE_OPTIONS = {"--package", "--from", "--with"}
SUBCOMMANDS = {"dlx", "run", "tool", "exec", "x"}
SPEC = re.compile(rf"(@?[A-Za-z0-9][\w./-]*?)(?:\[[\w,.-]+\])?(?:(?:@|==)({FULL}|latest))?(?:[<>~!=]=?.*)?")


def launched_packages(command, args):
    """[(name, version or "")] for the packages a launcher command starts."""
    tool = re.split(r"[/\\]", command)[-1].removesuffix(".cmd").removesuffix(".exe")
    if tool not in ("npx", "uvx", "bunx", "pnpm", "uv"):
        return []
    named = PACKAGE_OPTIONS | ({"-p"} if tool == "npx" else set())
    specs, target, args = [], None, [str(a) for a in args]
    while args:
        arg = args.pop(0)
        option, eq, value = arg.partition("=")
        if option in named:
            specs.append(value if eq else args.pop(0) if args else "")
        elif arg.startswith("-"):
            # An unknown option may take a value, and it may be a secret.
            # Only plain switches are followed by the package name.
            if not eq and arg not in ("-y", "--yes", "-q", "--quiet", "--silent", "--no-cache", "--isolated", "--refresh", "--offline", "--bun"):
                args = args[1:]
        elif arg not in SUBCOMMANDS:
            target = arg
            break
    # With --from or --package, the target is only the name of a command.
    if target and not (specs and tool != "uv"):
        specs.append(target)
    found = [SPEC.fullmatch(s) for s in specs]
    return [(m[1], m[2] or "") for m in found if m and not m[1].endswith((".py", ".js", ".ts"))]


def mcp_packages(home):
    """Packages started by MCP servers. Reads no env, header or later argument."""
    found = set()

    def visit(node):
        if isinstance(node, dict):
            if isinstance(node.get("args"), list):
                command = str(node.get("command", ""))
                ecosystem = "pypi" if re.search(r"(^|[/\\])uvx?(\.exe)?$", command) else "npm"
                found.update((ecosystem, *p) for p in launched_packages(command, node["args"]))
            for v in node.values():
                visit(v)
        elif isinstance(node, list):
            for v in node:
                visit(v)
    for rel in (".claude.json", ".cursor/mcp.json", "Library/Application Support/Claude/claude_desktop_config.json",
                ".config/Claude/claude_desktop_config.json", "AppData/Roaming/Claude/claude_desktop_config.json"):
        try:
            visit(json.loads((home / rel).read_text(encoding="utf-8")))
        except (OSError, ValueError):
            pass
    return found


def inventory(home):
    """[(label, version, names)], without duplicates."""
    items = set()
    for cmd, names in COMMANDS.items():
        m = re.search(FULL, output(cmd, "--version"))
        if m:
            items.add((names[0], m[0], tuple(names)))
    for base in (Path("/Applications"), home / "Applications"):
        for app, names in MAC_APPS.items():
            try:
                info = plistlib.loads((base / f"{app}.app/Contents/Info.plist").read_bytes())
                items.add((f"{app} app", str(info["CFBundleShortVersionString"]), tuple(names)))
            except (OSError, KeyError, ValueError, plistlib.InvalidFileException):
                pass
    for folder in (".vscode", ".cursor", ".antigravity", ".antigravity-ide", ".windsurf"):
        for d in (home / folder / "extensions").glob("*"):
            m = re.match(rf"([\w-]+\.[\w.-]+?)-({FULL})", d.name)
            if m:
                items.add((f"extension {m[1]}", m[2], ("extension:" + m[1].lower(),)))
    try:
        for name, d in json.loads(output("npm", "ls", "-g", "--depth=0", "--json") or "{}").get("dependencies", {}).items():
            if name not in ("npm", "corepack"):
                items.add((name, d.get("version", ""), ("npm:" + name.lower(),)))
    except ValueError:
        pass
    for m in re.finditer(rf"^([\w.-]+) v({FULL})", output("uv", "tool", "list"), re.M):
        items.add((m[1], m[2], ("pypi:" + m[1].lower(),)))
    for ecosystem, name, version in mcp_packages(home):
        items.add((f"MCP package {name}", version, (f"{ecosystem}:{name.lower()}",)))
    return sorted(items)


V = rf"v?({FULL})(?![.]?\d|\.x)"
LINE = r"(?:\b(\d+(?:\.\d+(?=\.x))?)(?:\.x)?\s+)?"
SEP = r"(?:\s*,\s*(?:and|or)\s+|\s*,\s*|\s+(?:and|or)\s+|\s+/\s+)"
FIXES = re.compile(rf"{LINE}(?:\b(?:before|below|prior to)|<)\s*({V}(?:{SEP}{V})*)")
RANGE = re.compile(rf"{V}\s*(?:(before|below|<)|(?:up to|to|through|-|–)\s*(below|before|<)?)\s*{V}")
UP_TO = re.compile(rf"{LINE}(?:\b(?:through|up to)|<=|≤)\s*{V}|{V}\s+(?:and|or)\s+(?:earlier|below|older|prior)\b")
FROM = re.compile(rf"{V}(?:\+|\s+(?:and|or)\s+(?:later|newer|above)\b)")

# Versions named as the fix, the latest release or a bundled part, not as affected.
NOT_AFFECTED = re.compile(
    rf"→.*|\b(?:fix(?:ed)?|patched|resolved|current release|latest|published|bundles?|pins|not including|no)"
    rf"(?:\s+(?:in|by|with|version|is|as|\w+ \^|\w+))?\s+{V}(?:{SEP}{V})*|{V}\s+fixes\b", re.I)


def below_fix(have, fixes):
    """Compare with the fix for the installed release line.

    "before 2.56.1, 2.55.1 and 2.54.1" gives one fix per line. A version on a
    line with no fix listed is affected when it is older than the newest fix.
    """
    for depth in (2, 1):
        same = [f for f in fixes if f[0][:depth] == have[0][:depth]]
        if same and (depth == 2 or len(same) == 1):
            return have < max(same)
    return have < max(fixes)


def compare(installed, text):
    """'in', 'out' or None (cannot tell) for one affected-versions sentence."""
    have = num(installed)
    if not have:
        return None
    text = re.sub(r"\b20\d\d-\d\d(-\d\d)?\b", "", text)
    # "3.1.0 through 3.2.x" ends after every 3.2 version. "2.x to 3.1" starts at 2.0.
    text = re.sub(r"((?:\b(?:through|up to|to)|<=|≤|\d\s*[-–])\s*v?\d+(?:\.\d+)*)\.x\b", r"\1.999999", text)
    text = re.sub(r"\b(\d+(?:\.\d+)*)\.x(?=\s*(?:through|up to|to|[-–])\s*v?\d)", r"\1.0", text)
    text = re.sub(r"((?:\b(?:before|below)|<)\s*v?\d+(?:\.\d+)*)\.x\b", r"\1.0", text)
    major = re.search(r"\b(\d+) (?:alpha|beta|rc|releases)\b", text)
    only = re.search(r"on the (\d+)\.x line", text)
    if any(m and int(m[1]) != have[0][0] for m in (major, only)):
        return "out"

    def on_line(line):
        numbers = tuple(int(x) for x in (line or "").split(".") if x)
        return have[0][:len(numbers)] == numbers

    verdicts, groups, last = [], [[]], 0
    for line in re.findall(r"\b(\d+)\.x\s+(?:and|or)\s+(?:older|earlier|below)\b", text):
        verdicts.append(have[0][0] <= int(line))
    for m in RANGE.finditer(text):
        low, high = num(m[1]), num(m[4])
        verdicts.append(low <= have and (have < high if m[2] or m[3] else have <= high))
    rest = RANGE.sub(" ", text)
    for m in FIXES.finditer(rest):
        listed = [num(v) for v in re.findall(FULL, m[2])]
        if m[1]:
            verdicts.append(on_line(m[1]) and below_fix(have, listed))
            continue
        # "before A, before B" lists the fix per release line. With a CVE after
        # the first one they are separate flaws, and each counts.
        if "CVE-" in rest[last:m.start()]:
            groups.append([])
        groups[-1] += listed
        last = m.end()
    verdicts += [below_fix(have, g) for g in groups if g]
    verdicts += [on_line(m[1]) and have <= num(m[2] or m[3]) for m in UP_TO.finditer(rest)]
    verdicts += [have >= num(m[1]) for m in FROM.finditer(rest)]
    # A version named on its own, such as a tested build or "and 0.3.0-beta.1".
    for clause in (NOT_AFFECTED, FIXES, UP_TO, FROM):
        rest = clause.sub(" ", rest)
    if not re.search(r"\b(fixed|absent|not affected)\b", rest, re.I):
        if have in [num(v) for v in re.findall(FULL, rest)]:
            return "in"
    if verdicts:
        return "in" if any(verdicts) else "out"
    lines = re.findall(r"\b(\d+(?:\.\d+)?)\.x\b", text)
    return "out" if lines and not any(map(on_line, lines)) else None


ECOSYSTEM = r"(?:npm|pypi|rubygems|nuget|packagist|(?:rust )?crate|go module)(?: packages?)?:? (?=`)"
ONE_NAME = r"`?@?[\w./-]+`?(?:,? and |, )"


def names_match(names, text):
    """The entry is about this product: it starts with the name.

    Allows an ecosystem label and a list, as in "npm `a`, `b` and `c` before 2.0".
    """
    text = text.lower().strip("\" ")
    labels = {eco for eco, label in (("npm", r"npm|javascript|typescript"), ("pypi", r"pypi|python")) if re.search(rf"\b(?:{label})\b", text)}
    text = re.sub(rf"^{ECOSYSTEM}", "", text)
    for name in names:
        kind, colon, rest = name.partition(":")
        if colon:
            name = rest
        if kind in ("npm", "pypi") and colon and labels and kind not in labels:
            continue  # the same name in the other registry
        # publisher.name is unique, so it may stand anywhere in the entry.
        if kind == "extension" and re.search(rf"(?<![\w./-]){re.escape(name)}(?![\w/-]|\.\w)", text):
            return True
        # "npm" alone usually labels the registry. The tool is "npm 12.2.3".
        end = r"\s+v?\d" if name == "npm" else r"(?![\w/-]|\.\w)"
        if re.match(rf"(?:{ONE_NAME})*`?{re.escape(name)}{end}", text):
            return True
    return False


def segments(text):
    """Split "@a/x before 2.0, @a/y before 3.0" into one piece per package.

    "@a/x and @a/y before 2.0" stays whole, because they share the range.
    """
    out = [""]
    for piece in re.split(r"((?:,| and) (?=`?@[\w-]+/))", text):
        if re.match(r"`?@[\w-]+/", piece) and re.search(VERSION, out[-1]):
            out.append(piece)
        else:
            out[-1] += piece
    return out


def load_index():
    local = ROOT / "advisories"
    if local.is_dir():
        try:
            import yaml
        except ImportError:
            pass
        else:
            rows = []
            for p in local.glob("20*.md"):
                fm = yaml.safe_load(p.read_text(encoding="utf-8").split("\n---", 1)[0])
                fm["url"] = f"{SITE}/advisories/{p.stem}.html"
                rows.append(fm)
            return rows
    import urllib.request
    with urllib.request.urlopen(f"{SITE}/api/v1/advisories.json", timeout=30) as r:
        return json.load(r)["advisories"]


def evaluate(items, rows, today):
    update, read, past = [], [], []
    for label, version, names in items:
        for a in rows:
            entries = [s for t in a.get("tools_affected") or [] for s in segments(str(t)) if names_match(names, s)]
            if not entries:
                continue
            verdicts = [(compare(version, t), t) for t in entries]
            hit = next((t for v, t in verdicts if v == "in"), None)
            row = (str(a["date_disclosed"]), str(a["severity"]), label, version, hit or entries[0], a["url"])
            if hit:
                update.append(row)
            elif any(v is None for v, _ in verdicts):
                if a["status"] in OPEN and today - date.fromisoformat(row[0][:10]) <= RECENT:
                    row = row[:4] + (next(t for v, t in verdicts if v is None), row[5])
                    read.append(row)
            else:
                past.append(row)
    return [sorted(set(x), reverse=True) for x in (update, read, past)]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--all", action="store_true", help="list every advisory to read, and those the installed version is past")
    args = ap.parse_args(argv)
    try:
        rows = load_index()
    except OSError as e:
        print(f"Could not read the advisory index: {e}", file=sys.stderr)
        return 2
    items = inventory(Path.home())
    update, read, past = evaluate(items, rows, date.today())
    print(f"{len(items)} tools found, {len(rows)} advisories compared.")
    for title, found in (("UPDATE", update), ("READ", read if args.all else []), ("PAST THE FIX", past if args.all else [])):
        if found:
            print(f"\n{title} ({len(found)})")
        for when, severity, label, version, text, url in found:
            print(f"  {label} {version or '(version not pinned)'}  [{severity}, {when}]\n    affected: {text}\n    {url}")
    if read and not args.all:
        print(f"\nREAD ({len(read)}, --all lists them)")
        newest = {}
        for row in read:
            newest.setdefault((row[2], row[3]), []).append(row[5])
        for (label, version), urls in newest.items():
            print(f"  {label} {version}: {len(urls)} open, newest {urls[0]}")
    if not update:
        print("\nNo installed version is inside a stated range.")
    return 1 if update else 0


if __name__ == "__main__":
    sys.exit(main())
