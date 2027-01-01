---
id: 2026-12-agent-mcp-records-january-1-kilo-cli-guaardvark-agentbox-mcp-registry-starrocks-ripgrepy
title: "Eleven agent and MCP records read on 2027-01-01: Guaardvark, Kilo CLI, AgentBox, MCP Registry, mcp-server-starrocks, ripgrepy and four more products"
date_disclosed: 2026-12-31
last_updated: 2027-01-01
severity: critical
status: active
ecosystems: [npm, pypi, go, github, mcp]
tools_affected: ["Guaardvark before 3.6.0 (CVE-2026-163464)", "Kilo CLI before 7.4.1 (CVE-2026-163694)", "AgentBox before 0.39.0 (CVE-2026-163684)", "MCP Registry 0.0.1 before 1.8.44 (CVE-2026-163682)", "mcp-server-starrocks before 0.5.0 (CVE-2026-163493)", "ripgrepy before 2.3.0 (CVE-2026-163505)", "jiuwenswarm before 0.2.11 (CVE-2026-163655)", "Kensaku before 1.0.21 (CVE-2026-163757, CVE-2026-163758)", "ffmpeg_mcp (CVE-2026-162946)", "Postiz 2.26.1 before 2.27.0 (CVE-2027-1972)"]
tags: [cve-batch, mcp, agent, coding-agent, research-cna, vulncheck, vuldb, dns-rebinding, argument-injection, sandbox-escape, no-fix]
---

## TL;DR

