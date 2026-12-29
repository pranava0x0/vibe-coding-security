---
id: 2026-12-agent-mcp-records-december-29-multica-openclaw-gmail-mcp-godot-mcp-langroid-browser-use
title: "Ten agent and MCP records read on 2026-12-29: Multica, OpenClaw, Gmail-MCP-Server, godot-mcp, Langroid, browser-use and two more"
date_disclosed: 2026-12-29
last_updated: 2026-12-29
severity: high
status: active
ecosystems: [mcp, ai-agents, npm, pypi, openclaw, godot]
tools_affected: ["Multica through 0.19.0 (CVE-2026-161556, CVE-2026-161557)", "OpenClaw through 2026.12.23 (CVE-2026-161555, CVE-2026-161554)", "@gongrzhe/server-gmail-autoauth-mcp 1.1.10 through 1.1.11 (CVE-2026-161558)", "@coding-solo/godot-mcp through 0.1.1 (CVE-2026-161559)", "langroid 0.65.7 before 0.70.6 (CVE-2026-161362)", "browser-use through 1.0.12 (CVE-2026-160849)", "jcodemunch-mcp 1.108.94 before 1.108.566 (CVE-2026-160869)", "ccglass 0.2.0 before 1.1.3 (CVE-2026-160871)"]
tags: [cve, batch, research-cna, mcp, sandbox-escape, path-traversal, prompt-injection, no-fixed-release, fix-in-fork, 3d-tools]
---

## TL;DR

