---
id: 2026-10-graphify-code-knowledge-graph-skill-fortran-include-host-file-read-untrusted-repo-fixed-0-9-70
title: "Graphify code-graph skill: indexing an untrusted repo reads host files into the graph; the 0.9.70 fix is bypassed (CVE-2026-144587), 0.9.127 names no fix"
date_disclosed: 2026-09-27
last_updated: 2026-12-25
severity: medium
status: active
ecosystems: [python, pypi, agent-skills, claude-code, cursor, codex, mcp]
tools_affected: ["graphifyy 0.7.2 through 0.9.69 (PyPI; CLI `graphify`) when it indexes a repository containing Fortran sources", "the graphify skill installed into Claude Code (.claude/skills/graphify/SKILL.md), Cursor, Codex, Gemini CLI, Copilot, OpenCode, Aider, OpenClaw, Kiro and the other assistants its installer targets", "the optional graphifyy[mcp] stdio server"]
tags: [ghsa, agent-skill, path-traversal, file-read, exfiltration, untrusted-repo, claude-code, cursor, codex, mcp, vendor-advisory, db-date-lag]
---

## TL;DR
As of 2026-12-04 the 0.9.70 fix is bypassed. [CVE-2026-144587](https://cveawg.mitre.org/api/cve/CVE-2026-144587) covers 0.9.70 through 0.9.126. PyPI got 0.9.127 on 2026-12-05 and its release notes name no fix. See the updates below.

Graphify (`Graphify-Labs/graphify`, PyPI `graphifyy`, about 130k stars) is the "turn any codebase into a queryable knowledge graph" tool that installs itself as a skill into Claude Code, Cursor, Codex and some twenty other assistants, so `/graphify .` runs over whatever repository the agent is in. Before 0.9.70 its Fortran extractor ran the C preprocessor over `#include` directives with incomplete restrictions, so a crafted Fortran file in an untrusted repository made the tool read arbitrary files from the host and write their contents into the generated graph and output files, where the agent then reads them (GHSA-pcc4-rvhr-2pr8, CVSS 4.0 6.8, no CVE). The vendor published the fix on 2026-09-27 (0.9.70 on PyPI the same day); the advisory reached the GitHub Advisory Database on 2026-10-19. Upgrade and re-run the install so the skill uses the new binary.

## What happened

Graphify parses code locally with tree-sitter and, for documents, with the assistant's own model, then writes a graph the assistant queries instead of grepping. Its README names Claude Code, Cursor, Codex, Gemini CLI and GitHub Copilot explicitly and lists "20+" supported assistants, with `graphify install` registering the skill and `graphify install --project` writing project-scoped files such as `.claude/skills/graphify/SKILL.md`. For Claude Code it adds a hook that fires before search-style tool calls. An optional extra, `graphifyy[mcp]`, exposes it as an MCP stdio server.

**GHSA-pcc4-rvhr-2pr8**, published by the vendor on 2026-09-27 and updated 2026-10-19 when it entered the database. Affected `graphifyy` >= 0.7.2, < 0.9.70; patched 0.9.70. CWE-22 and CWE-73. The Fortran extractor's preprocessor step applied incomplete `#include` restrictions, so a crafted Fortran source file in an untrusted repository could make the tool read arbitrary host files and include their contents in the graph and output files. CVSS 4.0 6.8 (`AV:L/AC:L/AT:N/PR:N/UI:P/VC:H/VI:N/VA:N`): local vector, user interaction, high confidentiality, no integrity or availability. Reporter aeonframework. The advisory's suggested fixes are to reject includes with absolute paths or paths outside the repository root, strip `#include` before preprocessing, or run the preprocessor in a filesystem sandbox; the title's word "incomplete" says an earlier hardening existed and this closed what it missed.

The reason this matters more than a 6.8 suggests is where the output goes. The graph is built so the agent reads it. A file read into the graph is a file read into the agent's context, and from there into whatever the agent writes next: a commit, a pull request, a tool call. That is the [SneakPeek](2026-10-claude-code-desktop-sneakpeek-preview-pane-html-file-url-exfiltration-noma.md) and [Miri](2026-09-rust-miri-github-actions-cache-secrets-leak.md) shape: a tool the pipeline trusts writes what it should not into an output that is read downstream.

PyPI, read 2026-10-20: 0.9.69 on 2026-09-26, 0.9.70 on 09-27, newest 0.9.92 (2026-10-16). The README warns that other `graphify*` packages on PyPI are not affiliated; the real one is `graphifyy` with two y's.

## Am I affected?

- `pip show graphifyy`, `uv tool list` or `pipx list` on the machine that runs the agent. Affected: 0.7.2 through 0.9.69.
- The skill is installed if `.claude/skills/graphify/` exists in a project, or the assistant's global skill directory holds a graphify entry, or the Claude Code hook graphify adds is present in settings.
- The condition is indexing a repository you did not write that contains Fortran sources, or any file the Fortran extractor picks up. Clones of untrusted repositories, dependency checkouts and pull-request branches all count.
- Check graph output files already generated from untrusted repositories for content that is not from that repository (keys, dotfiles, `/etc` paths).

## If you are affected

1. `pip install -U "graphifyy>=0.9.70"` (or the `uv tool` / `pipx` upgrade) and run `graphify install` again so the skill points at the upgraded tool.
2. Search generated graph and output files for host content; if any was produced from an untrusted repository and then read by the agent, treat the files it contained as disclosed and rotate accordingly, per [credential hygiene](../prevention/credential-hygiene.md).
3. Run skills that index untrusted repositories inside the agent's sandbox, not on the host, per [agent sandboxing](../prevention/agent-sandboxing.md).

## Prevention

- [Agent sandboxing](../prevention/agent-sandboxing.md): a skill that reads a repository is code the repository can steer.
- [Package vetting checklist](../prevention/package-vetting-checklist.md): a 130k-star skill is a dependency with a security tab; read it.
- [MCP hygiene](../prevention/mcp-hygiene.md) if you run the MCP extra.

## Update 2026-12-04: the fix is bypassed, no fixed release

[CVE-2026-144587](https://cveawg.mitre.org/api/cve/CVE-2026-144587), published by VulnCheck on 2026-12-04, covers Graphify 0.9.70 through 0.9.126. It says crafted capital-F Fortran files can use `#import`, `#include_next`, line splices, comments or bare CR line endings to bypass the include stripping. The preprocessor then inlines "files like credentials into graph.json and LLM context". CVSS 4.0 6.8, local vector, user interaction. Credit: Zachariah Mithani of AploSec.

The record and [VulnCheck's page](https://www.vulncheck.com/advisories/graphify-0.9.70-through-0.9.126-local-file-read-via-fortran-cpp-preprocessing) name no fixed version. Their one reference is the extractor source at v0.9.126. PyPI's newest `graphifyy` is 0.9.126, uploaded 2026-12-03.

The upgrade step above no longer closes the flaw. As this file's suggestion, do not run Graphify over a repository you did not write if it contains Fortran sources, until a release above 0.9.126 names a fix. This file's status is now `active`.

## Update 2026-12-06: 0.9.127 is on PyPI and its notes name no fix

PyPI received `graphifyy` 0.9.127 on 2026-12-05 at 17:46 UTC. That is the first release above the range of CVE-2026-144587. The [release notes](https://github.com/Graphify-Labs/graphify/releases) for v0.9.127, read through a summarizing fetch, list extractor fixes for six languages and a documentation change that touches the security docs. They mention no CVE, no Fortran change and no security fix.

No source read says 0.9.127 contains a fix for CVE-2026-144587. The status stays `active` and the advice in the 2026-12-04 update stands.

## Update 2026-12-25: the original advisory now has a CVE id

VulnCheck published [CVE-2026-158877](https://cveawg.mitre.org/api/cve/CVE-2026-158877) on 2026-12-23 for GHSA-pcc4-rvhr-2pr8, the Fortran `#include` file read fixed in 0.9.70. Its range is before 0.9.70 and its scores are 6.8 (CVSS 4.0) and 5.5 (CVSS 3.1). Scanners keyed on CVE ids flag versions below 0.9.70 from that date.

The bypass record, CVE-2026-144587, still lists 0.9.70 through 0.9.126 and was last updated on 2026-12-04. PyPI's newest `graphifyy` is 0.9.133, uploaded 2026-12-23. No source read says a release above 0.9.126 fixes the bypass.

## Sources
- [GitHub Advisory Database — GHSA-pcc4-rvhr-2pr8: Graphify Fortran extractor: incomplete cpp #include hardening allows arbitrary host-file read/exfiltration when indexing an untrusted repo](https://github.com/advisories/GHSA-pcc4-rvhr-2pr8) — fetched 2026-10-20: package, range, patched 0.9.70, CVSS 4.0 6.8 and vector, CWE-22/CWE-73, published 2026-09-27, updated 2026-10-19, no CVE, reporter, the suggested fixes.
- [Graphify-Labs/graphify — repository README](https://github.com/Graphify-Labs/graphify) — fetched 2026-10-20: the product description, `graphifyy` package name and the unaffiliated-package warning, `graphify install` and `--project` writing `.claude/skills/graphify/SKILL.md`, the per-platform install commands, the named assistants, the Claude Code hook, the MCP extra, about 129.8k stars.
- [GitHub Advisory Database — "mcp", sorted by published date](https://github.com/advisories?query=mcp+sort%3Apublished-desc) — fetched 2026-10-20: the row dated 2026-10-19 that surfaced this advisory.
- PyPI JSON for `graphifyy` — read 2026-10-20: 0.9.69 (2026-09-26), 0.9.70 (2026-09-27), newest 0.9.92 (2026-10-16); project URLs point at `Graphify-Labs/graphify`.
- Related in this corpus: [SneakPeek](2026-10-claude-code-desktop-sneakpeek-preview-pane-html-file-url-exfiltration-noma.md), [Miri writing CI environment variables into target/](2026-09-rust-miri-github-actions-cache-secrets-leak.md), [plugin4shell](2026-09-plugin4shell-sha-pin-bypass-coding-agent-plugins.md) for the skill-as-dependency class.
- [CVE-2026-144587](https://cveawg.mitre.org/api/cve/CVE-2026-144587) and [VulnCheck's page](https://www.vulncheck.com/advisories/graphify-0.9.70-through-0.9.126-local-file-read-via-fortran-cpp-preprocessing), read 2026-12-04. PyPI upload times for `graphifyy`, read 2026-12-04.
- PyPI simple index for `graphifyy` and the [Graphify releases page](https://github.com/Graphify-Labs/graphify/releases), read 2026-12-06.
- [CVE-2026-158877](https://cveawg.mitre.org/api/cve/CVE-2026-158877), VulnCheck, 2026-12-23, and the PyPI simple index for `graphifyy`, read 2026-12-25.