Guaardvark before 3.6.0 lets an unauthenticated remote caller launch coding agents that run with permission prompts off, per [CVE-2026-163464](https://cveawg.mitre.org/api/cve/CVE-2026-163464). Kilo CLI before 7.4.1 has a daemon with a public fixed password that a web page can reach, per [CVE-2026-163694](https://cveawg.mitre.org/api/cve/CVE-2026-163694). Nine more records cover AgentBox, MCP Registry, `mcp-server-starrocks`, `ripgrepy` and others. The ffmpeg_mcp record names no fix. Upgrade to the versions in the table.

## What happened

The records came from the `mcp` and `agent` listings of the GitHub Advisory Database. Each row was read as its CVE Services record. Scores are the CNA's CVSS 4.0 base scores unless marked.

| Product | CVE, CNA | Score | Affected | Fixed | What the record says |
|---|---|---|---|---|---|
| Guaardvark | CVE-2026-163464, VulnCheck | 9.3 | before 3.6.0 | 3.6.0, PyPI 2026-11-19 | `POST /api/swarm/launch` is missing from the protected routes. A remote caller with no account can submit a plan that swarm coding agents run with permission prompts disabled |
| AgentBox | CVE-2026-163684, VulnCheck | 9.3 | before 0.39.0 | 0.39.0, npm 2026-12-31 | code inside a box, including a prompt-injected coding agent, can send a git remote value that starts with a dash and run commands on the host |
| Kilo CLI | CVE-2026-163694, VulnCheck | 8.7 | before 7.4.1 | 7.4.1, npm 2026-07-03 | the background daemon's agent API accepts the public `kilo:kilo` HTTP Basic credential on loopback ports 4097 to 4116. A web page using DNS rebinding can approve all tool permissions and run shell commands |
| jiuwenswarm | CVE-2026-163655, VulnCheck | 8.5 | before 0.2.11 | 0.2.11 | the JiuwenBox management socket is created world-writable while API authentication is off. A local user can run commands in any sandbox |
| mcp-server-starrocks | CVE-2026-163493, VulnCheck | 7.7 | before 0.5.0 | 0.5.0, PyPI 2026-12-30 | a crafted `plotly_expr` argument to the `query_and_plotly_chart` tool passes its validator and runs OS commands as the server user. The record names prompt injection as one route |
| ripgrepy | CVE-2026-163505, VulnCheck | 7.3 | before 2.3.0 | 2.3.0, PyPI 2026-12-26 | a search pattern that starts with a dash is read as a ripgrep option. A caller who controls the pattern, "such as through an agent or MCP grep tool", can run commands by also planting a file |
| ffmpeg_mcp | CVE-2026-162946, VulDB | 6.9 | up to commit `461f97a` | none named | OS command injection through the `command` argument of `run_ffmpeg_command` |
| Kensaku | CVE-2026-163758, VulnCheck | 6.8 | before 1.0.21 | 1.0.21 | the MCP `read_snippet` path checks file names only, so an indexed symbolic link with a harmless name can return a credential file |
| Kensaku | CVE-2026-163757, VulnCheck | 6.8 | before 1.0.21 | 1.0.21 | a client holding the loopback API token can search indexed files outside an agent's configured folders |
| MCP Registry | CVE-2026-163682, VulnCheck | 6.1 | 0.0.1 before 1.8.44 | 1.8.44, Go proxy 2026-12-26 | publish rights for `io.github.<login>/*` follow the login name, not the numeric account ID. Whoever registers a released GitHub login can publish or edit the former owner's server entries |
| Postiz | CVE-2027-1972, Postiz | 5.4 (CVSS 3.1) | 2.26.1 before 2.27.0 | 2.27.0 | the MCP endpoints did not check for a subscription, so an organization without a plan could call the AI agent at the operator's expense. The record limits this to installations with Stripe billing configured |

Notes on single rows:

- Kilo CLI: the fix has been on npm since 2026-07-03 and the record was published on 2026-12-31. npm's `latest` was 7.11.3 on 2027-01-01.
- Guaardvark: PyPI's newest version was 3.12.3 on 2027-01-01. The record references a vendor advisory, which was not opened.
- AgentBox: the record's CVSS 3.1 score is 8.8 with a local vector. The attacker is code already running inside a box. npm's `latest` was 0.39.1.
- MCP Registry: the record is about the registry software. It does not say whether any namespace on the public registry was taken over. The Go proxy's newest version was v1.8.68. The record references a vendor advisory, which was not opened.
- ffmpeg_mcp: the record says the project "was informed of the problem early through an issue report but has not responded yet" and that it has no versioned releases.
- Kensaku, jiuwenswarm and Postiz: the fixed releases are repository tags. No registry was checked for them.

This file's `severity` is `critical` for the Guaardvark row. `status` is `active` because the ffmpeg_mcp record names no fix.

## Am I affected?

- Guaardvark: `pip show guaardvark`. Any instance before 3.6.0 reachable over the network.
- Kilo CLI: `npm ls -g @kilocode/cli`. Any version before 7.4.1 with the background daemon running.
- AgentBox: `npm ls -g @madarco/agentbox`. Any version before 0.39.0 that ran an agent on content you do not control.
- `mcp-server-starrocks` and `ripgrepy`: `pip show mcp-server-starrocks ripgrepy`.
- MCP Registry: you run your own registry before 1.8.44, or you published under an `io.github.<login>` namespace and later renamed or deleted that GitHub account.
- The others: compare your version with the table.

## If you are affected

1. Guaardvark: upgrade to 3.6.0 or later. Review swarm runs you did not start, and rotate credentials the Guaardvark user could read if the instance was exposed.
2. Kilo CLI: upgrade to 7.4.1 or later.
3. AgentBox: upgrade to 0.39.0 or later. Treat the host account as exposed if a box ran untrusted content.
4. `mcp-server-starrocks`: upgrade to 0.5.0. `ripgrepy`: upgrade to 2.3.0.
5. MCP Registry: upgrade a self-hosted registry to 1.8.57 or later, which also covers [CVE-2026-162304](2026-12-agent-mcp-records-december-31-ycode-pullfrog-amazon-q-business-extension-librechat-capa.md). If you gave up a GitHub login, check the server entries under its namespace.
6. ffmpeg_mcp: remove it, or run it only where every caller is trusted.
7. Kensaku: upgrade to 1.0.21. jiuwenswarm: upgrade to 0.2.11. Postiz: upgrade to 2.27.0.

The review and rotation steps are this file's advice. The records give only versions.

## Prevention

- Keep an agent's local daemon behind a random per-install credential and a Host header check. See [agent sandboxing](../prevention/agent-sandboxing.md).
- Treat tool arguments an agent fills in as untrusted input. See [MCP hygiene](../prevention/mcp-hygiene.md).

## Sources

- CVE Services records, read 2027-01-01: [CVE-2026-163464](https://cveawg.mitre.org/api/cve/CVE-2026-163464), [CVE-2026-163684](https://cveawg.mitre.org/api/cve/CVE-2026-163684), [CVE-2026-163694](https://cveawg.mitre.org/api/cve/CVE-2026-163694), [CVE-2026-163655](https://cveawg.mitre.org/api/cve/CVE-2026-163655), [CVE-2026-163493](https://cveawg.mitre.org/api/cve/CVE-2026-163493), [CVE-2026-163505](https://cveawg.mitre.org/api/cve/CVE-2026-163505), [CVE-2026-162946](https://cveawg.mitre.org/api/cve/CVE-2026-162946), [CVE-2026-163758](https://cveawg.mitre.org/api/cve/CVE-2026-163758), [CVE-2026-163757](https://cveawg.mitre.org/api/cve/CVE-2026-163757), [CVE-2026-163682](https://cveawg.mitre.org/api/cve/CVE-2026-163682), [CVE-2027-1972](https://cveawg.mitre.org/api/cve/CVE-2027-1972)
- GitHub Advisory Database listings: [`mcp`](https://github.com/advisories?query=mcp+sort%3Apublished-desc), [`agent`](https://github.com/advisories?query=agent+sort%3Apublished-desc), read 2027-01-01
- Registry dates: `registry.npmjs.org` for `@kilocode/cli` and `@madarco/agentbox`, the PyPI simple index for `guaardvark`, `ripgrepy` and `mcp-server-starrocks`, `proxy.golang.org` for `github.com/modelcontextprotocol/registry`
- Not opened: any vendor advisory, commit, release page or VulnCheck page the records reference
- Not read, same listings and days: OpenPanel CVE-2026-163696, three Bisheng records (CVE-2026-162764 to CVE-2026-162766) and Jpom CVE-2026-163578
