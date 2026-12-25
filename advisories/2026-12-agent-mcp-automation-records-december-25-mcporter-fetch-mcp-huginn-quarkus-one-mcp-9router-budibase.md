---
id: 2026-12-agent-mcp-automation-records-december-25-mcporter-fetch-mcp-huginn-quarkus-one-mcp-9router-budibase
title: "Ten agent, MCP and automation records read on 2026-12-25: mcporter and fetch-mcp fixed, Huginn 2026.12.25, one-mcp and Budibase without a named fixed release"
date_disclosed: 2026-12-24
last_updated: 2026-12-25
severity: high
status: active
ecosystems: [npm, mcp, ruby, java, quarkus, go, docker]
tools_affected: ["mcporter (npm) 0.11.0 to before 0.20.1, `serve --http` (CVE-2026-159434)", "@yawlabs/fetch-mcp (npm) 0.3.0 to before 0.7.1 (CVE-2026-159632)", "Huginn before 2026.12.25 (CVE-2026-159644 to CVE-2026-159647)", "quarkus-mcp-server-http in Red Hat build of Apicurio Registry 3 (CVE-2026-157950)", "one-mcp through 1.0.13 (CVE-2026-159135)", "9router (npm) before 0.4.30 (CVE-2026-158945)", "Budibase through 4.6.0 (CVE-2026-159423)"]
tags: [cve, batch, mcp, mcp-server, dns-rebinding, ssrf, cloud-metadata, prompt-injection, automation, oauth, provider-api-keys, missing-authorization, research-cna, no-fixed-release]
---

## TL;DR

