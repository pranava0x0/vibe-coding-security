"""tools/ai_app_trackers.py on synthetic app folders."""
import json
import os
import struct
import subprocess
import sys
from pathlib import Path

TOOL = Path(__file__).resolve().parent.parent / "tools" / "ai_app_trackers.py"


def run(home, *args):
    env = {**os.environ, "HOME": str(home), "USERPROFILE": str(home), "PATH": "/nonexistent",
           "APPDATA": str(home / "none"), "LOCALAPPDATA": str(home / "none")}
    for name in ("DISABLE_TELEMETRY", "DISABLE_ERROR_REPORTING", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC", "DO_NOT_TRACK"):
        env.pop(name, None)
    return subprocess.run([sys.executable, str(TOOL), *args], capture_output=True, text=True, env=env)


def put(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def cached(url, body=b"GIF89a"):
    key = b"1/0/_dk_https://app.example https://app.example " + url.encode()
    return struct.pack("<QIII", 0xFCFB6D1BA7725C30, 5, len(key), 0) + b"\0" * 4 + key + body


def cursor(home):
    put(home / "Applications/Cursor.app/Contents/Resources/app/main.js", b"x='https://cdn.segment.com/a.js'")
    put(home / ".config/Cursor/Cache/Cache_Data/a_0", cached("https://o1.ingest.sentry.io/1?t=Private%20title"))
    put(home / ".config/Cursor/Cache/Cache_Data/b_0", cached("https://visited.example/", b"load https://www.fullstory.com/fs.js"))
    put(home / ".config/Cursor/Partitions/preview/Cache/Cache_Data/c_0", cached("https://static.hotjar.com/a.js"))
    put(home / ".cursor/extensions/acme.helper-1.2.3/out.js", b"https://api2.amplitude.com/2/httpapi")


def test_separates_contains_contacted_and_extensions(tmp_path):
    cursor(tmp_path)
    r = run(tmp_path, "--app", "cursor", "--json")
    got = json.loads(r.stdout)["cursor"]
    assert r.returncode == 1
    assert got["contains"] == ["Segment"]
    # Not FullStory (only named in a page body) and not Hotjar (preview pane).
    assert got["contacted"] == ["Sentry"] and got["built_in_browser"] == 1
    assert got["extensions"] == {"acme.helper": ["Amplitude"]}


def test_output_has_no_titles_visited_sites_or_paths(tmp_path):
    cursor(tmp_path)
    for args in ((), ("--json",)):
        out = run(tmp_path, "--app", "cursor", *args).stdout
        assert "Private" not in out and "visited.example" not in out and str(tmp_path) not in out


def test_compare_prints_only_new_services(tmp_path):
    cursor(tmp_path)
    base = tmp_path / "before.json"
    base.write_text(run(tmp_path, "--app", "cursor", "--json").stdout)
    assert run(tmp_path, "--app", "cursor", "--compare", str(base)).returncode == 0
    put(tmp_path / "Applications/Cursor.app/Contents/new.js", b"https://s-cdn.anthropic.com/s.js")
    r = run(tmp_path, "--app", "cursor", "--compare", str(base))
    assert r.returncode == 1 and "Sift" in r.stdout and "Segment" not in r.stdout


def test_missing_cache_is_reported_as_not_checked(tmp_path):
    put(tmp_path / "Applications/Claude.app/a.js", b"nothing")
    r = run(tmp_path, "--app", "claude")
    assert r.returncode == 0 and "not checked" in r.stdout


def test_claude_code_cli_program_and_opt_out(tmp_path):
    put(tmp_path / ".local/share/claude/versions/9.9.9", b"\x7fELF https://http-intake.logs.us5.datadoghq.com/")
    assert "no opt-out variable" in run(tmp_path, "--app", "claude-code").stdout
    put(tmp_path / ".claude/settings.json", b'{"env": {"DISABLE_TELEMETRY": "1"}}')
    out = run(tmp_path, "--app", "claude-code").stdout
    assert "Datadog" in out and "set: DISABLE_TELEMETRY" in out


def test_settings_for_vscode_and_codex(tmp_path):
    put(tmp_path / ".config/Code/User/settings.json", b'{\n  "telemetry.telemetryLevel": "off"\n}')
    assert "telemetryLevel is off" in run(tmp_path, "--app", "vscode").stdout
    put(tmp_path / "Applications/Codex.app/a.js", b"codex_turn_diff_event")
    put(tmp_path / ".codex/config.toml", b"[analytics]\nenabled = false\n")
    out = run(tmp_path, "--app", "codex").stdout
    assert "analytics.enabled is false" in out and "Git diff event" in out


def test_nothing_found(tmp_path):
    assert run(tmp_path, "--app", "windsurf").returncode == 2


def test_blocklist_entries_are_not_reported(tmp_path):
    put(tmp_path / "Applications/Cursor.app/block.js",
        b'["bluekai.com","hotjar.com","fullstory.com","clarity.ms"] {"origin":"https://google-analytics.com/"}')
    assert run(tmp_path, "--app", "cursor").returncode == 0
    put(tmp_path / "Applications/Cursor.app/real.js", b"https://static.hotjar.com/c/hotjar.js")
    assert "Hotjar" in run(tmp_path, "--app", "cursor").stdout


def test_catalogs_and_allowlists_are_not_reported_but_settings_are(tmp_path):
    put(tmp_path / "Applications/Antigravity.app/a.js",
        b'{name:"FullStory",domains:["*.fullstory.com"]},{domains: ["hexagon-analytics.com"]} ["auth.example","browser-intake-datadoghq.com"]')
    assert run(tmp_path, "--app", "antigravity").returncode == 0
    put(tmp_path / "Applications/Antigravity.app/b.js", b'x={siftCdnHost:"s-cdn.anthropic.com"}')
    assert "Sift" in run(tmp_path, "--app", "antigravity").stdout


def test_rankings_joined_strings_and_filter_rules_are_not_reported(tmp_path):
    put(tmp_path / "Applications/Claude.app/a.bin",
        b'aol.com\nhotjar.com\ndeepl.com buy.stripe.comarkoselabs.comfuncaptcha.com '
        b'{name:"Hotjar",homepage: "https://www.hotjar.com/"} ["//x.example/", "//api.mixpanel.com/track/"]')
    assert run(tmp_path, "--app", "claude").returncode == 0
    put(tmp_path / "Applications/Claude.app/b.js", b'init({site:"us5.datadoghq.com"})')
    assert "Datadog" in run(tmp_path, "--app", "claude").stdout


def test_contact_is_judged_by_host_not_by_a_name_in_the_path():
    import importlib.util
    spec = importlib.util.spec_from_file_location("trackers", TOOL)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.went_to(b"https://static.hotjar.com/a.js?x=1", b"hotjar.com")
    assert mod.went_to(b"https://www.google-analytics.com/g/collect?v=2", b"google-analytics.com/g/collect")
    assert not mod.went_to(b"https://blog.example/about-hotjar.com", b"hotjar.com")
    assert not mod.went_to(b"https://notclarity.ms/a", b"clarity.ms")
    assert not mod.went_to(b"https://clarity.msn.com/a", b"clarity.ms")
