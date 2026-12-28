---
id: 2026-12-mcp-server-advisories-november-30-december-1-jupyter-fix-bypass-codebase-memory-ssh-manager-claw-code
title: "MCP server CVEs, 2026-11-30 to 12-01: Jupyter MCP fix bypass (CVE-2026-137189), codebase-memory-mcp, mcp-ssh-manager, claw-code and four more"
date_disclosed: 2026-11-30
last_updated: 2026-12-28
severity: high
status: patched
ecosystems: [mcp, npm, pypi, ai-agents]
tools_affected: ["jupyter-mcp-server before 2.1.3", "codebase-memory-mcp before 0.10.0", "mcp-ssh-manager before 3.8.5", "@imrrd/powershell-mcp before 0.5.3", "powershell-mcp 0.3.2 and earlier (no fixed release under this name)", "@pinepaper.studio/mcp-server 1.6.13 to before 1.6.22", "@zereight/mcp-gitlab 2.2.5 to before 2.3.7", "strands-agents-tools before 0.8.8", "claw-code 0.1.11 to 0.1.16 (no fix named)"]
tags: [mcp, cve-batch, jupyter, incomplete-fix, command-injection, ssrf, credential-exposure, project-config-execution, untrusted-repository, patched]
---

## TL;DR
Thirteen CVE records for eight MCP servers and agent tools appeared on 2026-11-30 and 2026-12-01, twelve on the advisory database listings and one in an AWS bulletin. The lead is [CVE-2026-137189](https://cveawg.mitre.org/api/cve/CVE-2026-137189): a forged `Host` header passes the check that fixed two earlier Jupyter MCP Server flaws, and 2.1.3 fixes it. A later record, CVE-2026-160650, covers 0.22.1 before 2.2.6, so upgrade to 2.2.6 or later. Seven products have fixed releases, dated 2026-07-08 to 2026-10-23 on the registries. [CVE-2026-128115](https://cveawg.mitre.org/api/cve/CVE-2026-128115) in claw-code names no fix.

## What happened

Counted in code from the saved records: 13 records, eight products. Fix dates are registry publish times read on 2026-12-01.

| Product | Id | Label or score | Affected | Fixed, registry date | What it is |
|---|---|---|---|---|---|
| Jupyter MCP Server (PyPI `jupyter-mcp-server`) | [CVE-2026-137189](https://api.osv.dev/v1/vulns/GHSA-f8rf-rcrx-h6r9) | Critical, 9.3 GitHub CNA | before 2.1.3 | 2.1.3, 2026-09-01 | the management routes trust the `Host` header. In `--insecure-mcp-noauth` mode a remote caller can replace the Jupyter backend configuration |
| codebase-memory-mcp (npm and PyPI) | [CVE-2026-114495](https://api.osv.dev/v1/vulns/GHSA-8xwq-xv2x-853r) | High | before 0.9.0 | 0.9.0, npm 2026-07-08 | heap overflow on artifact import |
| codebase-memory-mcp | [CVE-2026-114494](https://api.osv.dev/v1/vulns/GHSA-vpgh-g3jg-ggx9) | High | before 0.9.0 | 0.9.0 | stack out-of-bounds write in `query_graph` |
| codebase-memory-mcp | [CVE-2026-114496](https://api.osv.dev/v1/vulns/GHSA-2vj2-hwgx-6f23) | Moderate | before 0.9.0 | 0.9.0 | git option injection through `base_branch` writes a file outside the project |
| codebase-memory-mcp | [CVE-2026-114497](https://api.osv.dev/v1/vulns/GHSA-r2qv-x3rg-p49m) | Moderate | npm before 0.9.1-rc.1, PyPI before 0.10.0 | 0.10.0, npm 2026-08-10 | on Windows with the optional UI enabled, a route can terminate processes the server's user is permitted to end |
| codebase-memory-mcp | [CVE-2026-114499](https://api.osv.dev/v1/vulns/GHSA-cjhf-76h2-4hwg) | Moderate | before 0.10.0 | 0.10.0 | a repository's `.gitignore` can stall the indexer |
| mcp-ssh-manager (npm) | [CVE-2026-129995](https://api.osv.dev/v1/vulns/GHSA-qwwm-vrm9-4mw8) | High | before 3.8.5 | 3.8.5, 2026-08-28 | `ssh_backup_*` tool arguments reach the remote shell unescaped |
| mcp-ssh-manager | [CVE-2026-77383](https://api.osv.dev/v1/vulns/GHSA-4jx9-2fwj-pg4j) | High | before 3.6.7 | 3.6.7, 2026-07-11 | the same in the `ssh_db_*` helpers |
| PowerShell MCP (npm `@imrrd/powershell-mcp`) | [CVE-2026-137184](https://api.osv.dev/v1/vulns/GHSA-mf4q-589h-8gwx) | High | before 0.5.3 | 0.5.3, 2026-09-02 | `winrm_exec` put the WinRM password on the PowerShell command line |
| PinePaper MCP (npm `@pinepaper.studio/mcp-server`) | [CVE-2026-137188](https://api.osv.dev/v1/vulns/GHSA-r32g-3hfv-h4jj) | Moderate | 1.6.13 to before 1.6.22 | 1.6.22, 2026-10-19 | server-side request forgery in URL fetching |
| GitLab MCP (npm `@zereight/mcp-gitlab`) | [CVE-2026-137187](https://api.osv.dev/v1/vulns/GHSA-5xhm-p3jx-2fmc) | Moderate | 2.2.5 to before 2.3.7 | 2.3.7, 2026-10-23 | `gitlab_api_request` skips the project allowlist for paths with no parseable project id |
| Strands Agents Tools (PyPI `strands-agents-tools`) | [CVE-2026-137930](https://cveawg.mitre.org/api/cve/CVE-2026-137930) | 6.5 and 5.9, Amazon CNA | before 0.8.8 | 0.8.8, 2026-09-04 | `http_request` forwarded an API key in `X-API-Key` when an allowlisted host redirected to another host |
| claw-code | [CVE-2026-128115](https://cveawg.mitre.org/api/cve/CVE-2026-128115) | 8.4, Fluid Attacks CNA | 0.1.11 through 0.1.16 | none named | starts stdio MCP servers defined in a project's configuration files at startup, with no workspace-trust decision |

Details that change what you do:

- Jupyter MCP Server. The bypassed fix is the one for CVE-2026-77359 and CVE-2026-77318, tracked in [the November 19 to 20 batch](2026-11-mcp-server-advisories-november-19-20-jupyter-todoist-k8s-sqlite-obsidian-codewhale-fixed-earlier.md). That file gives 1.0.3 as the fixed version. Versions 1.0.3 to 2.1.2 carry the bypass. The CVE record says the server binds to all network interfaces by default. In `--mcp-token` mode the state-changing routes still need the token.
- PowerShell MCP. The advisory also lists the unscoped npm name `powershell-mcp` as affected through 0.3.2. That name stops at 0.3.2 and its registry notice says the package moved to `@imrrd/powershell-mcp`. Exploitation needs explicit WinRM credentials and visibility of process command lines or logs on the host.
- Strands Agents Tools. [AWS bulletin 2026-204](https://aws.amazon.com/security/security-bulletins/rss/2026-204-aws/) says the package was deprecated in 0.9.0 and "will not receive further updates". AWS says to move to the `http_request` tool in the Strands Agents SDK and to rotate keys configured through `HTTP_REQUEST_TOKEN_CONFIG` on earlier versions.
- claw-code. The record names no fixed version. Its references are the Fluid Attacks advisory and two source files. Neither was opened for this file.

- codebase-memory-mcp. The advisory for CVE-2026-114497 says the recommended upgrade for every distribution is 0.12.1.

Not in the table: rows of 2026-11-30 and 2026-12-01 on the `mcp`, `agent` and `claude` listings for mcp-use, Kimi Code, agent-zero, claude-devtools, claude-code-templates, agentdock and a JPMorgan documentation-search server, all rated Low or Moderate. One unreviewed High row, CVE-2026-93329, was not opened.

## Am I affected?

```bash
pip show jupyter-mcp-server strands-agents-tools codebase-memory-mcp 2>/dev/null | grep -E '^(Name|Version)'
npm ls -g codebase-memory-mcp mcp-ssh-manager @imrrd/powershell-mcp powershell-mcp @pinepaper.studio/mcp-server @zereight/mcp-gitlab 2>/dev/null
```

Compare each version with the table. For Jupyter MCP Server, also check whether it runs with `--insecure-mcp-noauth` and which interface it listens on.

## If you are affected

1. Upgrade to the fixed version or later. Replace `powershell-mcp` with `@imrrd/powershell-mcp`.
2. Jupyter MCP Server below 2.1.3 in no-auth mode on a reachable interface: treat the Jupyter backend settings as changed. Check them, then follow [the MCP server playbook](../playbooks/if-an-mcp-server-was-malicious.md).
3. PowerShell MCP below 0.5.3: rotate WinRM credentials that were passed to `winrm_exec`.
4. Strands Agents Tools below 0.8.8: rotate the API keys AWS names.
5. claw-code 0.1.11 to 0.1.16: do not start it inside a repository you have not read. Check the project's configuration for MCP server definitions first.

## Prevention

- Run MCP servers with authentication on and bound to loopback. See [MCP hygiene](../prevention/mcp-hygiene.md).
- Read a repository's agent and MCP configuration before starting an agent in it. See [agent sandboxing](../prevention/agent-sandboxing.md).

## Sources

- [Advisory database, `mcp` listing](https://github.com/advisories?query=mcp+sort%3Apublished-desc) and the [`agent` listing](https://github.com/advisories?query=agent+sort%3Apublished-desc): the rows and labels. Read 2026-12-01.
- OSV copies of the eleven GitHub advisories linked in the table: ranges and advisory text.
- [CVE-2026-137189](https://cveawg.mitre.org/api/cve/CVE-2026-137189), [CVE-2026-128115](https://cveawg.mitre.org/api/cve/CVE-2026-128115) and [CVE-2026-137930](https://cveawg.mitre.org/api/cve/CVE-2026-137930): CNA records and scores.
- [AWS security bulletin 2026-204](https://aws.amazon.com/security/security-bulletins/rss/2026-204-aws/): Strands Agents Tools, the deprecation and the rotation advice.
- npm and PyPI registries for each package: publish times.
- Not opened: the eleven vendor advisory pages, and the Fluid Attacks advisory for claw-code.

## Update 2026-12-28

[CVE-2026-160650](https://cveawg.mitre.org/api/cve/CVE-2026-160650), published by VulnCheck on 2026-12-28, covers `jupyter-mcp-server` 0.22.1 before 2.2.6. The `connect_to_jupyter` MCP tool lets a caller repoint the server at another Jupyter address and token. Version 2.1.3, the fix this file gives for CVE-2026-137189, is inside that range. PyPI dates 2.2.6 2026-11-17 and its newest release, 2.3.4, 2026-12-28. The vendor page GHSA-rvjm-7hvp-f868 printed patched versions "None" when read on 2026-12-28. See [the 2026-12-28 batch](2026-12-agent-mcp-records-december-28-vibe-kanban-opencoop-ecc-jupyter-mcp-aegra-agent-orchestrator.md).
