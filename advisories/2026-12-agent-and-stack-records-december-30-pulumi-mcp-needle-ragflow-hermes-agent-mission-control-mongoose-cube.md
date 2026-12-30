---
id: 2026-12-agent-and-stack-records-december-30-pulumi-mcp-needle-ragflow-hermes-agent-mission-control-mongoose-cube
title: "Agent and stack records read on 2026-12-30: Pulumi MCP Server, Needle, RAGFlow, Hermes Agent, Mission Control, Mongoose, Cube and more"
date_disclosed: 2026-12-30
last_updated: 2026-12-30
severity: high
status: active
ecosystems: [mcp, ai-agents, npm, pypi, go]
tools_affected: ["@pulumi/mcp-server 0.1.6 before 0.3.0 (CVE-2026-82515) and before 0.3.0 (CVE-2026-82516)", "needle 3.1.0 before 3.5.3 and 4.0.0 before 4.0.1 (CVE-2026-162148)", "RAGFlow 0.26.2 before 0.27.3 and 1.0.0-rc1 before 1.0.0-rc3 (CVE-2026-162161)", "Hermes Agent before 1.0.1 with private URLs allowed (CVE-2026-162417)", "Mission Control before 3.0.0 (CVE-2026-162428)", "Magpie 0.1.4629 before 0.1.7844 (CVE-2026-162057)", "Coder 2.37.0 through 2.37.15 (CVE-2026-162053)", "Skyphone before 0.3.5 (CVE-2026-161875)", "MCP Registry before 1.8.57 (CVE-2026-162304)", "Passenger 0.5.0 before 0.5.12 (CVE-2026-162452)", "RedAmon 2.1.0 before 8.2.1 (CVE-2026-162457)", "Cloudpods through 4.1.0-rc.4 (CVE-2026-162302)", "SQLBot 1.10.0 through 1.10.4 (CVE-2026-161588)", "llm-d-router 0.4.0 through 1.1.0 (CVE-2026-162006)", "mongoose before 6.13.15, 7.8.17, 8.24.14 and 9.13.5 (CVE-2026-162116)", "@cubejs-backend Athena, Pinot, Dremio and JDBC drivers before 1.4.4, 1.6.70 and 1.7.12 (CVE-2026-161196, CVE-2026-161198)", "minimatch 11.0.0 before 11.0.25 (CVE-2026-162207)"]
tags: [cve, batch, research-cna, mcp, missing-authentication, ssrf, cloud-metadata, tls, sql-injection, no-fixed-release, registry-lacks-fix]
---

## TL;DR

