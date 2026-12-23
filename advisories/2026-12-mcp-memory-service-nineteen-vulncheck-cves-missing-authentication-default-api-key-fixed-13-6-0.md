---
id: 2026-12-mcp-memory-service-nineteen-vulncheck-cves-missing-authentication-default-api-key-fixed-13-6-0
title: "mcp-memory-service: 19 CVEs on 2026-12-22, eight Critical, for missing authentication, a default API key and dashboard XSS; all fixed by 13.6.0"
date_disclosed: 2026-12-22
date_fixed: 2026-12-19
last_updated: 2026-12-23
severity: critical
status: patched
ecosystems: [pypi, mcp, agent-memory, docker]
tools_affected: ["mcp-memory-service before 13.6.0 (PyPI)", "mcp-memory-service HTTP, SSE and streamable HTTP transports bound to a non-loopback address", "deployments started from tools/docker/docker-compose.http.yml before 13.0.0"]
tags: [cve, mcp-server, agent-memory, missing-authentication, default-credentials, stored-xss, oauth, vulncheck, cve-wave]
---

## TL;DR

VulnCheck published 19 CVE records for the `mcp-memory-service` MCP server on 2026-12-22, eight of them scored 9.3. The Critical records cover HTTP and SSE transports that skip authentication and an OAuth grant that issues tokens to any registered client. They also cover a documented default API key in a compose file and stored XSS in the dashboard. The highest fixed version across the records is 13.6.0, [on PyPI since 2026-12-19](https://pypi.org/simple/mcp-memory-service/). Upgrade to 13.6.0 or later, and replace the API key if you started from the HTTP compose file. Records start at [CVE-2026-157275](https://cveawg.mitre.org/api/cve/CVE-2026-157275).

## What happened

The records were read from CVE Services on 2026-12-23. All 19 name vendor `doobidoo` and package `pkg:pypi/mcp-memory-service`, and all were published on 2026-12-22. CVE-2026-157283 also names `mcp-memory-service-lite` before 13.6.0. Scores are VulnCheck's CVSS 4.0 base scores. By VulnCheck's rating, 8 are Critical, 6 High and 5 Medium.

| CVE | Score | Affected | Flaw, per the record title |
|---|---|---|---|
| CVE-2026-157275 | 9.3 | 10.20.0 to before 11.8.2 | Authorization Bypass via OAuth client_credentials Grant |
| CVE-2026-157276 | 9.3 | before 11.11.0 | Missing Authentication via SSE Transport /sse and /messages/ |
| CVE-2026-157277 | 9.3 | before 11.11.0 | Missing Authentication via client_credentials Grant |
| CVE-2026-157278 | 9.3 | 5.0.4 to before 13.0.0 | Default API Key via docker-compose.http.yml |
| CVE-2026-157279 | 9.3 | before 11.15.0 | Missing Authentication via Streamable HTTP Entry Point |
| CVE-2026-157280 | 9.3 | 7.2.1 to before 12.1.0 | Stored XSS via Memory Tags in Dashboard |
| CVE-2026-157281 | 9.3 | 8.5.7 to before 12.1.1 | Stored XSS via Dashboard Memory Tags |
| CVE-2026-157283 | 9.3 | before 13.6.0 | Stored XSS via Dashboard Document Page Labels |
| CVE-2026-157282 | 8.7 | before 12.10.0 | OAuth Consent Bypass via Unidentified Client |
| CVE-2026-157289 | 8.7 | before 12.6.0 | CSRF via Streamable HTTP and SSE Transports |
| CVE-2026-157291 | 7.7 | before 13.2.1 | Origin Validation Error via Non-127.0.0.1 Loopback Bind |
| CVE-2026-157284 | 7.1 | before 11.11.0 | Arbitrary File Read via Streamable HTTP Transport |
| CVE-2026-157286 | 7.1 | 10.20.0 to before 12.0.1 | Missing Authorization via SSE and Streamable HTTP |
| CVE-2026-157290 | 7.1 | 12.4.0 to before 12.9.0 | Missing Authorization via prompts/get Handler |
| CVE-2026-157285 | 6.9 | 8.24.0 to before 11.14.0 | Missing Authentication via GET /mcp/health |
| CVE-2026-157287 | 5.3 | 11.8.0 to before 12.1.1 | Missing Authorization via memory_graph extract_entities |
| CVE-2026-157288 | 5.3 | before 12.3.0 | Incorrect Authorization via get_bootstrap_profile |
| CVE-2026-157292 | 5.3 | 10.6.0 to before 12.9.0 | Information Disclosure via /api/server/status |
| CVE-2026-157293 | 5.1 | before 13.2.1 | HTML Injection via memory_type Metadata Update |

15 of the 19 records are fixed in a release older than 13.0.0. PyPI dates 13.0.0 2026-11-20, 13.2.1 2026-12-03 and 13.6.0 2026-12-19. The newest release when read was 14.0.0.

Conditions the Critical records state:

- CVE-2026-157276 and CVE-2026-157279 apply when the SSE or streamable HTTP transport is bound to a non-loopback address through `MCP_SSE_HOST` or `MCP_HTTP_HOST`.
- CVE-2026-157275 and CVE-2026-157277 use the OAuth `client_credentials` grant after registering a client. The record for CVE-2026-157277 says registration is open when `MCP_DCR_REGISTRATION_KEY` is unset.
- CVE-2026-157278 applies to deployments from `tools/docker/docker-compose.http.yml`, which set `MCP_API_KEY` to a documented placeholder, with the HTTP API on port 8000.
- CVE-2026-157280, CVE-2026-157281 and CVE-2026-157283 need write access to the memory store. The script runs when a user opens the affected dashboard view.

Each record references a vendor advisory on `github.com/doobidoo/mcp-memory-service`, a fix commit and a release tag. The vendor advisory pages were not opened, so their dates and severity labels are not in this file. The descriptions above are VulnCheck's.

No source read reports exploitation. The CISA enrichment on seven of the 19 records marks exploitation as "poc".

## Am I affected?

- `pip show mcp-memory-service` prints a version below 13.6.0.
- You run the HTTP, SSE or streamable HTTP transport on an address other machines can reach.
- You started from the HTTP compose file before 13.0.0 and never changed `MCP_API_KEY`.
- You use the web dashboard and other people or agents can write memories.

## If you are affected

1. Upgrade to 13.6.0 or later.
2. Set a new `MCP_API_KEY` if yours came from the compose file.
3. Bind the HTTP transports to loopback unless you need remote access, and put remote access behind authentication.
4. If the server was reachable from a network without authentication, treat stored memories as read. Rotate any secret an agent wrote into memory. See [if an MCP server was malicious](../playbooks/if-an-mcp-server-was-malicious.md) for the rotation order.

## Prevention

- Keep secrets out of agent memory.
- Run MCP servers on stdio or loopback by default. See [MCP hygiene](../prevention/mcp-hygiene.md).

## Sources

- CVE Services records CVE-2026-157275 through CVE-2026-157293 that name `mcp-memory-service`, VulnCheck CNA, published 2026-12-22, read 2026-12-23. First record: [CVE-2026-157275](https://cveawg.mitre.org/api/cve/CVE-2026-157275). The 19 ids are in the table.
- [PyPI simple index for mcp-memory-service](https://pypi.org/simple/mcp-memory-service/), read 2026-12-23 for upload dates.
- [GitHub Advisory Database, `mcp` listing](https://github.com/advisories?query=mcp+sort%3Apublished-desc), read 2026-12-23. Its first page showed these rows.
- The vendor advisory pages and the VulnCheck advisory pages were not opened.
