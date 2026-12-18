---
id: 2026-12-litellm-proxy-27-advisories-december-16-18-virtual-key-reads-master-key-fixed-1-114-1
title: "LiteLLM proxy: 27 advisories on 2026-12-16 and 2026-12-18, two critical; any virtual key could read the master key; fixed in 1.114.1"
date_disclosed: 2026-12-18
date_fixed: 2026-12-18
last_updated: 2026-12-18
severity: critical
status: patched
ecosystems: [pypi, self-hosted, docker, llm-gateway]
tools_affected: ["litellm (PyPI) below 1.108.33", "litellm 1.109.0 to below 1.112.9", "litellm 1.113.0 to below 1.113.7", "litellm 1.114.0", "LiteLLM proxy with a database and default spend logs", "LiteLLM proxy with OAuth MCP servers that use discovery", "coding agents routed through a LiteLLM proxy"]
tags: [llm-gateway, litellm, credential-exposure, privilege-escalation, ssrf, mcp, vendor-advisory, no-cve, embargo]
---

## TL;DR

[BerriAI published](https://github.com/BerriAI/litellm/security/advisories) five LiteLLM proxy advisories on 2026-12-18, two of them Critical, after 22 on 2026-12-16. In [GHSA-6g5v-v6mm-qqfv](https://github.com/BerriAI/litellm/security/advisories/GHSA-6g5v-v6mm-qqfv) (9.9), a caller with any virtual key could read provider keys and the proxy's master key. Upgrade to 1.108.33, 1.112.9, 1.113.7 or 1.114.1. Version 1.114.0, the fix for the 2026-12-16 advisories read, is inside the new range. None of the 27 rows shows a CVE.

## What happened

The vendor tab was read on 2026-12-18 across three pages. It holds 27 rows for the two days.

| Published | Critical | High | Moderate | Low | Rows |
|---|---|---|---|---|---|
| 2026-12-18 | 2 | 3 | 0 | 0 | 5 |
| 2026-12-16 | 0 | 7 | 12 | 3 | 22 |

### The five advisories of 2026-12-18

All five pages were opened. Each prints "No known CVE" and the package pip `litellm`.

| Advisory | Vendor score | What the page says | Needs | Affected, patched |
|---|---|---|---|---|
| [GHSA-6g5v-v6mm-qqfv](https://github.com/BerriAI/litellm/security/advisories/GHSA-6g5v-v6mm-qqfv) | Critical 9.9 | A form `Content-Type` header written in mixed case made authentication check an empty body while the route handler read the real one. The caller could then set fields a key may not set and read the proxy's credentials. | Any valid virtual key, including one limited to a single model. Only routes that read the body again in the handler. | Below 1.108.33, 1.109.0 to below 1.112.9, 1.113.0 to below 1.113.7, 1.114.0. Patched 1.108.33, 1.112.9, 1.113.7, 1.114.1 |
| [GHSA-pr9m-xfj5-j534](https://github.com/BerriAI/litellm/security/advisories/GHSA-pr9m-xfj5-j534) | Critical 9.8 | The unauthenticated path to the spend-log injection in the next row. The page says it is not a separate vulnerability. | No credentials | Below 1.108.21, 1.109.0 to below 1.111.1. Patched 1.108.21, 1.111.1 |
| [GHSA-w3rf-r5cc-8jcg](https://github.com/BerriAI/litellm/security/advisories/GHSA-w3rf-r5cc-8jcg) | High 8.8 | Request fields written to the spend logs could change the proxy's database query and create a `proxy_admin`. A `custom_code` guardrail created by an admin could then leave its sandbox and run in the proxy's container. | Any valid virtual key, a database, spend or error logging left at the default | Same four ranges and patched versions as the first row |
| [GHSA-9wxp-g93x-vmcv](https://github.com/BerriAI/litellm/security/advisories/GHSA-9wxp-g93x-vmcv) | High 8.2 | A request rejected at authentication could add spend of the caller's choosing to the ledger. With `litellm_settings.max_budget` set, the forged spend counts against the proxy-wide budget. | No credentials. A database. Proxies without a database are not affected. | Same four ranges and patched versions |
| [GHSA-p8hg-wgxh-3m7x](https://github.com/BerriAI/litellm/security/advisories/GHSA-p8hg-wgxh-3m7x) | High 7.5 | The proxy took OAuth token and registration endpoints from an MCP server's discovery document without checking where they pointed. Callers could make it send requests to internal hosts. | An MCP server registered with `auth_type: oauth2` that relies on discovery, run or compromised by the attacker | Same four ranges and patched versions |

[The Hacker News](https://thehackernews.com/2026/12/critical-litellm-proxy-flaws-enable.html) quotes the credential advisory: "With the master key the caller has full admin access to the proxy." It reports that the same caller could read the proxy's environment variables, "including the master key, the database URL, and cloud credentials".

[Vero Security](https://www.vero.security/blog/litellm-api-key-to-rce-on-every-coding-agent) says it reported GHSA-6g5v-v6mm-qqfv, and published its account on 2026-12-18. The advisory credits the reporter as jakored1. Its timeline says it reported on 2026-10-07 and that BerriAI responded on 2026-11-02. Vero writes "No special configuration is needed, so if you run one of these, you're exposed." It says an attacker holding the master key can use LiteLLM's admin features to copy every request and response to an endpoint. It says the same attacker can rewrite model responses into tool calls that coding agents behind the proxy then run.

The Hacker News says the advisories "do not say whether any of the flaws have been exploited". It adds that they do not say whether an upgrade removes access already gained, "such as an administrator account created through the escalation".

### The embargo and the release dates

Four of the five pages say the issue was under a two-week embargo and that the fix was first available only in images from BerriAI's private registry. They name the tags `v1.108.23-lts-enterprise.1` and `v1.112.1-enterprise.1`. The page for GHSA-pr9m-xfj5-j534 carries no such sentence.

PyPI upload times, read 2026-12-18:

| Version | Uploaded (UTC) | Role |
|---|---|---|
| 1.108.21 | 2026-11-28 | closes the no-credentials route only |
| 1.111.1 | 2026-11-29 | closes the no-credentials route only |
| 1.108.32, 1.114.0 | 2026-12-16 | patched versions in the five 2026-12-16 pages read |
| 1.112.8, 1.113.6 | 2026-12-17 | patched versions in the five 2026-12-16 pages read |
| 1.108.33, 1.112.9, 1.113.7, 1.114.1 | 2026-12-18 | patched versions for the 2026-12-18 advisories |

### The 22 advisories of 2026-12-16

Five of the seven High pages were opened. All five give one set of ranges: below 1.108.32, 1.109.0 to below 1.112.8, 1.113.0rc1 to below 1.113.6, and 1.114.0.dev1 to below 1.114.0. The patched versions are 1.108.32, 1.112.8, 1.113.6 and 1.114.0.

| Advisory | Vendor score | Title | Needs |
|---|---|---|---|
| [GHSA-3j2q-w3f4-h3qp](https://github.com/BerriAI/litellm/security/advisories/GHSA-3j2q-w3f4-h3qp) | High 8.5 | Langfuse pass-through follows redirects to internal hosts when a key or team sets its own Langfuse host | A caller who can call `/langfuse/*` and set Langfuse callback settings on their key or team. A host set only through `LANGFUSE_HOST` is not affected. |
| [GHSA-xxg4-3v2c-w2vc](https://github.com/BerriAI/litellm/security/advisories/GHSA-xxg4-3v2c-w2vc) | High 8.5 | SAP service key sent as api_key in a request lets callers send proxy requests to arbitrary hosts | A key that can call a `sap/*` model |
| [GHSA-f67f-9557-458c](https://github.com/BerriAI/litellm/security/advisories/GHSA-f67f-9557-458c) | High 8.2 | Pass-through endpoints with a non-boolean auth value such as "true" accept unauthenticated requests | An endpoint under `general_settings.pass_through_endpoints` whose `auth` is a string or number instead of the boolean `true`. No key. |
| [GHSA-4gmp-6c2c-jx7g](https://github.com/BerriAI/litellm/security/advisories/GHSA-4gmp-6c2c-jx7g) | High 8.1 | Stdio MCP servers set to true_passthrough accept tool calls without authentication | A stdio MCP server with `auth_type: true_passthrough`. No key. |
| [GHSA-jf5m-38r6-hv7v](https://github.com/BerriAI/litellm/security/advisories/GHSA-jf5m-38r6-hv7v) | High 8.1 | Responses API requests that name a toolset can call tools on MCP servers the key was not granted | A virtual key granted at least one MCP toolset |

The other two High rows are GHSA-qrcj-4j5h-p4h3 (approved team-submitted guardrails could read proxy secrets) and GHSA-4433-x472-8jp4 (key creation for other users in Python's optimized mode). Those two pages and the 15 Moderate and Low pages were not opened. No fixed version was read for them.

ZDI published [ZDI-26-1275](https://www.zerodayinitiative.com/advisories/ZDI-26-1275/) on 2026-12-17, a Pwn2Own finding in LiteLLM scored 2.7 that needs high privileges. It prints no CVE and says LiteLLM has issued an update.

## Am I affected?

- Check the installed `litellm` version on every proxy. Anything below 1.108.33, from 1.109.0 to below 1.112.9, from 1.113.0 to below 1.113.7, or 1.114.0 is inside the 2026-12-18 ranges.
- A proxy upgraded to 1.114.0 on 2026-12-16 or 2026-12-17 is still affected.
- A proxy on 1.108.21 or 1.111.1 is past GHSA-pr9m-xfj5-j534 only.
- The spend-log advisories need a database. The MCP advisory needs an OAuth MCP server that uses discovery.
- Vero gives three places to look for past use. In reverse proxy, load balancer or WAF logs, look for a form `Content-Type` to LiteLLM that is not exactly lowercase. In the spend logs, look for an `api_base` you do not recognise. In the Enterprise audit log, look for logging callbacks or always-on guardrails you did not add.
- If the proxy has a database, review the list of `proxy_admin` users and their keys for entries you did not create. No advisory read asks for this check.

## If you are affected

1. Upgrade to 1.108.33, 1.112.9, 1.113.7 or 1.114.1 on your line. All four were on PyPI on 2026-12-18.
2. If you cannot upgrade yet, four of the five advisories give a stopgap. At a reverse proxy or load balancer, reject requests whose `Content-Type` media type is not written in lowercase. Set `disable_spend_logs` and `disable_error_logs` to true under `general_settings`, at the cost of that logging, and avoid the `custom_code` guardrail. Set the authorization, token and registration URLs explicitly on each OAuth MCP server, and remove OAuth MCP servers you do not run or trust.
3. For the 2026-12-16 rows: set `auth: true` as an unquoted boolean on config-file pass-through endpoints, move stdio MCP servers off `true_passthrough`, and block `/langfuse` at the ingress if you do not use it.
4. Vero says that on any sign of compromise you should rotate the LiteLLM master key, all provider API keys and any other sensitive keys in the proxy's environment. See [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md).
5. After the upgrade, do not set `general_settings.parse_request_body_like_route` to `false`. The advisory says that restores the old behaviour.

## Prevention

- Keep the proxy off the public internet and put a reverse proxy with access logs in front of it.
- Give the proxy process only the environment variables it needs. Cloud credentials for other systems do not belong there.
- Issue virtual keys per user and per job, and revoke the ones that leak.
- Follow the vendor tab. None of these 27 rows has a CVE, and the five 2026-12-18 ids returned no record from OSV on 2026-12-18.

## Sources

- [BerriAI/litellm security advisories](https://github.com/BerriAI/litellm/security/advisories), pages 1 to 3, read 2026-12-18. Rows were saved with id, severity and date and counted in code.
- The five 2026-12-18 advisory pages and five of the 2026-12-16 High pages, linked in the tables, read 2026-12-18 through a summarizing fetch. Their text is paraphrased here.
- [Vero Security, 2026-12-18](https://www.vero.security/blog/litellm-api-key-to-rce-on-every-coding-agent), which says it reported GHSA-6g5v-v6mm-qqfv.
- [The Hacker News, 2026-12-18](https://thehackernews.com/2026/12/critical-litellm-proxy-flaws-enable.html).
- [ZDI-26-1275](https://www.zerodayinitiative.com/advisories/ZDI-26-1275/), read 2026-12-18.
- PyPI simple index for `litellm`, upload times read 2026-12-18. OSV returned "not found" for the five 2026-12-18 ids on the same day.
- Earlier files: [client `api_base` on shared deployments](2026-11-litellm-proxy-client-api-base-poisons-shared-deployments-ghsa-m8fp-3f3g-j5p7-fixed-1-103-0.md), [Azure Entra request parameters](2026-11-litellm-proxy-azure-entra-request-parameters-leak-environment-and-master-key-ghsa-2rwg-2wh4-7c4f.md).
