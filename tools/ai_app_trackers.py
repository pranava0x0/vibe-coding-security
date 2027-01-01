#!/usr/bin/env python3
"""List tracking services that AI coding apps on this computer contain or contacted.

    python3 tools/ai_app_trackers.py                       # every known app found here
    python3 tools/ai_app_trackers.py --app cursor          # one app
    python3 tools/ai_app_trackers.py --path <app folder>   # any other app
    python3 tools/ai_app_trackers.py --json > before.json  # save a baseline
    python3 tools/ai_app_trackers.py --compare before.json # after an update: what is new

Local and read-only. Sends nothing. Prints service names and never file
contents, account ids, titles or paths. Apps with a built-in browser also cache
sites you visited, so hosts outside the list below are never named.

  contains   the address of the service is in the app or extension files. The
             code may never run.
  contacted  the address is in the app's own web cache or network record.

Neither shows WHAT was sent. For that, see
prevention/checking-what-an-ai-app-sends.md. A tracker behind the vendor's own
domain name is found only if it is already in the list. Native code can
contact a service without leaving a web cache.

Exit code: 0 nothing found or nothing new, 1 something found, 2 nothing to read.
"""
import argparse
import json
import mmap
import os
import re
import sys
from pathlib import Path

# service -> (kind, address fragments)
SERVICES = {
    "Sift": ("fraud / fingerprinting", ["cdn.sift.com", "hexagon-analytics.com", "hexagon-cdn.com", "s-cdn.anthropic.com"]),
    "Arkose Labs": ("fraud / fingerprinting", ["arkoselabs.com", "funcaptcha.com"]),
    "Fingerprint": ("fraud / fingerprinting", ["fpjs.io", "fpnpmcdn.net"]),
    "FullStory": ("session replay", ["fullstory.com"]),
    "LogRocket": ("session replay", ["logrocket.com", "logrocket.io", "lr-ingest.com", "lr-ingest.io"]),
    "Hotjar": ("session replay", ["hotjar.com", "hotjar.io"]),
    "Microsoft Clarity": ("session replay", ["clarity.ms"]),
    "Segment": ("product analytics", ["api.segment.io", "cdn.segment.com"]),
    "Amplitude": ("product analytics", ["api.amplitude.com", "api2.amplitude.com", "api.eu.amplitude.com"]),
    "Mixpanel": ("product analytics", ["api.mixpanel.com", "api-js.mixpanel.com"]),
    "PostHog": ("product analytics", ["i.posthog.com", "app.posthog.com"]),
    "Google Analytics": ("product analytics", ["google-analytics.com/g/collect", "google-analytics.com/mp/collect", "google-analytics.com/collect",
                                                "googletagmanager.com/gtag", "googletagmanager.com/gtm.js"]),
    "Statsig": ("feature flags / analytics", ["statsigapi.net", "featuregates.org", "api.statsig.com", "events.statsigapi.net"]),
    "LaunchDarkly": ("feature flags / analytics", ["events.launchdarkly.com"]),
    "Microsoft experiments": ("feature flags / analytics", ["exp-tas.com"]),
    "Sentry": ("crash reports", ["ingest.sentry.io", "ingest.us.sentry.io", "ingest.de.sentry.io"]),
    "Bugsnag": ("crash reports", ["notify.bugsnag.com", "sessions.bugsnag.com"]),
    "Datadog": ("logs / monitoring", ["browser-intake-datadoghq.com", "http-intake.logs.datadoghq.com", "http-intake.logs.us5.datadoghq.com"]),
    "Microsoft telemetry": ("vendor telemetry", ["events.data.microsoft.com", "vortex.data.microsoft.com", "dc.services.visualstudio.com", "in.applicationinsights.azure.com"]),
    "GitHub Copilot telemetry": ("vendor telemetry", ["copilot-telemetry.githubusercontent.com"]),
    "Google logging": ("vendor telemetry", ["play.googleapis.com/log"]),
    "Codex Git diff event": ("code upload event", ["codex_turn_diff_event"]),
}
# Ad blockers ship lists of bare tracker domains. For these fragments a match
# counts only inside an address (after "/", "." or "@"), not as a list entry.
# Google Analytics is matched by path because Chromium itself names the domain.
BARE = {"fullstory.com", "logrocket.com", "logrocket.io", "hotjar.com", "hotjar.io", "clarity.ms", "fpjs.io",
        "arkoselabs.com", "funcaptcha.com", "hexagon-cdn.com", "featuregates.org", "statsigapi.net", "exp-tas.com"}
NEEDLES = [(name, frag.encode()) for name, (_, frags) in SERVICES.items() for frag in frags]

