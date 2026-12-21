---
id: 2026-12-agent-and-stack-records-december-7-8-ragflow-zdi-dify-sandbox-nextcloud-mcp-litellm-repowise-pdm-unzipper
title: "Agent and stack records read on 2026-12-08: RAGFlow and Dify ZDI pages, Nextcloud MCP, LiteLLM, Repowise, LLM Council, PDM, unzipper, Microsoft Copilot"
date_disclosed: 2026-12-07
last_updated: 2026-12-21
severity: critical
status: active
ecosystems: [pypi, npm, docker, mcp, microsoft]
tools_affected: ["RAGFlow 0.24.0 and earlier", "Dify up to 1.18.0", "NVIDIA NVTabular", "nextcloud-mcp-server below 0.126.4", "llm-council-core 0.22.0 to below 0.39.0", "Repowise 0.57.0 through 0.63.0", "LiteLLM proxy 1.87.0 to below 1.108.25, 1.109.0 to below 1.112.2", "PDM 2.27.0 to below 2.29.8", "unzipper below 0.12.4", "Microsoft Copilot"]
tags: [cve-batch, zdi, mcp, rag, llm-gateway, ssrf, credential-disclosure, untrusted-repo, zip-slip, no-fixed-release]
---

## TL;DR

Eleven records and advisories on ten products were read on 2026-12-08. [ZDI-26-1199](https://www.zerodayinitiative.com/advisories/ZDI-26-1199/) covers code execution as root in RAGFlow by an authenticated user, and the vendor advisory read lists no patched version. Repowise 0.63.0, the newest release, is inside the range of a record that lets a repository-scoped token holder obtain the operator's model provider key. Five rows have a fixed release on their registry: Nextcloud MCP Server, LLM Council, LiteLLM, PDM and unzipper. Upgrade those, and restrict who can reach RAGFlow, Dify and Repowise.

## Records

| Product | Id | Source and date | Score | What the source says | Fix, with registry facts read 2026-12-08 |
|---|---|---|---|---|---|
| RAGFlow | [ZDI-26-1199](https://www.zerodayinitiative.com/advisories/ZDI-26-1199/), CVE-2026-28797, CVE-2026-45312 | ZDI, 2026-12-07 | ZDI 8.8. GitHub CNA 8.7 under CVSS 4.0 for the first id and 9.9 under CVSS 3.1 for the second | An authenticated user can run code "in the context of root" through the StringTransform node's template handling | Both CNA records say 0.24.0 and earlier. [GHSA-vvwj-fvwh-4whx](https://github.com/infiniflow/ragflow/security/advisories/GHSA-vvwj-fvwh-4whx) shows patched versions "None". Docker Hub's newest version tag is v1.1.0, dated 2026-12-07. No source read names a fixed version |
| RAGFlow | [ZDI-26-1200](https://www.zerodayinitiative.com/advisories/ZDI-26-1200/), no CVE | ZDI, 2026-12-07 | ZDI 7.3 | The sandbox executor manager service allows access without authentication, and a remote attacker can run code as the service account | ZDI says RAGFlow "has issued an update" and links pull request 18703. The page names no version |
| Dify | [ZDI-26-1195](https://www.zerodayinitiative.com/advisories/ZDI-26-1195/), CVE-2026-123135 | ZDI, 2026-12-07. VulDB record, 2026-11-05 | ZDI 5.9 with a local vector. VulDB 5.3 under CVSS 4.0 with a network vector | The sandbox service uses hard-coded credentials. ZDI says an attacker can use this "in conjunction with other vulnerabilities" to run code | The record says up to 1.18.0 and 2.0.0-beta.2 and names no fixed version. ZDI says LangGenius "has issued an update". Docker Hub shows `dify-api` 1.19.0 dated 2026-11-04 and 1.20.0 dated 2026-11-18 |
| NVIDIA NVTabular | [ZDI-26-1198](https://www.zerodayinitiative.com/advisories/ZDI-26-1198/), CVE-2026-100961 | ZDI, 2026-12-07. [NVIDIA bulletin 5932](https://github.com/NVIDIA/product-security/blob/main/2026/5932/5932.md), updated 2026-12-01 | 7.8, user interaction required | Loading a crafted workflow can run code in the current process | The record's affected entry is a commit, `1d1bbca`. The bulletin says to install the latest version from the GitHub repository. PyPI's newest `nvtabular` is 23.8.0, uploaded 2023-08-29 |
| Nextcloud MCP Server | CVE-2026-62970, GHSA-x88r-fhx7-52h6 | GitHub CNA, 2026-12-07 | 8.6 | An unauthenticated caller who knows a user's name can rewrite that user's stored app-password scopes or read them. The record says the management API must be reachable | Fixed in 0.126.4, on PyPI since 2026-06-28. PyPI's newest is 0.251.0 |
| LLM Council | CVE-2026-77304, GHSA-fpxw-qr53-pxfp | GitHub CNA, 2026-12-07 | 5.3 | `verify()` sent committed credential files such as `.env`, `.npmrc` and `.yarnrc` to the configured model providers. Files that were never committed are not reachable | Affected from 0.22.0. Fixed in 0.39.0, on PyPI since 2026-07-10. PyPI's newest is 0.56.1 |
| Repowise | CVE-2026-146595 | VulnCheck, 2026-12-07 | 7.1 under CVSS 4.0, 6.5 under CVSS 3.1 | A holder of a repository-scoped token can set the provider base URL and receive the operator's OpenAI or Anthropic key | The record covers 0.57.0 through 0.63.0 and names no fix. PyPI's newest is 0.63.0, uploaded 2026-12-02 |
| LiteLLM proxy | [GHSA-mr5r-2ffj-28wp](https://github.com/BerriAI/litellm/security/advisories/GHSA-mr5r-2ffj-28wp), CVE-2026-156181 since 2026-12-19 | Vendor, 2026-12-05 | 8.8 | A holder of any valid API key can make the proxy send requests to hosts of their choosing through the `/v1beta/agents` routes and read the responses | Patched in 1.108.25 and 1.112.2, both on PyPI since 2026-12-04, and 1.113.0rc2 |
| Microsoft Copilot | CVE-2026-118743 | MSRC, released 2026-12-08. The CVE record is dated 2026-12-03 | 9.6 | Server-side request forgery that lets an authorized attacker elevate privileges over a network | MSRC says the flaw "has already been fully mitigated by Microsoft" and that users have no action to take |
| PDM | CVE-2026-141547, GHSA-fv38-chg5-6pg2 | GitHub CNA, 2026-12-02 | 7.0 | A checkout's `pdm.toml` can set `cache_dir`, and PDM then runs Python code from the checkout at startup. The record says the prepared directory must match the checkout path and Python version, and `PDM_CACHE_DIR` must be unset | Affected from 2.27.0. Fixed in 2.29.8, on PyPI since 2026-11-30 |
| unzipper | CVE-2026-59972, GHSA-2756-j7rr-9464 | GitHub CNA, 2026-12-07 | 8.1 | A crafted ZIP entry can be written into a sibling directory whose name starts with the extraction directory's name | Fixed in 0.12.4, on npm since 2026-06-21. npm's `latest` is 0.12.5 |

The two RAGFlow rows and the Dify row come from ZDI pages published on 2026-12-07. The vendor reports are dated 2026-06-26 for RAGFlow and 2026-08-07 for Dify on those pages. RAGFlow's first id is already in this corpus as a weakness named in [Amazon's gateway report](2026-11-amazon-madpot-artex-agents-collect-ai-provider-keys-from-exposed-llm-gateways-and-app-builders.md).

The LiteLLM advisory was read through a summarizing fetch. It says requests that try to set the provider endpoint on these routes now receive HTTP 400, and that deployments which need their own gateway should set `GEMINI_API_BASE` on the proxy. Earlier LiteLLM files are listed in [the 2026-12-07 batch](2026-12-agent-and-stack-cve-records-december-5-7-litellm-six-ids-pydantic-ai-nbconvert-undici-vue-i18n-submarine.md).

## Am I affected?

- RAGFlow: any instance where users you do not trust can register or sign in. The second CNA record says any normal user can register.
- Dify: a self-hosted instance at 1.18.0 or below, or at 2.0.0-beta.2 or below on that line, is inside the record's range.
- Repowise: every release from 0.57.0, when tokens are issued to people who should not see the operator's provider keys.
- LiteLLM: `pip show litellm`. From 1.87.0 to below 1.108.25, or from 1.109.0 to below 1.112.2, with `/v1beta/agents` reachable by key holders you do not trust. The advisory also lists 1.113.0.dev1 to below 1.113.0rc2.
- Nextcloud MCP Server below 0.126.4 with its management API reachable.
- LLM Council from 0.22.0 to below 0.39.0, if a credential file was ever committed and `verify`, `gate` or the MCP `verify` tool ran on a commit that touched it.
- PDM from 2.27.0 to below 2.29.8, when `pdm` runs inside a checkout you did not write, including in CI.
- unzipper: `npm ls unzipper`. Below 0.12.4 is affected when the archive comes from someone else.
- NVTabular: any install from PyPI predates the fix.

## If you are affected

1. Upgrade where a release exists: `nextcloud-mcp-server` 0.126.4 or later, `llm-council-core` 0.39.0 or later, `litellm` 1.108.25 or 1.112.2 or later, `pdm` 2.29.8 or later, `unzipper` 0.12.4 or later.
2. LiteLLM: the advisory says to check access logs for unexpected requests to `/v1beta/agents` and to rotate credentials the proxy host could reach. Its workaround is to block that route at the ingress when Gemini managed agents are not used.
3. LLM Council: the advisory says to rotate any credential in a committed file that a verify run touched.
4. RAGFlow and Dify: as this file's suggestion, close open registration, keep the instance and its sandbox service off the public internet, and take the newest image. No source read confirms which image holds the fixes.
5. Repowise: as this file's suggestion, issue repository-scoped tokens only to people trusted with the provider keys until a release names a fix.
6. NVTabular: install from the GitHub repository as the bulletin says, and do not load workflows from sources you do not trust.

See [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md).

## Prevention

- A gateway or RAG server that stores provider keys belongs behind authentication you control. See [credential hygiene](../prevention/credential-hygiene.md).
- Run package managers and archive extraction on untrusted checkouts inside a sandbox. See [agent sandboxing](../prevention/agent-sandboxing.md).
- See [MCP hygiene](../prevention/mcp-hygiene.md).

## Update 2026-12-21: CVE-2026-156181 for the LiteLLM `/v1beta/agents` advisory

VulnCheck published [CVE-2026-156181](https://cveawg.mitre.org/api/cve/CVE-2026-156181) on 2026-12-19 for GHSA-mr5r-2ffj-28wp. The record's ranges are 1.87.0 before 1.108.25, 1.109.0 before 1.112.2, and 1.113.0.dev1 before 1.113.0rc2. VulnCheck scores it 8.7 (CVSS 4.0) and 8.8 (CVSS 3.1). Scanners keyed on CVE ids flag it from that date.

The fixed versions are the ones in the table. An install on 1.114.1, the target in the [2026-12-18 LiteLLM file](2026-12-litellm-proxy-27-advisories-december-16-18-virtual-key-reads-master-key-fixed-1-114-1.md), is past this range.

## Sources

- ZDI: [ZDI-26-1195](https://www.zerodayinitiative.com/advisories/ZDI-26-1195/), [ZDI-26-1198](https://www.zerodayinitiative.com/advisories/ZDI-26-1198/), [ZDI-26-1199](https://www.zerodayinitiative.com/advisories/ZDI-26-1199/), [ZDI-26-1200](https://www.zerodayinitiative.com/advisories/ZDI-26-1200/), 2026-12-07.
- CVE records from `cveawg.mitre.org`, read 2026-12-08: [CVE-2026-28797](https://cveawg.mitre.org/api/cve/CVE-2026-28797), [CVE-2026-45312](https://cveawg.mitre.org/api/cve/CVE-2026-45312), [CVE-2026-123135](https://cveawg.mitre.org/api/cve/CVE-2026-123135), [CVE-2026-100961](https://cveawg.mitre.org/api/cve/CVE-2026-100961), [CVE-2026-62970](https://cveawg.mitre.org/api/cve/CVE-2026-62970), [CVE-2026-77304](https://cveawg.mitre.org/api/cve/CVE-2026-77304), [CVE-2026-146595](https://cveawg.mitre.org/api/cve/CVE-2026-146595), [CVE-2026-118743](https://cveawg.mitre.org/api/cve/CVE-2026-118743), [CVE-2026-141547](https://cveawg.mitre.org/api/cve/CVE-2026-141547), [CVE-2026-59972](https://cveawg.mitre.org/api/cve/CVE-2026-59972).
- [RAGFlow GHSA-vvwj-fvwh-4whx](https://github.com/infiniflow/ragflow/security/advisories/GHSA-vvwj-fvwh-4whx), published 2026-04-01, read 2026-12-08.
- [LiteLLM GHSA-mr5r-2ffj-28wp](https://github.com/BerriAI/litellm/security/advisories/GHSA-mr5r-2ffj-28wp), 2026-12-05.
- [CVE-2026-156181](https://cveawg.mitre.org/api/cve/CVE-2026-156181), VulnCheck, published 2026-12-19, read 2026-12-21.
- [NVIDIA security bulletin 5932](https://github.com/NVIDIA/product-security/blob/main/2026/5932/5932.md), updated 2026-12-01, read as raw Markdown.
- [MSRC CVE-2026-118743](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-118743), read through the MSRC API on 2026-12-08.
- OSV records for GHSA-x88r-fhx7-52h6, GHSA-fpxw-qr53-pxfp, GHSA-fv38-chg5-6pg2 and GHSA-2756-j7rr-9464, read 2026-12-08.
- PyPI simple index, npm registry and Docker Hub tag API, read 2026-12-08.
- Not opened: RAGFlow GHSA-wpg4-h5g2-jxm6 and pull request 18703, the Dify issue and pull request, the Repowise issue, and the vendor pages for Nextcloud MCP Server, LLM Council, PDM and unzipper.
