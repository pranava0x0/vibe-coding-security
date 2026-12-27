---
id: 2026-12-agent-mcp-records-december-27-jarvis-registry-portabase-dify-emcp-super-agent-party
title: "Five agent and MCP tool records read on 2026-12-27: Dify and super-agent-party without a fixed release; Jarvis Registry, Portabase and EMCP Tools fixed"
date_disclosed: 2026-12-26
last_updated: 2026-12-27
severity: high
status: active
ecosystems: [mcp, ai-agents, docker, wordpress]
tools_affected: ["Jarvis Registry asc0.3.0 before asc0.6.0 (CVE-2026-160207)", "Portabase 1.38.0 before 1.39.3 (CVE-2026-160449)", "Dify 1.20.0 and 1.21.0 (CVE-2026-160079)", "EMCP Tools before 3.23.5 and EMCP Lite before 1.0.20 (CVE-2026-160407)", "super-agent-party 0.4.0 through 0.4.3 (CVE-2026-160136)"]
tags: [cve, batch, research-cna, path-traversal, a2a, federation-credentials, master-key, backup, missing-authentication, mcp, wordpress, no-fixed-release]
---

## TL;DR

Five records published on 2026-12-26 and 2026-12-27 cover agent and MCP tools. Per [the Jarvis Registry advisory](https://github.com/ascending-llc/jarvis-registry/security/advisories/GHSA-3jm5-vwf4-pjwv), a user with the default `a2a-proxy-ops` scope and view access to one federated agent can send requests with the registry's Azure AI Foundry identity to other projects. The reporter did not complete the credential step live. Per [the Portabase advisory](https://github.com/Portabase/portabase/security/advisories/GHSA-gw5v-25xf-j659), an organization manager could obtain the instance master key on instances upgraded from before 1.38 with several organizations. Upgrade both and EMCP Tools. The Dify and super-agent-party records name no fix.

## What happened

The records were read on 2026-12-27. Two vendor advisories were opened. The other three rows are single source, the CNA record.

| Product | Id, published | Score | Affected | Fixed | What the source says |
|---|---|---|---|---|---|
| Jarvis Registry | CVE-2026-160207, VulnCheck 2026-12-26; vendor advisory 2026-12-14 | 8.5 vendor; 8.5 (3.1) and 8.4 (4.0) CNA | asc0.3.0 through asc0.5.24 | asc0.6.0 | the A2A HTTP+JSON proxy appends the caller's path to the agent's address without normalizing it, then attaches the federation's credentials |
| Portabase | CVE-2026-160449, VulnCheck 2026-12-27; vendor advisory 2026-12-26 | 9.6 (3.1) vendor; 8.3 (4.0) and 7.7 (3.1) CNA | 1.38.0 through 1.39.2 | 1.39.3 | restoring a backup encrypted before 1.38 sent the master key to the agent, protected with a key the organization's manager can see |
| Dify | CVE-2026-160079, VulDB 2026-12-26 | 6.9 (4.0), 5.3 (3.1) | 1.20.0 and 1.21.0 | no version named | path traversal in `resolve_binding_path` of the `dify-agent` Execution Bindings component, reachable remotely |
| EMCP Tools, EMCP Lite | CVE-2026-160407, VulnCheck 2026-12-26 | 5.1 (4.0), 5.4 (3.1) | before 3.23.5, before 1.0.20 | 3.23.5, 1.0.20 | the create-post and update-post MCP tools let a WordPress Contributor write protected post meta, storing script in Elementor data "that runs when editors preview drafts" |
| super-agent-party | CVE-2026-160136, VulDB 2026-12-27 | 6.9 (4.0), 7.3 (3.1) | 0.4.0 through 0.4.3 | no version named | missing authentication in the Extension Management API, `py/extensions.py` |

Conditions the vendor advisories state:

- Jarvis Registry: the deployment has an A2A agent imported by an Azure AI Foundry federation (asc0.5.3 or later) or by an AWS Bedrock AgentCore federation in JWT inbound-auth mode. The attacker holds the `a2a-proxy-ops` scope and view access to that agent. The advisory says the scope is granted by default to the user, power-user and admin roles. It says the credential itself is not disclosed and the AgentCore path was assessed from source and not tested live. The reporter did not complete the credential step live.
- Portabase: the instance was upgraded from a version before 1.38, has several organizations and holds backups encrypted before 1.38. An instance first installed with 1.38 or later is not affected. The advisory says "The update does not undo access that has already occurred".

This file's `severity` is `high`. The vendor's 9.6 for Portabase applies to instances upgraded from before 1.38 with several organizations, and the other four rows score 8.5 or lower.

The Portabase advisory page printed no CVE id when read on 2026-12-27. The VulnCheck record of the same day references it.

Both VulDB records say the vendor "was contacted early about this disclosure but did not respond in any way" and that an exploit is public. No source read reports attacks.

## Am I affected?

- You run Jarvis Registry asc0.3.0 through asc0.5.24 with a Foundry federation, or an AgentCore federation in JWT inbound-auth mode, and non-admin users hold `a2a-proxy-ops` and view access to an imported agent.
- You run Portabase 1.38.0 through 1.39.2 on an instance upgraded from before 1.38, with more than one organization.
- You self-host Dify 1.20.0 or 1.21.0. The record lists those two versions and no range.
- A WordPress site runs EMCP Tools below 3.23.5 or EMCP Lite below 1.0.20 and has Contributor accounts.
- You run super-agent-party 0.4.0 through 0.4.3 where other machines can reach it.

## If you are affected

1. Jarvis Registry: upgrade to asc0.6.0. Until then the advisory gives three workarounds. Reject `/proxy/a2a/` requests whose raw path contains `..` or `%2e` at ingress. Remove `a2a-proxy-ops` from non-admin roles. Limit the federation identity's Foundry roles to the projects the registry needs.
2. Jarvis Registry detection, from the advisory: look for log lines beginning `A2A HTTP+JSON proxy:` where `path=` contains `..`.
3. Portabase: update to 1.39.3. If managers you do not fully trust could restore old backups, the advisory says to rotate the master key, regenerate the keys of agents installed before 1.38, then change the database passwords and channel secrets.
4. EMCP Tools: upgrade to 3.23.5, or EMCP Lite to 1.0.20.
5. Dify and super-agent-party: no fixed release is named. Keep them off networks you do not control. This step is this file's advice.

See [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md).

## Prevention

- Give a registry's federation identity only the projects it serves. The Jarvis Registry advisory lists this as a workaround.
- See [MCP hygiene](../prevention/mcp-hygiene.md) and [credential hygiene](../prevention/credential-hygiene.md).

## Sources

- CVE Services records, read 2026-12-27: [CVE-2026-160207](https://cveawg.mitre.org/api/cve/CVE-2026-160207), [CVE-2026-160449](https://cveawg.mitre.org/api/cve/CVE-2026-160449), [CVE-2026-160079](https://cveawg.mitre.org/api/cve/CVE-2026-160079), [CVE-2026-160407](https://cveawg.mitre.org/api/cve/CVE-2026-160407), [CVE-2026-160136](https://cveawg.mitre.org/api/cve/CVE-2026-160136).
- [Jarvis Registry GHSA-3jm5-vwf4-pjwv](https://github.com/ascending-llc/jarvis-registry/security/advisories/GHSA-3jm5-vwf4-pjwv) and [Portabase GHSA-gw5v-25xf-j659](https://github.com/Portabase/portabase/security/advisories/GHSA-gw5v-25xf-j659), each read once through a summarizing fetch on 2026-12-27.
- Not opened: the EMCP advisory GHSA-g5w7-j3xp-gw7g, the VulDB pages, the gist the super-agent-party record references, and every commit and release page. No registry was queried for these five products.
- Listing rows read and not filed: four WPScan records for the Elementor plugin before 4.4.1 (CVE-2026-112225, CVE-2026-112226, CVE-2026-112227, CVE-2026-117595), PwnDrop (CVE-2026-160237), a D-Link camera record.
