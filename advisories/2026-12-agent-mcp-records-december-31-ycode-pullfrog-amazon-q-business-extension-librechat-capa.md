---
id: 2026-12-agent-mcp-records-december-31-ycode-pullfrog-amazon-q-business-extension-librechat-capa
title: "Eleven agent and MCP records read on 2026-12-31: Ycode, pullfrog, Amazon Q Business extension, LibreChat, capa, mouse-mcp and five more"
date_disclosed: 2026-12-30
last_updated: 2026-12-31
severity: critical
status: active
ecosystems: [npm, github, mcp, aws, browser-extension]
tools_affected: ["Ycode before 1.45.11 (CVE-2026-162585)", "pullfrog before 0.1.206 (CVE-2026-162880)", "Amazon Q Business browser extension for Chrome and Firefox before 1.0.2003.0 (CVE-2026-156608)", "mouse-mcp 0.1.0 before 0.1.2 (CVE-2026-162661)", "OpenSearch Security Plugin before 2.19.8.0 and 3.x before 3.10.0.0 (CVE-2026-156607)", "capa 2.1.0 before 3.1.1 (CVE-2026-162667)", "LibreChat before 0.9.0 (CVE-2026-162898)", "comfyui-mcp 1.0.0 and 1.0.1 (CVE-2026-162197)", "Tencent WeKnora 0.9.0 and 0.9.1 (CVE-2026-162184)", "activepieces 0.94.0 and 0.95.0 (CVE-2026-162743)", "letta-code up to 0.34.129 (CVE-2026-162190, disputed)"]
tags: [cve-batch, mcp, agent, research-cna, vulncheck, vuldb, aws-bulletin, supabase, codex, browser-extension, no-fix]
---

## TL;DR

