---
id: 2026-12-mcp-and-agent-records-december-9-12-frontmcp-homarr-pydantic-ai-dbhub
title: "Records read on 2026-12-12: FrontMCP token replay, Homarr MCP OAuth account takeover by link, Pydantic AI CodeMode file references, DBHub read-only bypass"
date_disclosed: 2026-12-11
last_updated: 2026-12-12
severity: high
status: active
ecosystems: [npm, pip, mcp, docker]
tools_affected: ["npm `@frontmcp/auth` and `@frontmcp/sdk` before 1.5.4", "Homarr 1.65.0 to before 2.5.0", "PyPI `pydantic-ai` and `pydantic-ai-slim` 2.68.0 through 2.79.0", "PyPI `pydantic-ai-harness` through 0.79.0", "npm `@bytebase/dbhub` 0.22.6 through 2.1.0"]
tags: [cve, mcp, mcp-server, oauth, csrf, jwt, token-replay, ssrf, agent-framework, read-only-bypass, batch]
---

## TL;DR

Four CVE records published between 2026-12-08 and 2026-12-11 cover tools in this corpus. [CVE-2026-72002](https://cveawg.mitre.org/api/cve/CVE-2026-72002) says a link can give an attacker a persistent API key for a logged-in Homarr user, fixed in 2.5.0. [CVE-2026-67532](https://cveawg.mitre.org/api/cve/CVE-2026-67532) says FrontMCP before 1.5.4, in transparent mode, accepts a token issued for another service that uses the same identity-provider keys. Pydantic AI 2.80.0 fixes a file-reference flaw in CodeMode and deferred tool results. The DBHub record names no fixed version.

## What happened

| Product | Id | CNA and score | Record date | Affected | Fixed |
|---|---|---|---|---|---|
| FrontMCP, npm `@frontmcp/auth` and `@frontmcp/sdk` | CVE-2026-67532 | GitHub, 8.1 | 2026-12-10 | before 1.5.4 | 1.5.4, on npm 2026-07-19 |
| Homarr | CVE-2026-72002 | VulnCheck, 8.7 (CVSS 4.0) | 2026-12-11 | 1.65.0 to before 2.5.0 | 2.5.0, per the record |
| Pydantic AI | CVE-2026-149781 | Pydantic, 6.8 | 2026-12-11 | `pydantic-ai` and `pydantic-ai-slim` 2.68.0 through 2.79.0, `pydantic-ai-harness` through 0.79.0 | 2.80.0 and harness 0.80.0, on PyPI 2026-12-09 |
| DBHub, npm `@bytebase/dbhub` | CVE-2026-147691 | VulnCheck, 5.3 (CVSS 4.0) | 2026-12-08 | 0.22.6 through 2.1.0 | none named |

**FrontMCP.** The record says transparent-mode verification added the token's own unverified issuer to the allowed issuers and did not check the audience. A token "issued for another service using the same identity-provider key material" could be replayed against the server. The fix reached npm in July, and the record was published in December. npm `latest` was 1.15.4 on 2026-12-12.

**Homarr.** The record says the MCP OAuth authorization endpoint issues a code "for any session cookie sent with the request, without a consent step or origin check", and that client registration is unauthenticated. An attacker who lures a logged-in user to a page can exchange the code for an API key with that user's privileges. The record references a v2.5.0 release tag, which this file did not open.

**Pydantic AI.** The record says data returned by a tool could come back as a file item that the next model request downloads or references. It says a third party who controls such data "could make the application download a URL on its local network", or make the model provider read a stored object with the application's credentials. An application is affected if the agent uses CodeMode with third-party tool data, or passes an external tool's answer through the deferred-call paths the record names. The record calls it the same class as CVE-2026-133505.

**DBHub.** The record says an MCP client limited to the read-only `execute_sql` tool can run SQLite PRAGMA setters by quoting the pragma name, and can switch the database to WAL mode for all clients. It references pull request 564 and a commit. npm published 2.1.1 on 2026-12-09 and 2.2.0 on 2026-12-10. No source read says either contains the change. An earlier DBHub file is [ZDI-26-1067](2026-11-dbhub-mcp-authentication-bypass-zdi-26-1067-cve-2026-136441-no-fix-stated.md).

## Am I affected?

```bash
npm ls @frontmcp/auth @frontmcp/sdk @bytebase/dbhub
pip show pydantic-ai pydantic-ai-slim pydantic-ai-harness
```

- FrontMCP below 1.5.4 with transparent auth mode, where another service shares the identity provider's signing keys.
- Homarr 1.65.0 to before 2.5.0. Check the version your image runs.
- Pydantic AI in the ranges above, with CodeMode or the deferred-call paths the record names.
- DBHub 0.22.6 through 2.1.0 against a SQLite database, with read-only mode as the control.

## If you are affected

1. Upgrade FrontMCP to 1.5.4 or later.
2. Upgrade Homarr to 2.5.0 or later, then review and revoke API keys you do not recognise. The review is this file's suggestion.
3. Upgrade `pydantic-ai` and `pydantic-ai-slim` to 2.80.0 or later and `pydantic-ai-harness` to 0.80.0 or later. Until then the record says to leave CodeMode off for agents "whose tools return third-party data or whose prompts include third-party content". It also says to answer deferred tool calls through a handler without a resume token.
4. For DBHub, do not rely on read-only mode alone for a SQLite database that other clients share. Give the server a copy or a database account that cannot change settings. This step is this file's suggestion.

## Prevention

- Treat an MCP server's OAuth endpoints like any other login surface. See [MCP hygiene](../prevention/mcp-hygiene.md).
- Do not use a tool's read-only flag as the only barrier in front of a shared database.

## Sources

- CVE Services records, read 2026-12-12: [CVE-2026-67532](https://cveawg.mitre.org/api/cve/CVE-2026-67532), [CVE-2026-72002](https://cveawg.mitre.org/api/cve/CVE-2026-72002), [CVE-2026-149781](https://cveawg.mitre.org/api/cve/CVE-2026-149781), [CVE-2026-147691](https://cveawg.mitre.org/api/cve/CVE-2026-147691). Each is a single source: its CNA.
- [GitHub Advisory Database `mcp` listing](https://github.com/advisories?query=mcp+sort%3Apublished-desc), read 2026-12-12. The lead.
- npm registry `time` fields for `@frontmcp/auth`, `@frontmcp/sdk` and `@bytebase/dbhub`, and PyPI upload times for `pydantic-ai-slim` and `pydantic-ai-harness`, read 2026-12-12.
- Not opened: the vendor advisory pages, the fix pull requests and the Homarr and DBHub release pages.
