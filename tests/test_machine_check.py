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
    ("24.0.0", "Node.js 22.x before 22.23.5, 24.x before 24.22.3, 26.x before 26.13.1", "in"),
    ("24.22.3", "Node.js 22.x before 22.23.5, 24.x before 24.22.3, 26.x before 26.13.1", "out"),
    ("22.25.0", "Node.js before 26.15.0, 24.22.0 and 22.24.0", "out"),
    ("25.1.0", "Node.js before 26.15.0, 24.22.0 and 22.24.0", "in"),
    ("2.0.5", "x 1.0.0 to 1.2.3 and 2.0.0 to 2.1.0", "in"),
    ("1.5.0", "x 1.0.0 to 1.2.3 and 2.0.0 to 2.1.0", "out"),
    ("3.13.0.5", "Kong 3.10.0.0 before 3.10.0.20, 3.13.0.0 before 3.13.0.12", "in"),
    ("3.12.0.0", "Kong 3.10.0.0 before 3.10.0.20, 3.13.0.0 before 3.13.0.12", "out"),
    ("4.0.5", "fastmcp 2.10.0 up to 3.4.8 and 4.0.0a1 up to 4.0.11", "in"),
    ("0.0.400", "pkg before 0.0.345 (CVE-A) and before 0.0.589 (CVE-B)", "in"),
    ("2.1.178", "Claude Code < 2.1.179", "in"),
    ("2.1.179", "Claude Code < 2.1.179", "out"),
    ("3.5.0", "python-jose ≤ 3.5.0 (no fix)", "in"),
    ("2.111.2", "Supabase Realtime server <= 2.111.1", "out"),
    ("0.24.0", "RAGFlow 0.24.0 and earlier", "in"),
    ("0.13.0", "xoscar 0.12.0 and later without a key", "in"),
    ("8.2.0", "@r/node and @r/serve before 7.18.6, and 8.0.0 to before 8.3.1", "in"),
    ("8.3.1", "@r/node and @r/serve before 7.18.6, and 8.0.0 to before 8.3.1", "out"),
    ("11.0.0-alpha.1", "storybook 11.0.0-alpha.0 before 11.0.0-alpha.6", "in"),
    ("11.0.0-alpha.10", "storybook 11.0.0-alpha.0 before 11.0.0-alpha.6", "out"),
    ("11.0.0", "storybook 11.0.0-alpha.0 before 11.0.0-alpha.6", "out"),
    ("1.110.0-rc.1", "litellm below 1.110.0-rc.2", "in"),
    ("1.2.3-beta.1", "pkg before 1.2.3", "in"),
    ("1.2.3+build.5", "pkg before 1.2.3", "out"),
    ("0.3.0-beta.1", "@gomission/mcp 0.2.0 to before 0.2.2 and 0.3.0-beta.1", "in"),
    ("0.2.2", "@gomission/mcp 0.2.0 to before 0.2.2 and 0.3.0-beta.1", "out"),
    ("16.4.1", "Next.js 16.0.0 – 16.4.0 → 16.4.1", "out"),
    ("2.14.0", "PyJWT ≤ 2.13.0 (2.14.0 fixes CVE-2026-102268)", "out"),
    ("2.50.2", "n8n self-hosted below 1.123.102, 2.49.7 or 2.50.2", "out"),
    ("19.4.0", "GitLab 19.2.0 through 19.2.7, 19.3.0 through 19.3.4, 19.4.0 and 19.4.1", "in"),
    ("15.5.29", "next 15.0.0 through 15.5.28 (fix 15.5.29)", "out"),
    ("1.2.4", "pkg 1.2.3 (fixed in 1.2.4)", None),
    ("1.2.3", "pkg 1.2.3 (fixed in 1.2.4)", "in"),
    ("5.10.2", "transformers before 5.10.1 (CVE-A) and before 5.12.0 (CVE-B)", "in"),
    ("5.12.0", "transformers before 5.10.1 (CVE-A) and before 5.12.0 (CVE-B)", "out"),
    ("18.20.0", "Node.js 20.x and older (end of life, no fix)", "in"),
    ("22.24.0", "Node.js 20.x and older (end of life, no fix)", "out"),
    ("17.12", "PostgreSQL 18 before 18.7, 17 before 17.12, 16 before 16.16", "out"),
    ("17.11", "PostgreSQL 18 before 18.7, 17 before 17.12, 16 before 16.16", "in"),
    ("6.3.5", "adapter-vercel before 6.3.5 and 7.0.x before 7.0.2", "out"),
    ("7.0.1", "adapter-vercel before 6.3.5 and 7.0.x before 7.0.2", "in"),
    ("2.47.6", "n8n before 2.47.6 and before 2.48.3", "out"),
    ("3.1.1", "SurrealDB 3.1.0 through 3.2.x", "in"),
    ("3.2.9", "SurrealDB 3.1.0 through 3.2.x", "in"),
    ("3.3.0", "SurrealDB 3.1.0 through 3.2.x", "out"),
    ("2.5.0", "pkg 2.x to 3.1.0", "in"),
    ("1.9.0", "pkg before 2.x", "in"),
    ("4.0.0a2", "fastmcp 4.0.0a1 up to 4.0.11", "in"),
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


