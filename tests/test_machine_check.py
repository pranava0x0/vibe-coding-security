"""tools/machine_check.py: version comparison, name matching and privacy."""
import json
import sys
from datetime import date
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import machine_check as mc  # noqa: E402


@pytest.mark.parametrize("version,text,want", [
    ("2.54.0", "Git before 2.56.1, 2.55.1, 2.54.1 and 2.50.2", "in"),
    ("2.55.1", "Git before 2.56.1, 2.55.1, 2.54.1 and 2.50.2", "out"),
    ("2.56.1", "Git before 2.56.1, 2.55.1, 2.54.1 and 2.50.2", "out"),
    ("22.20.0", "Node.js 22.x before 22.24.0", "in"),
    ("22.20.0", "Node.js 26.x before 26.15.0", "out"),
    ("22.20.0", "Node.js 26.0.0 to 26.15.0", "out"),
    ("12.9.0", "pnpm 12.0.0 to below 12.10.0 with a setting", "in"),
    ("12.10.0", "pnpm 12.0.0 to below 12.10.0 with a setting", "out"),
    ("3.32.24", "Cursor Desktop below 3.32.25", "in"),
    ("1.0.0", "ChatGPT Classic before OpenAI's 2026-09-18 fix", None),
    ("20.1.1", "Claude Desktop for macOS", None),
    ("", "pkg before 1.2.3", None),
    ("1.5.0", "`vite-plus` through 1.5.0", "in"),
    ("22.24.0", "Node.js 27 alpha releases up to 27.0.0-alpha.0.3.0", "out"),
    ("2.1.300", "Claude Code 2.1.220 through 2.1.316", "in"),
    ("26.1.5", "ChatGPT Desktop 26.1.5 for macOS (tested by a researcher)", "in"),
    ("20.3.2", "Claude Desktop 20.3.2 (file absent, per a researcher)", None),
])
def test_compare(version, text, want):
    assert mc.compare(version, text) == want


def test_names_must_start_the_entry_and_be_whole():
    assert mc.names_match(("git",), "Git before 2.56.1")
    assert not mc.names_match(("git",), "GitHub Actions")
    assert not mc.names_match(("git",), "git-lfs before 3")
    assert not mc.names_match(("node.js",), "node-forge (npm) before 1.5.0")
    assert mc.names_match(("node-forge",), "node-forge (npm) before 1.5.0")


def test_evaluate_sorts_into_groups():
    row = lambda **k: {"date_disclosed": "2026-12-01", "severity": "high", "status": "patched", "url": "u", **k}
    rows = [row(tools_affected=["Git before 2.56.1"]), row(tools_affected=["Git before 2.1.0"], url="old"),
            row(tools_affected=["Git users"], status="active", url="read"), row(tools_affected=["Git users"], url="closed")]
    update, read, past = mc.evaluate([("git", "2.54.0", ("git",))], rows, date(2027, 1, 1))
    assert [r[5] for r in update] == ["u"] and [r[5] for r in read] == ["read"] and [r[5] for r in past] == ["old"]


def test_mcp_reader_takes_package_names_only(tmp_path):
    (tmp_path / ".claude.json").write_text(json.dumps({"projects": {"secret-project": {"mcpServers": {"private-name": {
        "command": "npx", "args": ["-y", "@acme/server@1.2.3", "--token", "abc"], "env": {"KEY": "value"}}}}}}))
    assert mc.mcp_packages(tmp_path) == {("@acme/server", "1.2.3")}


def test_known_advisories_are_found_in_the_corpus():
    rows = mc.load_index()
    update, _, _ = mc.evaluate([("git", "2.54.0", ("git",)), ("node.js", "22.20.0", ("node.js",))], rows, date(2027, 1, 1))
    assert {"git", "node.js"} <= {r[2] for r in update}