# key -> label, app names to match, data folder names, extension folder under home
APPS = {
    "claude": ("Claude Desktop", ["claude"], ["Claude"], None),
    "claude-code": ("Claude Code CLI", [], [], None),
    "codex": ("ChatGPT / Codex Desktop", ["chatgpt", "codex"], ["ChatGPT", "Codex", "com.openai.chat", "com.openai.codex"], None),
    "codex-cli": ("Codex CLI", [], [], None),
    "antigravity": ("Antigravity", ["antigravity", "antigravity ide"], ["Antigravity", "Antigravity IDE"], ".antigravity/extensions"),
    "cursor": ("Cursor", ["cursor"], ["Cursor"], ".cursor/extensions"),
    "copilot": ("GitHub Copilot app", ["github copilot"], ["GitHub Copilot", "com.github.copilot"], None),
    "vscode": ("VS Code", ["visual studio code", "microsoft vs code", "code"], ["Code"], ".vscode/extensions"),
    "windsurf": ("Windsurf", ["windsurf"], ["Windsurf"], ".windsurf/extensions"),
}
# Command-line tools are single programs or npm packages, not app folders.
CLI_PATHS = {
    "claude-code": [".local/share/claude/versions/*", ".claude/local/node_modules/@anthropic-ai/claude-code",
                    "/opt/homebrew/lib/node_modules/@anthropic-ai/claude-code", "/usr/local/lib/node_modules/@anthropic-ai/claude-code",
                    "/opt/homebrew/Caskroom/claude-code/*"],
    "codex-cli": ["/opt/homebrew/lib/node_modules/@openai/codex", "/usr/local/lib/node_modules/@openai/codex",
                  "/opt/homebrew/Caskroom/codex/*"],
}
CLI_COMMAND = {"claude-code": "claude", "codex-cli": "codex"}
SKIP_SUFFIX = {".png", ".jpg", ".jpeg", ".gif", ".ico", ".icns", ".svg", ".woff", ".woff2", ".ttf", ".mp3", ".mp4",
               ".wav", ".pak", ".dat", ".map", ".md", ".wasm", ".pdb"}
SKIP_DIR = {"Electron Framework.framework", "locales", ".git"}


def present(data, frag):
    at = data.find(frag)
    if frag.decode() not in BARE:
        return at >= 0
    while at >= 0:
        if at and data[at - 1:at] in (b"/", b".", b"@"):
            return True
        at = data.find(frag, at + 1)
    return False


def services_in(path):
    """Names of services whose address is in this file."""
    try:
        if path.stat().st_size == 0:
            return set()
        with open(path, "rb") as f, mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as m:
            return {name for name, frag in NEEDLES if present(m, frag)}
    except (OSError, ValueError):
        return set()


def walk(root):
    if root.is_file():
        yield root
        return
    for folder, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIR]
        for name in files:
            path = Path(folder, name)
            if path.suffix.lower() not in SKIP_SUFFIX and not path.is_symlink():
                yield path


def scan_files(root):
    found = set()
    for path in walk(root):
        found |= services_in(path)
    return found


def scan_contacts(data_dir):
    """Services named in a Chromium web cache or network record."""
    found, seen = set(), False
    bases = [data_dir] + [p for p in (data_dir / "Partitions").glob("*") if p.is_dir()]
    for base in bases:
        targets = [base / "Cache" / "Cache_Data", base / "Network Persistent State",
                   base / "Network" / "Network Persistent State"]
        for target in targets:
            if target.exists():
                seen = True
                for path in ([target] if target.is_file() else target.iterdir()):
                    if path.is_file():
                        found |= services_in(path)
    return found if seen else None


def app_roots(home):
    env = os.environ
    local = Path(env.get("LOCALAPPDATA", home / "AppData/Local"))
    return [Path("/Applications"), home / "Applications", local / "Programs",
            Path(env.get("ProgramFiles", "C:/Program Files")), Path("/opt"), Path("/usr/share")]


def data_roots(home):
    return [home / "Library/Application Support", Path(os.environ.get("APPDATA", home / "AppData/Roaming")), home / ".config"]


def find_apps(key, home):
    _, names, data_names, _ = APPS[key]
    bundles = []
    for root in app_roots(home):
        try:
            entries = list(root.iterdir()) if names else []
        except OSError:
            continue
        for p in entries:
            if p.is_dir() and re.sub(r"\.app$", "", p.name, flags=re.I).lower() in names:
                bundles.append(p)
    for pattern in CLI_PATHS.get(key, []):
        base, rel = (Path("/"), pattern[1:]) if pattern.startswith("/") else (home, pattern)
        bundles += base.glob(rel)
    if key in CLI_COMMAND:
        from shutil import which
        hit = which(CLI_COMMAND[key])
        if hit:
            real = Path(hit).resolve()
            bundles.append(real.parent if real.suffix in {".js", ".mjs", ".cjs"} else real)
    data = [r / n for r in data_roots(home) for n in data_names if (r / n).is_dir()]
    return sorted(set(bundles)), sorted(set(data))