def test_names_after_an_ecosystem_label_or_in_a_list():
    assert mc.names_match(("convex",), "npm `convex` 1.15.0 through 1.47.0")
    assert mc.names_match(("enzyme-jax",), "PyPI packages `enzyme-ad` and `enzyme-jax`")
    assert mc.names_match(("@vitest/ui",), "vitest, @vitest/ui, @vitest/browser 5.0.0-beta.6 before 5.0.5")
    assert not mc.names_match(("install",), "npm install in CI runners")
    assert not mc.names_match(("raster-svg",), "npm projects that depend on raster-svg")


def test_each_package_keeps_its_own_range():
    row = {"date_disclosed": "2026-12-01", "severity": "high", "status": "patched", "url": "u",
           "tools_affected": ["@a/x 2.0.0 before 2.3.0, @a/y before 5.0.2"]}
    got = lambda name: len(mc.evaluate([(name, "2.3.0", (name,))], [row], date(2027, 1, 1))[0])
    assert got("@a/x") == 0 and got("@a/y") == 1
    assert len(mc.segments("@a/x and @a/y before 2.0.0")) == 1


def test_evaluate_sorts_into_groups():
    row = lambda **k: {"date_disclosed": "2026-12-01", "severity": "high", "status": "patched", "url": "u", **k}
    rows = [row(tools_affected=["Git before 2.56.1"]), row(tools_affected=["Git before 2.1.0"], url="old"),
            row(tools_affected=["Git users"], status="active", url="read"), row(tools_affected=["Git users"], url="closed")]
    update, read, past = mc.evaluate([("git", "2.54.0", ("git",))], rows, date(2027, 1, 1))
    assert [r[5] for r in update] == ["u"] and [r[5] for r in read] == ["read"] and [r[5] for r in past] == ["old"]


def test_mcp_reader_takes_package_names_only(tmp_path):
    (tmp_path / ".claude.json").write_text(json.dumps({"projects": {"secret-project": {"mcpServers": {"private-name": {
        "command": "npx", "args": ["-y", "@acme/server@1.2.3", "--token", "abc"], "env": {"KEY": "value"}}}}}}))
    assert mc.mcp_packages(tmp_path) == {("npm", "@acme/server", "1.2.3")}


@pytest.mark.parametrize("command,args,want", [
    ("uvx", ["--from", "mcp-atlassian==0.24.8", "mcp-atlassian"], [("mcp-atlassian", "0.24.8")]),
    ("uvx", ["--from=mcp-x[cli]==1.0.0", "run-x"], [("mcp-x", "1.0.0")]),
    ("uvx", ["mcp-x@1.2.3"], [("mcp-x", "1.2.3")]),
    ("uvx", ["--python", "3.12", "mcp-x"], [("mcp-x", "")]),
    ("uvx", ["--from", "mcp-x>=1.0", "mcp-x"], [("mcp-x", "")]),
    ("/usr/local/bin/npx", ["-y", "-p", "@a/b@2.0.0", "serve"], [("@a/b", "2.0.0")]),
    ("npx", ["--yes", "@a/b@latest", "--token", "abc"], [("@a/b", "latest")]),
    ("npx", ["--token", "abc"], []),
    ("pnpm", ["dlx", "@a/b@2.0.0"], [("@a/b", "2.0.0")]),
    ("uv", ["run", "--with", "mcp-x==1.0.0", "server.py"], [("mcp-x", "1.0.0")]),
    ("node", ["server.js"], []),
])
def test_launched_packages(command, args, want):
    assert mc.launched_packages(command, args) == want


def test_extension_id_inside_an_entry_matches():
    text = "Coder VS Code extension `coder.coder-remote` from 0.1.20 before 1.14.6"
    assert mc.names_match(("extension:coder.coder-remote",), text)
    assert not mc.names_match(("extension:coder.coder",), text)
    assert mc.compare("1.14.5", text) == "in" and mc.compare("1.14.6", text) == "out"


def test_same_name_in_two_registries_and_npm_itself():
    assert mc.names_match(("pypi:braintrust",), "braintrust (PyPI) before 0.28.0")
    assert not mc.names_match(("pypi:braintrust",), "braintrust (npm) before 3.23.1")
    assert mc.names_match(("npm:braintrust",), "braintrust before 3.23.1")
    assert mc.names_match(("npm cli", "npm"), "npm 12.2.3, which bundles tar ^7.5.22")
    assert not mc.names_match(("npm cli", "npm"), "npm `vite` 8.0.0 through 8.1.6")
    assert mc.compare("12.2.3", "npm 12.2.3, which bundles tar ^7.5.22") == "in"


def test_known_advisories_are_found_in_the_corpus():
    rows = mc.load_index()
    update, _, _ = mc.evaluate([("git", "2.54.0", ("git",)), ("node.js", "22.20.0", ("node.js",))], rows, date(2027, 1, 1))
    assert {"git", "node.js"} <= {r[2] for r in update}
