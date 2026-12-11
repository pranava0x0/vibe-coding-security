---
id: 2026-12-agent-and-stack-records-december-10-11-hermes-agent-gptme-cline-kanban-axios-ray-open-webui
title: "Records read on 2026-12-11: Hermes Agent gateway command execution, gptme approval bypass, Cline Kanban DNS rebinding, Axios proxy bypass, Ray Data, Open WebUI"
date_disclosed: 2026-12-10
last_updated: 2026-12-11
severity: high
status: patched
ecosystems: [pypi, npm, agent, mcp]
tools_affected: ["Hermes Agent 0.20.1 through 0.21.0 messaging gateway (CVE-2026-144411)", "gptme before 0.39.0 (CVE-2026-149833)", "npm `kanban` (Cline Kanban) before 0.1.66 (CVE-2026-62678)", "npm `axios` 0.17.0 to before 0.35.0 and 1.0.0 to before 1.21.0 (CVE-2026-149493)", "PyPI `ray` before 2.57.0 (CVE-2026-126195)", "Open WebUI 0.1.124 to before 0.12.0 (CVE-2026-140117)", "npm `context-mode` before 2.0.0 (CVE-2026-147800, CVE-2026-147796)", "npm `@opena2a/aim-sdk` 1.0.0 to before 1.0.3 (CVE-2026-82400)", "Postiz 2.20.0 to before 2.26.4 (CVE-2026-150030)"]
tags: [cve, batch, agent, command-execution, dns-rebinding, approval-bypass, proxy, deserialization, late-advisory]
---

## TL;DR