def setting(key, home):
    """State of the telemetry switch, where the vendor documents a file for it."""
    def read(path):
        try:
            return path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            return ""
    if key == "vscode":
        for root in data_roots(home):
            m = re.search(r'^\s*"telemetry\.telemetryLevel"\s*:\s*"(\w+)"', read(root / "Code/User/settings.json"), re.M)
            if m:
                return f"telemetry.telemetryLevel is {m[1]}"
        return "telemetry.telemetryLevel is not set"
    if key in ("codex", "codex-cli"):
        text = read(home / ".codex/config.toml")
        m = re.search(r"^\[analytics\][^\[]*?^\s*enabled\s*=\s*(true|false)", text, re.M) or \
            re.search(r"^\s*analytics\.enabled\s*=\s*(true|false)", text, re.M)
        return f"analytics.enabled is {m[1]}" if m else "analytics.enabled is not set"
    if key == "claude-code":
        names = ("DISABLE_TELEMETRY", "DISABLE_ERROR_REPORTING", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC", "DO_NOT_TRACK")
        text = read(home / ".claude/settings.json")
        on = [n for n in names if os.environ.get(n) or re.search(rf'"{n}"\s*:\s*"?(1|true)', text)]
        return "set: " + ", ".join(on) if on else "no opt-out variable is set"
    return None


def scan_app(key, home):
    label, _, _, ext = APPS[key]
    bundles, data = find_apps(key, home)
    ext_dir = home / ext if ext else None
    if not bundles and not data and not (ext_dir and ext_dir.is_dir()):
        return None
    contains, contacted, extensions = set(), None, {}
    for b in bundles:
        contains |= scan_files(b)
    for d in data:
        c = scan_contacts(d)
        if c is not None:
            contacted = (contacted or set()) | c
    if ext_dir and ext_dir.is_dir():
        for d in sorted(p for p in ext_dir.iterdir() if p.is_dir()):
            hit = scan_files(d)
            if hit:
                name = re.sub(r"-\d+\.\d+.*$", "", d.name)
                extensions[name] = sorted(set(extensions.get(name, [])) | hit)
    return {"label": label, "app_files": bool(bundles), "contains": sorted(contains),
            "contacted": None if contacted is None else sorted(contacted),
            "extensions": extensions, "setting": setting(key, home)}


def flat(report):
    out = set()
    for key, r in report.items():
        out |= {(key, "contains", s) for s in r["contains"]}
        out |= {(key, "contacted", s) for s in r["contacted"] or []}
        out |= {(key, f"extension {e}", s) for e, ss in r["extensions"].items() for s in ss}
    return out


def show(report):
    def names(items):
        return ", ".join(f"{s} ({SERVICES[s][0]})" for s in items) or "none from the list"
    for r in report.values():
        print(r["label"])
        print("  contains:  " + (names(r["contains"]) if r["app_files"] else "app files not found, not checked"))
        print("  contacted: " + ("no web cache or network record, not checked" if r["contacted"] is None else names(r["contacted"])))
        for ext, hits in r["extensions"].items():
            print(f"  extension {ext} contains: {names(hits)}")
        if r["setting"]:
            print("  setting:   " + r["setting"])


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--app", action="append", choices=sorted(APPS), help="check one app (repeatable)")
    ap.add_argument("--path", type=Path, action="append", help="check any app folder or program file")
    ap.add_argument("--json", action="store_true", help="print the report as JSON, to keep as a baseline")
    ap.add_argument("--compare", type=Path, help="print only what is new since a saved JSON report")
    args = ap.parse_args(argv)

    report = {}
    if args.path:
        for i, p in enumerate(args.path, 1):
            if p.exists():
                report[f"path{i}"] = {"label": p.name, "app_files": True, "contains": sorted(scan_files(p)),
                                      "contacted": None, "extensions": {}, "setting": None}
    else:
        for key in args.app or APPS:
            r = scan_app(key, Path.home())
            if r:
                report[key] = r
    if not report:
        print("None of the known apps was found. Pass a folder with --path.", file=sys.stderr)
        return 2
    if args.compare:
        new = sorted(flat(report) - flat(json.loads(args.compare.read_text(encoding="utf-8"))))
        for key, where, service in new:
            print(f"NEW  {report[key]['label']}: {where}: {service} ({SERVICES[service][0]})")
        if not new:
            print("Nothing new since the saved report.")
        return 1 if new else 0
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        show(report)
        print('"contains" is not proof of sending. See prevention/checking-what-an-ai-app-sends.md.')
    return 1 if flat(report) else 0


if __name__ == "__main__":
    sys.exit(main())