Ycode before 1.45.11 lets anyone self-register with the public Supabase anon key and get designer access, including API keys and MCP tokens, per [CVE-2026-162585](https://cveawg.mitre.org/api/cve/CVE-2026-162585). Ten more records published on 2026-12-30 and 2026-12-31 cover pullfrog, the Amazon Q Business browser extension, LibreChat, capa and others. The activepieces record names no fixed version. Upgrade to the versions in the table.

## What happened

The records came from the `mcp` and `agent` listings of the GitHub Advisory Database and the AWS bulletin index. Each row below was read as its CVE Services record. Scores are the CNA's CVSS 4.0 base scores.

| Product | CVE, CNA | Score | Affected | Fixed | What the record says |
|---|---|---|---|---|---|
| Ycode | CVE-2026-162585, VulnCheck | 9.3 | before 1.45.11 | 1.45.11 | roleless Supabase accounts get a default designer role. A self-registered account can read form submissions, change and publish site custom code, and create API keys and MCP tokens |
| pullfrog | CVE-2026-162880, VulnCheck | 8.8 | before 0.1.206 | 0.1.206, npm 2026-12-26 | the codex harness sandbox leaves `.codex/config.toml` writable. A sandboxed command can add an `mcp_servers` entry that Codex starts outside the sandbox with host secrets |
| Amazon Q Business browser extension | CVE-2026-156608, Amazon | 8.4 | before 1.0.2003.0 | 1.0.2003.0 | a crafted web page presented as a trusted web experience might obtain the credentials of the user's Amazon Q Business session |
| mouse-mcp | CVE-2026-162661, VulnCheck | 8.3 | 0.1.0 before 0.1.2 | 0.1.2 | one speech provider streams microphone audio and an access token over unencrypted `ws://` |
| OpenSearch Security Plugin | CVE-2026-156607, Amazon | 7.1 | before 2.19.8.0, 3.x before 3.10.0.0 | 2.19.8.0, 3.10.0.0 | a user restricted by a Document-Level Security rule might read restricted documents in the same index through aggregation requests |
| capa | CVE-2026-162667, VulnCheck | 6.8 | 2.1.0 before 3.1.1 | 3.1.1 | a project's capabilities file can make `capa install` send local single-line files or environment variables to a remote MCP server as headers, without confirmation |
| LibreChat | CVE-2026-162898, VulnCheck | 5.3 | before 0.9.0 | 0.9.0 | a signed-in user's Azure key can carry a base path that sends chat requests to internal hosts, leaking the administrator's configured header secrets |
| comfyui-mcp | CVE-2026-162197, VulDB | 5.3 | 1.0.0, 1.0.1 | 1.1.0, npm 2026-12-22 | the panel's WebSocket listener does not check the request origin |
| Tencent WeKnora | CVE-2026-162184, VulDB | 5.3 | 0.9.0, 0.9.1 | 0.9.3 | SQL injection in the Database Query Agent Tool |
| activepieces | CVE-2026-162743, VulDB | 5.3 | 0.94.0, 0.95.0 | none named | code injection in the MCP server tool `ap_run_action` |
| letta-code | CVE-2026-162190, VulDB | 5.3 | up to 0.34.129 | none named | a memory file check can be bypassed. The record says the finding "is still disputed" |

Notes on single rows:

- Amazon Q Business extension: the record says upgrading "does not clear a previously stored URL". Users who signed in through a suggested web experience on an affected version should reset the web experience URL stored in the extension. [AWS bulletin 2026-240-AWS](https://aws.amazon.com/security/security-bulletins/2026-240-aws/) is the record's reference and was not read in full.
- OpenSearch: the record says Amazon OpenSearch Service is fixed from service software release R20260720-P1.
- activepieces: the record says "The vendor was contacted early about this disclosure but did not respond in any way." It also references an advisory on the vendor's own repository, which was not opened.
- WeKnora: the record quotes the vendor as saying the fixes "were already merged into the main branch on December 5, 2026".
- letta-code: the record quotes the project as saying it "is a local agent harness that runs shell commands and edits files with the host user's privileges".
- pullfrog: npm's `latest` was 0.1.214 on 2026-12-31. The record names prompt injection in repository content as one way to induce the command.

This file's `severity` is `critical` for the Ycode row. `status` is `active` because the activepieces record names no fixed version.

## Am I affected?

- Ycode: any instance before 1.45.11. The record says no account is needed.
- pullfrog: `npm ls pullfrog`, and any run before 0.1.206 that used the codex harness on a repository you do not control.
- Amazon Q Business extension: check the version in the browser's extension list.
- capa: any `capa install` before 3.1.1 in a project whose capabilities file you did not write.
- LibreChat: instances before 0.9.0 that let users supply their own Azure key.
- The others: compare your version with the table.

## If you are affected

1. Ycode: upgrade to 1.45.11. Review accounts with no assigned role, API keys and MCP tokens created by them, and published custom code.
2. pullfrog: upgrade to 0.1.206 or later. Check `.codex/config.toml` in affected checkouts for `mcp_servers` entries you did not add.
3. Amazon Q Business extension: upgrade to 1.0.2003.0 or later and reset the stored web experience URL.
4. capa: upgrade to 3.1.1. Rotate any token a `fromFile` or `fromEnv` header could have named in an untrusted project.
5. LibreChat: upgrade to 0.9.0 and rotate secrets held in `endpoints.all.headers`.
6. mouse-mcp, comfyui-mcp, WeKnora, OpenSearch: upgrade to the fixed version in the table.
7. activepieces: no fixed version is named. Limit who can call the MCP server tools.

## Prevention

- Do not run an install or setup command from an agent tool inside a repository you have not read. See [MCP hygiene](../prevention/mcp-hygiene.md).
- A Supabase anon key is public. Give new accounts no role by default. See [auditing a vibe-coded repo](../playbooks/auditing-a-vibe-coded-repo.md).

## Sources

- CVE Services records, read 2026-12-31: [CVE-2026-162585](https://cveawg.mitre.org/api/cve/CVE-2026-162585), [CVE-2026-162880](https://cveawg.mitre.org/api/cve/CVE-2026-162880), [CVE-2026-156608](https://cveawg.mitre.org/api/cve/CVE-2026-156608), [CVE-2026-162661](https://cveawg.mitre.org/api/cve/CVE-2026-162661), [CVE-2026-156607](https://cveawg.mitre.org/api/cve/CVE-2026-156607), [CVE-2026-162667](https://cveawg.mitre.org/api/cve/CVE-2026-162667), [CVE-2026-162898](https://cveawg.mitre.org/api/cve/CVE-2026-162898), [CVE-2026-162197](https://cveawg.mitre.org/api/cve/CVE-2026-162197), [CVE-2026-162184](https://cveawg.mitre.org/api/cve/CVE-2026-162184), [CVE-2026-162743](https://cveawg.mitre.org/api/cve/CVE-2026-162743), [CVE-2026-162190](https://cveawg.mitre.org/api/cve/CVE-2026-162190)
- [AWS security bulletin index](https://aws.amazon.com/security/security-bulletins/), read 2026-12-31, for the dates and titles of 2026-240-AWS and 2026-241-AWS
- npm registry `time` for [pullfrog](https://registry.npmjs.org/pullfrog) and [comfyui-mcp](https://registry.npmjs.org/comfyui-mcp), read 2026-12-31
- GitHub Advisory Database listings for [mcp](https://github.com/advisories?query=mcp+sort%3Apublished-desc) and [agent](https://github.com/advisories?query=agent+sort%3Apublished-desc), read 2026-12-31
- Not opened: any vendor advisory, fix commit, release page or VulnCheck page the records reference, and the Chrome and Firefox store pages. Fixed versions other than the two npm rows are the records' and were not checked against a registry or releases page