VulnCheck published ten records on 2026-12-28 and 2026-12-29 for agent and MCP tools. Seven name no fixed release that a registry carries: both Multica records, both OpenClaw records, Gmail-MCP-Server, godot-mcp and browser-use. Per [CVE-2026-161556](https://cveawg.mitre.org/api/cve/CVE-2026-161556), a workspace guest of Multica Desktop through 0.19.0 can post a comment that reads the victim's access token when the victim opens the issue. Per [CVE-2026-161555](https://cveawg.mitre.org/api/cve/CVE-2026-161555), a sandboxed OpenClaw agent can write Git hooks on the host through the OpenShell file tools. Upgrade Langroid, jcodemunch-mcp and ccglass, and restrict the rest as listed below.

## What happened

Every row is single source, the CNA record, read on 2026-12-29. No vendor advisory, issue or pull request was opened. Registry dates were read the same day.

| Product | Id | Score, 4.0 and 3.1 | Affected | Fixed release | What the record says |
|---|---|---|---|---|---|
| Multica Desktop | CVE-2026-161556 | 9.4, 9.0 | through 0.19.0 | none named. References one issue | the HTML preview of a code block in a comment runs script that can read local files, including the personal access token in `config.json` |
| Multica | CVE-2026-161557 | 8.7, 8.8 | through 0.19.0 | none named. References one pull request | a workspace member can rerun another member's issue and use the run token to invoke that member's private agents |
| OpenClaw, npm `@openclaw/openshell-sandbox` | CVE-2026-161555 | 8.6, 8.2 | through 2026.12.23 | none named. References a pull request and a commit | a sandboxed agent reaches host-only `.git` and hooks folders through the OpenShell mirror file tools |
| OpenClaw, npm `@openclaw/codex` | CVE-2026-161554 | 6.8, 5.5 | through 2026.12.23 | none named. References a pull request and a commit | a symlink in an allowed folder lets `fs/copy` read a file the Codex read policy denies |
| Gmail-MCP-Server, npm `@gongrzhe/server-gmail-autoauth-mcp` | CVE-2026-161558 | 8.7, 8.8 | 1.1.10 through 1.1.11 | none on npm. The fix references are in the fork `ArtyMcLabin/Gmail-MCP-Server` | `download_attachment` writes outside the save path when an attachment's file name holds `../` |
| godot-mcp, npm `@coding-solo/godot-mcp` | CVE-2026-161559 | 7.3, 7.0 | through 0.1.1 | none on npm. References a commit | `add_node` loads a class from an unsanitized type argument. The record says an attacker must plant a GDScript file and use prompt injection |
| Langroid, PyPI `langroid` | CVE-2026-161362 | 8.6, 8.1 | 0.65.7 before 0.70.6 | 0.70.6, PyPI 2026-11-28 | `TaskTool` enables a tool in a sub-agent that the parent registered with `use=False` and `handle=False` |
| browser-use, PyPI `browser-use` | CVE-2026-160849 | 5.3, 4.3 | through 1.0.12 | none on PyPI. References a commit | a wildcard in `allowed_domains` matches across domain labels, so a look-alike host passes the allowlist |
| jcodemunch-mcp, PyPI | CVE-2026-160869 | 1.0, 2.2 | 1.108.94 before 1.108.566 | 1.108.566, PyPI 2026-12-26 | a local race in `index_dependency` can copy a file from outside the package folder into the index |
| ccglass, npm | CVE-2026-160871 | 2.3, 5.0 | 0.2.0 before 1.1.3 | 1.1.3, npm 2026-12-28 | a web page or MCP tool caller reads JSON files outside the log folder through the localhost dashboard, and overwrites them from 0.4.0 |

Registry state for the rows with no fixed release:

- npm `openclaw`, `@openclaw/codex` and `@openclaw/openshell-sandbox`: `latest` is 2026.12.23, published 2026-12-29. `beta` is 2026.12.24-beta.3, published 2026-12-28. No source read says the beta contains either change.
- npm `@gongrzhe/server-gmail-autoauth-mcp`: newest is 1.1.11, published 2025-08-06.
- npm `@coding-solo/godot-mcp`: the only version is 0.1.1, published 2026-02-03.
- PyPI `browser-use`: newest is 1.0.12, uploaded 2026-12-08.
- Multica: the record's package reference is the GitHub repository. No registry was queried.

The Langroid record was published a month after its fix reached PyPI. PyPI's newest Langroid was 0.71.12 on 2026-12-28.

This file's `severity` is `high`. The 9.4 for Multica Desktop needs a workspace guest account and a victim who opens the issue.

## Am I affected?

```bash
npm ls -g openclaw @openclaw/codex @openclaw/openshell-sandbox @gongrzhe/server-gmail-autoauth-mcp @coding-solo/godot-mcp ccglass 2>/dev/null
pip show langroid browser-use jcodemunch-mcp 2>/dev/null | grep -E '^(Name|Version)'
```

- Multica or Multica Desktop 0.19.0 or earlier, in a workspace with members or guests you do not fully trust.
- OpenClaw 2026.12.23 or earlier with the OpenShell sandbox or the Codex extension.
- `@gongrzhe/server-gmail-autoauth-mcp` 1.1.10 or 1.1.11 with an agent that downloads attachments.
- `@coding-solo/godot-mcp` 0.1.1 on a project that holds files you did not write.
- `langroid` 0.65.7 through 0.70.5 with `TaskTool` enabled.
- `browser-use` 1.0.12 or earlier with a wildcard in `allowed_domains` or `prohibited_domains`.

## If you are affected

1. Langroid: upgrade to 0.70.6 or later. jcodemunch-mcp: 1.108.566 or later. ccglass: 1.1.3.
2. Multica: no fixed release is named. Limit the workspace to people you trust, and do not open issues from guests in the desktop app. If a guest could have posted to an issue you opened, replace your personal access token.
3. OpenClaw: no fixed release is named. Do not treat the OpenShell sandbox as a boundary for untrusted input. Check `.git/config` and `.git/hooks` in workspaces a sandboxed agent used.
4. Gmail-MCP-Server: remove the `download_attachment` tool from the agent's allowed tools, or remove the server. The npm package has had no release since 2025-08-06.
5. godot-mcp: use it only on projects whose files you wrote.
6. browser-use: list exact host names in `allowed_domains` in place of wildcards.

## Prevention

- Treat an agent's domain allowlist and sandbox as one layer. See [agent sandboxing](../prevention/agent-sandboxing.md).
- Review an MCP server's file-writing tools before allowing them without a prompt. See [MCP hygiene](../prevention/mcp-hygiene.md).

## Sources

- CVE Services records, VulnCheck, read 2026-12-29: [CVE-2026-161556](https://cveawg.mitre.org/api/cve/CVE-2026-161556), [CVE-2026-161557](https://cveawg.mitre.org/api/cve/CVE-2026-161557), [CVE-2026-161555](https://cveawg.mitre.org/api/cve/CVE-2026-161555), [CVE-2026-161554](https://cveawg.mitre.org/api/cve/CVE-2026-161554), [CVE-2026-161558](https://cveawg.mitre.org/api/cve/CVE-2026-161558), [CVE-2026-161559](https://cveawg.mitre.org/api/cve/CVE-2026-161559), [CVE-2026-161362](https://cveawg.mitre.org/api/cve/CVE-2026-161362), [CVE-2026-160849](https://cveawg.mitre.org/api/cve/CVE-2026-160849), [CVE-2026-160869](https://cveawg.mitre.org/api/cve/CVE-2026-160869), [CVE-2026-160871](https://cveawg.mitre.org/api/cve/CVE-2026-160871).
- npm registry `time` and `dist-tags`, and the PyPI simple index, read 2026-12-29.
- The vendor advisories the Langroid, jcodemunch-mcp and ccglass records reference were not opened.