Ten CVE records published from 2026-12-23 to 2026-12-25 cover MCP tools, an LLM router and two automation servers. Per [CVE-2026-159434](https://cveawg.mitre.org/api/cve/CVE-2026-159434), a web page can call the MCP tools behind OpenClaw's `mcporter serve --http` 0.11.0 to before 0.20.1 through DNS rebinding. Per [CVE-2026-159135](https://cveawg.mitre.org/api/cve/CVE-2026-159135), any registered user of one-mcp through 1.0.13 can read the administrator's stored MCP service credentials, and the record names no fixed release. Upgrade the packages in the table and restrict sign-up on one-mcp.

## What happened

The records were read on 2026-12-25. Registry dates are from the npm `time` field.

| Product | Id, CNA, published | Score | Affected | Fixed | What the record says |
|---|---|---|---|---|---|
| mcporter (OpenClaw) | CVE-2026-159434, VulnCheck, 2026-12-24 | 7.6 (4.0), 6.8 (3.1) | 0.11.0 to before 0.20.1 | 0.20.1, npm 2026-12-24 | `serveHttp()` routes `/mcp` requests with no Host or Origin check and no authentication. A malicious website can use DNS rebinding to call bridged MCP tools "with arbitrary arguments, such as reading and writing files" |
| `@yawlabs/fetch-mcp` | CVE-2026-159632, VulnCheck, 2026-12-25 | 8.3 (4.0), 7.4 (3.1) | 0.3.0 to before 0.7.1 | 0.7.1, npm 2026-09-21 | redirect hops to a literal IP address skip validation. Prompt injection can send fetches to loopback, private or cloud metadata addresses, "exposing instance credentials and internal HTTP services" |
| Huginn | CVE-2026-159645, VulnCheck, 2026-12-25 | 8.6 (4.0) | before 2026.12.25 | 2026.12.25 | WebhookAgent copies Cookie and Authorization headers into event payloads. A logged-in user who lures an administrator to a webhook URL captures the session cookie |
| Huginn | CVE-2026-159646, VulnCheck, 2026-12-25 | 7.1 (4.0) | before 2026.12.25 | 2026.12.25 | a Liquid error skips an ownership check, so a logged-in user can link other users' Agents or Scenarios |
| Huginn | CVE-2026-159647, VulnCheck, 2026-12-25 | 7.4 (4.0) | before 2026.12.25 | 2026.12.25 | an Agent can be bound to an unused Service id. When a victim's OAuth Service later gets that id, the attacker uses the victim's token |
| Huginn | CVE-2026-159644, VulnCheck, 2026-12-25 | 7.1 (4.0) | before 2026.12.25 | 2026.12.25 | a redirect to a non-HTTP URL lets a logged-in user write local files with the Huginn process's permissions |
| Quarkus MCP server (HTTP) | CVE-2026-157950, Red Hat, 2026-12-24 | 8.8 (3.1) | Red Hat build of Apicurio Registry 3, affected | none listed | transient notification connections use predictable sequential ids with no ownership check. An authenticated attacker can "intercept, modify, or terminate notification streams belonging to other users" |
| one-mcp | CVE-2026-159135, VulnCheck, 2026-12-23 | 7.1 (4.0) | through 1.0.13 | no version named | `GET /api/mcp_market/installed` lacks the admin check. An ordinary account reads "administrator-configured API keys, bearer tokens and passwords" |
| 9router | CVE-2026-158945, VulnCheck, 2026-12-23 | 7.1 (4.0) | before 0.4.30 | 0.4.30, npm 2026-05-11 | the OAuth callback page posts the code and state to any opener window. An attacker can capture the code and exchange it for an upstream LLM provider API token |
| Budibase | CVE-2026-159423, VulnCheck, 2026-12-24 | 5.3 (4.0) | through 4.6.0 | no version named | a logged-in non-builder user who sends a non-browser User-Agent reads and writes rows in development workspace tables |

What the registries and vendor data show:

- npm `latest` when read: `mcporter` 0.20.1, `@yawlabs/fetch-mcp` 0.8.13, `9router` 0.6.5.
- Huginn has no registry package. The records reference a `v2026.12.25` release, which was not opened.
- The one-mcp and Budibase records each reference a fix commit and no release. Docker Hub's newest `budibase/budibase` version tag when read was `v4.6.0-cloud.3`, pushed 2026-12-22. No source read says a Budibase or one-mcp release contains the commit.
- [Red Hat's data for CVE-2026-157950](https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-157950.json) rates it Important, marks the score as draft, gives the fix state "Affected", lists no erratum and gives no mitigation. The record names only the Red Hat build of Apicurio Registry 3. It gives no version for the upstream Quarkus MCP server extension.
- The 9router and fetch-mcp fixes predate their records by months. An install updated since then is past them.

## Am I affected?

- `npm ls -g mcporter` shows 0.11.0 to below 0.20.1 and you run `mcporter serve --http`.
- `npm ls @yawlabs/fetch-mcp` shows 0.3.0 to below 0.7.1.
- You run Huginn from a checkout or image older than 2026.12.25 with more than one user.
- You run one-mcp 1.0.13 or older and it has any non-administrator account, or self-registration is open.
- `npm ls -g 9router` shows a version below 0.4.30.
- You run Budibase 4.6.0 or older with non-builder users.
- You run the Red Hat build of Apicurio Registry 3. The record names its `quarkus-mcp-server-http` package and no setting.

## If you are affected

1. Upgrade mcporter to 0.20.1, `@yawlabs/fetch-mcp` to 0.7.1 or later, 9router to 0.4.30 or later, and Huginn to 2026.12.25.
2. mcporter: stop `serve --http` until you upgrade.
3. one-mcp: remove accounts you do not trust, disable self-registration or put the instance behind your own login, then rotate every API key, bearer token and password stored in its MCP service settings.
4. fetch-mcp on a cloud host: if an agent fetched untrusted URLs on an affected version, rotate the instance role's credentials.
5. Budibase and Quarkus MCP: watch the vendor's releases and errata. No fixed version is named.

See [if an MCP server was malicious](../playbooks/if-an-mcp-server-was-malicious.md) and [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md).

## Prevention

- Do not expose a local MCP bridge over HTTP without authentication and a Host header check.
- Run MCP fetch tools where the cloud metadata address is blocked.
- See [MCP hygiene](../prevention/mcp-hygiene.md).

## Sources

- CVE Services records, read 2026-12-25: [CVE-2026-159434](https://cveawg.mitre.org/api/cve/CVE-2026-159434), [CVE-2026-159632](https://cveawg.mitre.org/api/cve/CVE-2026-159632), [CVE-2026-159644](https://cveawg.mitre.org/api/cve/CVE-2026-159644), [CVE-2026-159645](https://cveawg.mitre.org/api/cve/CVE-2026-159645), [CVE-2026-159646](https://cveawg.mitre.org/api/cve/CVE-2026-159646), [CVE-2026-159647](https://cveawg.mitre.org/api/cve/CVE-2026-159647), [CVE-2026-157950](https://cveawg.mitre.org/api/cve/CVE-2026-157950), [CVE-2026-159135](https://cveawg.mitre.org/api/cve/CVE-2026-159135), [CVE-2026-158945](https://cveawg.mitre.org/api/cve/CVE-2026-158945), [CVE-2026-159423](https://cveawg.mitre.org/api/cve/CVE-2026-159423).
- [Red Hat security data for CVE-2026-157950](https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-157950.json), read 2026-12-25.
- npm registry records for [mcporter](https://registry.npmjs.org/mcporter), [@yawlabs/fetch-mcp](https://registry.npmjs.org/@yawlabs%2Ffetch-mcp) and [9router](https://registry.npmjs.org/9router), and the Docker Hub tag API for `budibase/budibase`, read 2026-12-25.
- Each row is single source: the CNA record. The vendor advisories, commits and release pages the records reference were not opened.
- Listing rows read and not filed: MCP Server for WordPress (CVE-2026-159313), mcp-for-stata (CVE-2026-159269), Aimeos, FreeScout, agent-desk, PentestAgent.