Hermes Agent 0.20.1 through 0.21.0 let any allowed chat user run shell commands on the gateway host, per [its advisory](https://github.com/NousResearch/hermes-agent/security/advisories/GHSA-8hwc-9vw4-p6q9). gptme before 0.39.0 and Cline Kanban before 0.1.66 each let untrusted content reach a shell. Axios before 1.21.0 and 0.35.0 can ignore `proxy: false` under Node's native proxy support. Every row below has a fixed release. Upgrade the ones you run.

## What happened

Ten CVE records for nine products, from the advisory database listings read on 2026-12-11. Scores are from the source named in the row.

| Product | Id | Score | Affected | Fixed, with registry date |
|---|---|---|---|---|
| Hermes Agent | [CVE-2026-144411](https://cveawg.mitre.org/api/cve/CVE-2026-144411) | GitHub CNA 7.2 | 0.20.1 through 0.21.0 | 0.21.1, release `v2026.9.7`. PyPI `hermes-agent` stops at 0.19.0 |
| gptme | [CVE-2026-149833](https://cveawg.mitre.org/api/cve/CVE-2026-149833) | VulnCheck 7.7 (CVSS 4.0) | before 0.39.0 | 0.39.0, PyPI 2026-12-02 |
| Cline Kanban | [CVE-2026-62678](https://cveawg.mitre.org/api/cve/CVE-2026-62678) | GitHub CNA 7.7 (CVSS 4.0) | npm `kanban` before 0.1.66 | 0.1.66, npm 2026-04-28 |
| Axios | [CVE-2026-149493](https://cveawg.mitre.org/api/cve/CVE-2026-149493) | VulnCheck 8.3 (CVSS 4.0), 6.5 (CVSS 3.1) | 0.17.0 to before 0.35.0, 1.0.0 to before 1.21.0 | 1.21.0, npm 2026-10-27. 0.35.0, npm 2026-11-03 |
| Ray | [CVE-2026-126195](https://cveawg.mitre.org/api/cve/CVE-2026-126195) | GitHub CNA 8.0 | before 2.57.0 | 2.57.0, PyPI 2026-08-11 |
| Open WebUI | [CVE-2026-140117](https://cveawg.mitre.org/api/cve/CVE-2026-140117) | GitHub CNA 4.3 | 0.1.124 to before 0.12.0 | 0.12.0, PyPI 2026-10-10 |
| context-mode | [CVE-2026-147800](https://cveawg.mitre.org/api/cve/CVE-2026-147800), [CVE-2026-147796](https://cveawg.mitre.org/api/cve/CVE-2026-147796) | VulnCheck 7.2 and 6.8 (CVSS 4.0) | before 2.0.0. CVE-2026-147796 starts at 1.0.164 | 2.0.0, npm 2026-11-04 |
| OpenA2A AIM SDK | [CVE-2026-82400](https://cveawg.mitre.org/api/cve/CVE-2026-82400) | GitHub CNA 8.1 | 1.0.0 to before 1.0.3 | 1.0.3 |
| Postiz | [CVE-2026-150030](https://cveawg.mitre.org/api/cve/CVE-2026-150030) | vendor CNA 7.6 | 2.20.0 to before 2.26.4 | 2.26.4 |

Hermes Agent. The advisory says `/goal gate add <command>` stored the sender's command and the goal loop later ran it in the gateway process, "outside the configured terminal backend". With no `allow_admin_from` configured, "the default", every allowed user had full slash-command access. A sandboxed terminal backend did not confine this path. The attacker "must already be an allowed sender". The local CLI, TUI and Desktop are not affected. The fix requires an admin sender for that command. [PyPI](https://pypi.org/simple/hermes-agent/), read 2026-12-11, lists 0.19.0 from 2026-07-20 as the newest `hermes-agent`, so neither the affected nor the fixed versions are on PyPI.

gptme. The CNA record says the shell tool's auto-approval check missed one kind of bash expansion, so a prompt injection could make the agent run commands without the confirmation prompt. The vendor advisory is GHSA-86h2-j5rx-38r8.

Cline Kanban. [The advisory](https://github.com/cline/kanban/security/advisories/GHSA-33x2-jv8j-4cxv) says the local server's `runCommand` endpoint runs shell commands with no authentication and did not validate the `Host` header. A web page the user visits could reach it through DNS rebinding while Kanban is running. The advisory's test needed Firefox or a Chromium build without Private Network Access enforcement. The database row is dated 2026-12-11 for a fix on npm since April.

Axios. [The maintainers' advisory GHSA-wwgw-vggh-5g74](https://github.com/axios/axios/security/advisories/GHSA-wwgw-vggh-5g74) is dated 2026-11-24 and printed "No known CVE" when read on 2026-12-11. VulnCheck published the CVE on 2026-12-10. The advisory's conditions: Node 22.21.0 or later or 24.5.0 or later, with `NODE_USE_ENV_PROXY=1`, `--use-env-proxy` or an agent with `proxyEnv` enabled, a request that sets `proxy: false`, and a destination not covered by `NO_PROXY`. The proven impact is on plain HTTP: the proxy sees URLs, headers, cookies and bodies and can answer in the target's place. The advisory says the finding does not show disclosure of HTTPS traffic under normal certificate validation. Browser adapters are not affected.

Ray. [The advisory](https://github.com/ray-project/ray/security/advisories/GHSA-3pfc-79r8-p8r7) says `ray.data.read_numpy()` loaded `.npy` files with pickle enabled and the caller could not turn it off. Someone who can change a `.npy` file the pipeline reads can run code in the Ray driver or worker.

Open WebUI. [The advisory](https://github.com/open-webui/open-webui/security/advisories/GHSA-vmv4-587g-282m) says a link opened by a signed-in user could create a note or submit an attacker-chosen prompt as that user, in the default configuration. It says the attacker "never sees any response".

context-mode. Two more VulnCheck records for the release covered in the [2026-12-10 batch](2026-12-agent-and-mcp-records-december-9-10-enclave-sandbox-escapes-metamcp-witsy-context-mode-platformatic-mcp-litellm.md). One says repository content could persist instructions into the agent's context across sessions. The other says a project-local `.claude/settings.json` could let the `ctx_execute_file` tool read files outside the workspace.

OpenA2A AIM SDK. The advisory says delegation verification never checked the signed expiry window, so "an expired delegation still verified as valid".

Postiz. The vendor's record says OAuth tokens approved by a member, including for MCP clients, kept administrator rights in the organization after that member was removed.

## Am I affected?

- `pip show hermes-agent gptme ray open-webui` and `npm ls axios kanban context-mode @opena2a/aim-sdk`, then compare with the table.
- Hermes Agent: only when a messaging gateway is configured. Check whether `allow_admin_from` is set.
- Axios: only when Node's environment proxy support is on and your code relies on `proxy: false`. Check for `NODE_USE_ENV_PROXY` and `--use-env-proxy` in your deployment.
- Ray: only when `read_numpy()` reads files that someone outside your trust boundary can write.

## If you are affected

1. Upgrade to the fixed version in the table or later. Current on 2026-12-11: gptme 0.39.0, `kanban` 0.1.70, `axios` 1.22.0, `ray` 2.61.0, `open-webui` 0.14.0, `context-mode` 2.2.12, `@opena2a/aim-sdk` 1.3.1.
2. Hermes Agent: install 0.21.1 or later from the project's release channel, and set `allow_admin_from` and `group_allow_admin_from`. If untrusted users were on the allowlist of an affected gateway, rotate the secrets in the gateway host's environment.
3. Axios, if you cannot upgrade: the advisory's workaround is to pass an HTTP or HTTPS agent built without `proxyEnv`. It says `maxRedirects: 0` alone does not prevent the leak.
4. Postiz: after upgrading, review approved OAuth applications and revoke the ones approved by former members.

## Prevention

- A local tool that runs commands over HTTP needs `Host` and `Origin` checks and a token. See [MCP hygiene](../prevention/mcp-hygiene.md).
- Do not rely on an agent's command allowlist as the only barrier when it reads untrusted content. See [agent sandboxing](../prevention/agent-sandboxing.md).

## Sources

- Advisory text read on 2026-12-11 from OSV for [Hermes Agent](https://api.osv.dev/v1/vulns/GHSA-8hwc-9vw4-p6q9), [Cline Kanban](https://api.osv.dev/v1/vulns/GHSA-33x2-jv8j-4cxv), [Ray](https://api.osv.dev/v1/vulns/GHSA-3pfc-79r8-p8r7), [Open WebUI](https://api.osv.dev/v1/vulns/GHSA-vmv4-587g-282m) and [OpenA2A AIM](https://api.osv.dev/v1/vulns/GHSA-m735-6r63-9h7q).
- [Axios advisory GHSA-wwgw-vggh-5g74](https://github.com/axios/axios/security/advisories/GHSA-wwgw-vggh-5g74), dated 2026-11-24, read 2026-12-11.
- CVE Services records linked in the table, read 2026-12-11. VulnCheck is the CNA for gptme, Axios and context-mode. Postiz is its own CNA.
- npm and PyPI registries, read 2026-12-11. Publish dates and current versions.
- Not opened: the gptme vendor advisory page, the fix commits and pull requests, and the Postiz release notes. The Axios advisory was read through a summarizing fetch, so its conditions are paraphrased.
