---
id: 2026-12-agent-llm-records-december-26-deeptutor-ruflo-llm-d-router-dagu-future-agi
title: "Five agent and LLM tool records read on 2026-12-26: DeepTutor and llm-d-router without a fixed release; Ruflo, Dagu and Future AGI fixed"
date_disclosed: 2026-12-23
last_updated: 2026-12-26
severity: high
status: active
ecosystems: [pypi, npm, go, mcp]
tools_affected: ["DeepTutor (PyPI deeptutor) through 1.7.7 (CVE-2026-158901)", "Ruflo (npm @claude-flow/cli) before 3.7.0-alpha.70 (CVE-2026-158889)", "llm-d-router 0.4.0 through 1.1.0 (CVE-2026-160128)", "Dagu before 2.27.0 (CVE-2026-160115)", "Future AGI before 1.64.0 (CVE-2026-160107)"]
tags: [cve, batch, research-cna, cors, mcp, plugin-registry, signature-verification, denial-of-service, incorrect-authorization, xss, no-fixed-release]
---

## TL;DR

Five VulnCheck records published from 2026-12-23 to 2026-12-26 cover agent and LLM tools. Per [CVE-2026-158901](https://cveawg.mitre.org/api/cve/CVE-2026-158901), a web page a DeepTutor user visits can call its admin API and run MCP server commands on the host when authentication is off, the default. It covers DeepTutor through 1.7.7, the newest PyPI release. Per [CVE-2026-158889](https://cveawg.mitre.org/api/cve/CVE-2026-158889), Ruflo before 3.7.0-alpha.70 never checked its plugin registry's signature. Upgrade Ruflo, Dagu and Future AGI, and turn on authentication in DeepTutor.

## What happened

The records were read on 2026-12-26. Registry dates are from PyPI, the npm `time` field and the Go module proxy.

| Product | Id, published | Score | Affected | Fixed | What the record says |
|---|---|---|---|---|---|
| DeepTutor | CVE-2026-158901, 2026-12-23 | 8.7 (4.0), 8.8 (3.1) | through 1.7.7 | no version named | CORS allows any origin with credentials "when authentication is disabled by default", and every caller is treated as administrator. A malicious page can read and change settings and call `/api/settings/mcp/test` to run MCP server commands on the host |
| Ruflo | CVE-2026-158889, 2026-12-23 | 7.7 (4.0), 7.5 (3.1) | before 3.7.0-alpha.70 | 3.7.0-alpha.70, npm 2026-05-19 | `verifyRegistrySignature()` "never checks the Ed25519 signature". An attacker who controls an IPFS gateway or the network path can serve a forged plugin registry that points to their tarballs |
| llm-d-router | CVE-2026-160128, 2026-12-26 | 8.7 (4.0), 7.5 (3.1) | 0.4.0 through 1.1.0 | no version named | the pd-sidecar buffers prefill responses without a limit. An unauthenticated client can exhaust memory and get the sidecar pod killed |
| Dagu | CVE-2026-160115, 2026-12-26 | 5.3 (4.0), 4.3 (3.1) | before 2.27.0 | 2.27.0, 2026-11-16 | viewer-role users can "approve agent permission requests, answer agent questions, and restart agent sessions" |
| Future AGI | CVE-2026-160107, 2026-12-26 | 5.3 (4.0), 6.1 (3.1) | before 1.64.0 | 1.64.0 | the MCP connector OAuth callback renders `error_description` unescaped, so a crafted link runs script in the API origin |

What the registries show:

- PyPI's newest `deeptutor` is 1.7.7, uploaded 2026-12-13. The record references no fix commit and no release.
- npm `latest` for `@claude-flow/cli` and `ruflo` was 3.88.1, published 2026-12-22. The Ruflo fix predates its record by seven months.
- The Go proxy's newest `llm-d-router` tag is v1.1.0. The record references a pull request and a commit. No source read says a release contains the commit.
- The Go proxy's newest `dagu/v2` tag is v2.31.1.
- Future AGI has no registry package in the record. Its `v1.64.0` release page was not opened.

## Am I affected?

- `pip show deeptutor` shows 1.7.7 or older and authentication is off, which the record says is the default.
- `npm ls -g @claude-flow/cli ruflo` shows a version below 3.7.0-alpha.70.
- You run llm-d-router 0.4.0 through 1.1.0 with the pd-sidecar reachable by clients you do not trust.
- You run Dagu below 2.27.0 with viewer-role accounts and agent steps.
- You self-host Future AGI below 1.64.0.

## If you are affected

1. DeepTutor: enable authentication and do not browse other sites in the browser profile that reaches it. No fixed release is named. If it ran with authentication off, review its MCP server settings for entries you did not add.
2. Ruflo: upgrade to the current release. If you installed plugins on an older version, reinstall them after upgrading.
3. Dagu: upgrade to 2.27.0 or later.
4. Future AGI: upgrade to 1.64.0 or later.
5. llm-d-router: limit request size and who can reach the router, and watch the repository for a release.

The records list no steps beyond the fixed versions. The other steps are this file's advice.

See [if your local AI agent was exploited](../playbooks/if-your-local-ai-agent-was-exploited.md).

## Prevention

- Do not run a local agent UI with authentication off in the browser you use for the web.
- See [MCP hygiene](../prevention/mcp-hygiene.md) and [agent sandboxing](../prevention/agent-sandboxing.md).

## Sources

- CVE Services records, read 2026-12-26: [CVE-2026-158901](https://cveawg.mitre.org/api/cve/CVE-2026-158901), [CVE-2026-158889](https://cveawg.mitre.org/api/cve/CVE-2026-158889), [CVE-2026-160128](https://cveawg.mitre.org/api/cve/CVE-2026-160128), [CVE-2026-160115](https://cveawg.mitre.org/api/cve/CVE-2026-160115), [CVE-2026-160107](https://cveawg.mitre.org/api/cve/CVE-2026-160107).
- [PyPI simple index for `deeptutor`](https://pypi.org/simple/deeptutor/), npm registry records for [@claude-flow/cli](https://registry.npmjs.org/@claude-flow%2Fcli) and [ruflo](https://registry.npmjs.org/ruflo), and the Go module proxy lists for [dagu](https://proxy.golang.org/github.com/dagucloud/dagu/v2/@v/list) and [llm-d-router](https://proxy.golang.org/github.com/llm-d/llm-d-router/@v/list), read 2026-12-26.
- Each row is single source: the CNA record. The researcher page, commits, pull requests and release pages the records reference were not opened.
- Listing rows read and not filed: MCPControl 0.2.0 (CVE-2026-157062), agent-desk (CVE-2026-159137), agent-teams-ai (CVE-2026-110953), eight Stellar Cyber sensor records.
- Earlier Ruflo file: [2026-07](2026-07-ruflo-mcp-bridge-rufroot-rce.md).