Twenty CVE records for agent tools, MCP servers and stack libraries were read on 2026-12-30. Per [CVE-2026-82515](https://cveawg.mitre.org/api/cve/CVE-2026-82515), the HTTP transport of `@pulumi/mcp-server` 0.1.6 before 0.3.0 takes no credential and lets a remote caller run a provider of their choosing. Per [CVE-2026-162161](https://cveawg.mitre.org/api/cve/CVE-2026-162161), any logged-in RAGFlow user can change system settings and run commands as root in the API container. Upgrade the packages in the table. Cloudpods, SQLBot and llm-d-router have no fixed release named, and PyPI has no fixed Hermes Agent.

## What happened

Each row is the CNA record, read on 2026-12-30. Vendor advisories, commits and release pages the records reference were not opened. Registry dates were read the same day.

| Product | Id, CNA | Score | Affected | Fixed release | What the record says |
|---|---|---|---|---|---|
| Pulumi MCP Server, npm `@pulumi/mcp-server` | CVE-2026-82515, VulnCheck | 9.3 (4.0), 9.8 (3.1) | 0.1.6 before 0.3.0 | 0.3.0, npm 2026-12-22 | the HTTP transport "binds to all interfaces by default and mints MCP sessions without any credential". A registry tool then fetches and runs a provider the caller names |
| Pulumi MCP Server | CVE-2026-82516, VulnCheck | 6.9, 6.5 | before 0.3.0 | 0.3.0 | the `provider` value is passed to the `pulumi` CLI with no `--` separator, so a caller can inject one CLI flag |
| Needle, npm `needle` | CVE-2026-162148, VulnCheck | 9.1, 7.4 | 3.1.0 before 3.5.3, 4.0.0 before 4.0.1 | 3.5.3 and 4.0.1, npm 2026-12-28 | request TLS options are saved onto an agent the caller supplies. After one request disables `rejectUnauthorized`, later hosts on that agent are not verified |
| RAGFlow | CVE-2026-162161, VulnCheck | 8.7, 8.8 | 0.26.2 before 0.27.3, 1.0.0-rc1 before 1.0.0-rc3 | 0.27.3 and 1.0.0-rc3, per the record | any authenticated user can read and change system-wide settings, read secrets such as `mail.password`, and make CodeExec agent nodes run commands as root in the API container |
| Hermes Agent | CVE-2026-162417, JFrog | 7.7 (3.1) | before 1.0.1, "including 0.18.2" | 1.0.1, per the record. PyPI's newest is 0.19.0 | the URL filter misses NAT64 and 6to4 forms of the cloud metadata address when private URLs are allowed. "Default installations, which disallow private URLs, are not affected" |
| Mission Control | CVE-2026-162428, VulnCheck | 8.5, 6.5 | before 3.0.0 | 3.0.0, per the record | an agent-scoped key is treated as the global operator. It can fetch the gateway bearer token and overwrite other agents' execution allowlists |
| Magpie | CVE-2026-162057, VulnCheck | 7.1, 7.1 | 0.1.4629 before 0.1.7844 | 0.1.7844, Go proxy 2026-12-27 | a restricted gateway key runs Library skills through the MCP router's `run_code` tool that `get_skill` refuses |
| Coder | CVE-2026-162053, VulnCheck | 6.9, 5.8 | 2.37.0 through 2.37.15 | no 2.37.x fix named. The record references release v2.38.0 | the MCP OAuth2 discovery address filter omits NAT64, 6to4 and Teredo prefixes. An administrator or a malicious MCP server can reach loopback, private or cloud metadata addresses |
| Skyphone | CVE-2026-161875, VulnCheck | 7.7, 7.5 | before 0.3.5 | 0.3.5, per the record | the MCP `launch_app` tool puts an app name into an `adb` shell command. Screen content or a web page can steer the agent into it |
| MCP Registry | CVE-2026-162304, VulnCheck | 5.3, 4.3 | 0.0.1 before 1.8.57 | 1.8.57, Go proxy 2026-12-29 | an authenticated publisher can exhaust memory with oversized package metadata |
| Passenger | CVE-2026-162452, VulnCheck | 5.8, 5.3 | 0.5.0 before 0.5.12 | 0.5.12, per the record | the read-only MCP database tool misparses SQLite parameter names, so an injected prompt can hide extra statements |
| RedAmon | CVE-2026-162457, VulnCheck | 6.0, 5.3 | 2.1.0 before 8.2.1 | 8.2.1, per the record | CodeFix tools follow symlinks in a processed repository and put container files, such as the process environment, into the LLM context |
| Cloudpods | CVE-2026-162302, VulnCheck | 6.0, 5.3 | through 4.1.0-rc.4 | none named. References a commit | a project user binds another user's gateway key id to an MCP agent with their own `llm_url` and receives the plaintext key |
| SQLBot | CVE-2026-161588, VulDB | 6.9, 5.3 | 1.10.0 through 1.10.4 | none named. The record names a patch commit | missing authorization in `get_model_by_ws` of the MCP API |
| llm-d-router | CVE-2026-162006, VulnCheck | 6.9, 5.3 | 0.4.0 through 1.1.0 | none named | an unauthenticated request with contradictory token limits leaves prefill cache blocks pinned |
| Mongoose, npm `mongoose` | CVE-2026-162116, GitHub. CVE-2026-159080, MITRE | 4.8 (3.1) | 6.x before 6.13.15, 7.x before 7.8.17, 8.x before 8.24.14, 9.x before 9.13.5 | those four versions, npm 2026-12-14 | an own `__proto__` key in query or aggregate options injects inherited options. This can bypass a tenant `$match` or return a field marked `select: false` |
| Cube, `@cubejs-backend/athena-driver` | CVE-2026-161196, GitHub | 7.7 (3.1) | before 1.4.4, 1.5.0 before 1.6.70, 1.7.0 before 1.7.12 | 1.4.4, 1.6.70 and 1.7.12, npm 2026-07-27 and 2026-07-28 | an authenticated user's crafted request ends a SQL literal and may bypass row-level security |
| Cube, Pinot, Dremio and JDBC drivers | CVE-2026-161198, GitHub | 7.7 (3.1) | same ranges | same versions | the same flaw in three more driver packages |
| minimatch | CVE-2026-162207, GitHub | 5.9 (3.1) | 11.0.0 before 11.0.25 | 11.0.25, npm 2026-12-25 | a crafted glob pattern takes superlinear time to compile |

Mongoose has two CVE ids for one advisory. MITRE published CVE-2026-159080 on 2026-12-23 and GitHub published CVE-2026-162116 on 2026-12-29. Both reference GHSA-5cx5-32j5-vrmm.

Registry facts that differ from a record:

- Hermes Agent: PyPI `hermes-agent` stops at 0.19.0, uploaded 2026-07-20. The record's references include release tags `v0.22.2` and a `v1.0.0` canary build. No install command for 1.0.1 is given here.
- Coder: the Go proxy dates v2.38.0 to 2026-10-01 and v2.37.15 to 2026-11-25. The record lists only the 2.37 line as affected and names no fixed 2.37.x release. The proxy's newest was v2.40.4.
- Pulumi: npm marks `@pulumi/mcp-server` 0.3.0 as deprecated with the note "Replaced by the hosted Pulumi MCP server". The version before it, 0.2.0, is from 2025-09-26.
- Cube: the fixed driver versions were on npm five months before the records.
- llm-d-router: the Go proxy's newest version is v1.1.0, the record's last affected version. A second record for it, CVE-2026-160128, is in [the 2026-12-26 file](2026-12-agent-llm-records-december-26-deeptutor-ruflo-llm-d-router-dagu-future-agi.md).

`needle` had 21,577,301 npm downloads in the week to 2026-12-29. The record's condition is a caller-supplied agent shared between requests, one of which turns certificate checks off.

This file's `severity` is `high`. The 9.3 for Pulumi applies to the HTTP transport. The record does not say whether a default install starts that transport.

## Am I affected?

```bash
npm ls @pulumi/mcp-server needle mongoose minimatch @cubejs-backend/athena-driver @cubejs-backend/pinot-driver @cubejs-backend/dremio-driver @cubejs-backend/jdbc-driver
pip show hermes-agent 2>/dev/null | grep -E '^(Name|Version)'
```

- `@pulumi/mcp-server` before 0.3.0 started with its HTTP transport.
- `needle` in the listed ranges, in code that passes its own `agent` and sets `rejectUnauthorized: false` on any request.
- RAGFlow, Mission Control, Magpie, Skyphone, Passenger or RedAmon below the fixed version in the table.
- Hermes Agent with private URLs allowed, on a cloud host that has a NAT64 or 6to4 network path.
- Coder 2.37.x with MCP servers configured.
- `mongoose` below the fixed version for your line, in code that passes request data as query or aggregate options.
- A Cube deployment on Athena, Pinot, Dremio or JDBC with driver packages below the fixed versions.

## If you are affected

1. Pulumi MCP Server: upgrade to 0.3.0, or move to the hosted server the deprecation note names. Do not expose the HTTP transport to a network.
2. Needle: upgrade to 3.5.3 on the 3.x line or 4.0.1 or later on 4.x. Do not share an agent between requests with different TLS settings.
3. RAGFlow: upgrade to 0.27.3 or 1.0.0-rc3. Then review system variables and rotate the secrets stored there, since any user could read them.
4. Mission Control: upgrade to 3.0.0 and replace the gateway bearer token.
5. Mongoose, minimatch, Cube drivers, Magpie, Skyphone, Passenger, RedAmon, MCP Registry: upgrade to the fixed version in the table.
6. Hermes Agent: keep private URLs disallowed, which is the default per the record.
7. Coder: move to a release line above 2.37. The record names no 2.37.x fix.
8. Cloudpods, SQLBot, llm-d-router: no fixed release is named. Limit who can reach the service. For Cloudpods and SQLBot, apply the referenced commit if you build from source.

## Prevention

- Bind an MCP server's HTTP transport to loopback and put authentication in front of it. See [MCP hygiene](../prevention/mcp-hygiene.md).
- Block the cloud metadata address at the network layer for hosts that run agents with URL-fetching tools. See [agent sandboxing](../prevention/agent-sandboxing.md).

## Sources

- CVE Services records, read 2026-12-30: [CVE-2026-82515](https://cveawg.mitre.org/api/cve/CVE-2026-82515), [CVE-2026-82516](https://cveawg.mitre.org/api/cve/CVE-2026-82516), [CVE-2026-162148](https://cveawg.mitre.org/api/cve/CVE-2026-162148), [CVE-2026-162161](https://cveawg.mitre.org/api/cve/CVE-2026-162161), [CVE-2026-162417](https://cveawg.mitre.org/api/cve/CVE-2026-162417), [CVE-2026-162428](https://cveawg.mitre.org/api/cve/CVE-2026-162428), [CVE-2026-162057](https://cveawg.mitre.org/api/cve/CVE-2026-162057), [CVE-2026-162053](https://cveawg.mitre.org/api/cve/CVE-2026-162053), [CVE-2026-161875](https://cveawg.mitre.org/api/cve/CVE-2026-161875), [CVE-2026-162304](https://cveawg.mitre.org/api/cve/CVE-2026-162304), [CVE-2026-162452](https://cveawg.mitre.org/api/cve/CVE-2026-162452), [CVE-2026-162457](https://cveawg.mitre.org/api/cve/CVE-2026-162457), [CVE-2026-162302](https://cveawg.mitre.org/api/cve/CVE-2026-162302), [CVE-2026-161588](https://cveawg.mitre.org/api/cve/CVE-2026-161588), [CVE-2026-162006](https://cveawg.mitre.org/api/cve/CVE-2026-162006), [CVE-2026-162116](https://cveawg.mitre.org/api/cve/CVE-2026-162116), [CVE-2026-159080](https://cveawg.mitre.org/api/cve/CVE-2026-159080), [CVE-2026-161196](https://cveawg.mitre.org/api/cve/CVE-2026-161196), [CVE-2026-161198](https://cveawg.mitre.org/api/cve/CVE-2026-161198), [CVE-2026-162207](https://cveawg.mitre.org/api/cve/CVE-2026-162207)
- GitHub Advisory Database listings, read 2026-12-30: [mcp](https://github.com/advisories?query=mcp+sort%3Apublished-desc), [agent](https://github.com/advisories?query=agent+sort%3Apublished-desc), [llm](https://github.com/advisories?query=llm+sort%3Apublished-desc), [reviewed npm](https://github.com/advisories?query=type%3Areviewed+ecosystem%3Anpm+sort%3Apublished-desc)
- Registries, read 2026-12-30: npm [@pulumi/mcp-server](https://registry.npmjs.org/@pulumi%2fmcp-server), [needle](https://registry.npmjs.org/needle), [mongoose](https://registry.npmjs.org/mongoose), [minimatch](https://registry.npmjs.org/minimatch), [@cubejs-backend/athena-driver](https://registry.npmjs.org/@cubejs-backend%2fathena-driver). PyPI [hermes-agent](https://pypi.org/simple/hermes-agent/). Go proxy version lists for `github.com/coder/coder/v2`, `github.com/yetone/magpie`, `github.com/modelcontextprotocol/registry` and `github.com/llm-d/llm-d-router`
- [npm downloads API, needle](https://api.npmjs.org/downloads/point/last-week/needle), read 2026-12-30
- Not opened: every vendor advisory, pull request, commit and release page the records reference, and the VulnCheck and VulDB pages. Only the Athena driver was queried on npm for Cube. No registry was queried for RAGFlow, Mission Control, Skyphone, Passenger, RedAmon, Cloudpods or SQLBot
