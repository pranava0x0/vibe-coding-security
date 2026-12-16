---
id: 2026-12-agent-and-mcp-records-december-9-10-enclave-sandbox-escapes-metamcp-witsy-context-mode-platformatic-mcp-litellm
title: "Records read on 2026-12-10: Enclave agent sandbox escapes (four scored 10.0), MetaMCP, Witsy with no fix, context-mode, @platformatic/mcp, LiteLLM MCP hub"
date_disclosed: 2026-12-08
last_updated: 2026-12-16
severity: critical
status: active
ecosystems: [npm, pypi, mcp, agent-sandbox]
tools_affected: ["npm `@enclave-vm/core` before 2.19.0 (CVE-2026-129311, CVE-2026-129310, CVE-2026-103934)", "npm `enclave-vm`, every version (CVE-2026-85283, CVE-2026-85282)", "MetaMCP through 2.4.22 (CVE-2026-149102, CVE-2026-149103, CVE-2026-149104)", "Witsy through 3.5.2 (CVE-2026-149091)", "npm `context-mode` before 2.0.0 (CVE-2026-147799, CVE-2026-147796, CVE-2026-147800, CVE-2026-150232)", "npm `@platformatic/mcp` 1.1.0 to before 2.5.3 (CVE-2026-149207)", "LiteLLM 1.81.9 to before 1.89.0 (CVE-2026-147683)"]
tags: [cve, batch, agent-sandbox, sandbox-escape, mcp, authorization-bypass, oauth, prompt-injection, deny-rules, no-fix, renamed-package]
---

## TL;DR

[Enclave's advisory GHSA-7h2h-f5h3-mjg5](https://github.com/agentfront/enclave/security/advisories/GHSA-7h2h-f5h3-mjg5) says a script inside the `@enclave-vm/core` agent sandbox before 2.19.0 could run code in the host process, in the default configuration. Upgrade to 2.19.0 or later. The older package name `enclave-vm` stops at 2.7.0 and has no fixed release. Witsy through 3.5.2 has a code-execution record with no fix named. Upgrade context-mode, `@platformatic/mcp` and LiteLLM.

## What happened

Twelve records from the advisory database's `mcp` and reviewed npm listings, read on 2026-12-10. Each was fetched from CVE Services. Registry versions come from the npm `time` field, read the same day.

| Product | Id | CNA and score | Affected | Fix status |
|---|---|---|---|---|
| Enclave (`@enclave-vm/core`) | CVE-2026-129311 | GitHub, 10.0 (CVSS 4.0) | before 2.19.0 | 2.19.0, on npm since 2026-11-12 |
| Enclave (`@enclave-vm/core`) | CVE-2026-129310 | GitHub, 8.2 (CVSS 4.0) | before 2.19.0 | 2.19.0 |
| Enclave (`@enclave-vm/core`) | CVE-2026-103934 | GitHub, 10.0 (CVSS 4.0) | before 2.15.1 | 2.15.1, on npm since 2026-07-26 |
| Enclave (`enclave-vm`) | CVE-2026-85283 | GitHub, 10.0 (CVSS 3.1) | before 2.15.0 | none under this name. npm's newest is 2.7.0 |
| Enclave (`enclave-vm`) | CVE-2026-85282 | GitHub, 10.0 (CVSS 3.1) | before 2.15.0 | none under this name |
| MetaMCP | CVE-2026-149102 | VulnCheck, 7.6 (CVSS 4.0) | through 2.4.22 | a commit is referenced, no fixed version named |
| MetaMCP | CVE-2026-149103 | VulnCheck, 2.3 (CVSS 4.0) | through 2.4.22 | same |
| MetaMCP | CVE-2026-149104 | VulnCheck, 5.3 (CVSS 4.0) | through 2.4.22 | same |
| Witsy | CVE-2026-149091 | VulnCheck, 8.7 (CVSS 4.0) | through 3.5.2 | none named |
| context-mode | CVE-2026-147799 | VulnCheck, 7.2 (CVSS 4.0) | before 2.0.0 | 2.0.0, on npm since 2026-11-04 |
| `@platformatic/mcp` | CVE-2026-149207 | VulnCheck, 8.6 (CVSS 4.0) | 1.1.0 to before 2.5.3 | 2.5.3, on npm since 2026-10-05 |
| LiteLLM | CVE-2026-147683 | VulnCheck, 6.9 (CVSS 4.0) | 1.81.9 to before 1.89.0 | 1.89.0, on PyPI since 2026-06-13 |

**Enclave.** The records describe Enclave as "a secure JavaScript sandbox designed for safe AI agent code execution". Four of the five say a sandboxed script could reach the host process and run code there. The advisory text for CVE-2026-129311, read on [OSV](https://api.osv.dev/v1/vulns/GHSA-7h2h-f5h3-mjg5), says this was "confirmed with the full default pipeline at all four security levels". CVE-2026-129310 is a host crash on Node.js 24 that needs no hostile script. The records were published on 2026-12-08, after the fixes reached npm.

OSV lists the package for CVE-2026-85283 and CVE-2026-85282 as `enclave-vm`, fixed in 2.15.0. npm's `enclave-vm` stops at 2.7.0, published 2026-01-09, and its repository field points at the same `agentfront/enclave` repository. `@enclave-vm/core` has 2.15.0, published 2026-07-18. So `enclave-vm` has no release that carries any of these fixes.

**MetaMCP.** The records say an authenticated user can create an API key bound to another user, then use it to "invoke their MCP tools, and obtain forwarded downstream bearer tokens and environment secrets" (CVE-2026-149102). Two lower-scored records cover reading other accounts' tool lists, and reading or clearing the instance's server logs. All three reference issue 387 and one commit. No source read names a release that contains the commit.

**Witsy.** The record says an attacker "controlling model output" can make a rendered HTML artifact call the desktop app's internal API, "to execute code and read or write files". It names a malicious provider or indirect prompt injection as the route. Its references are an issue and source lines at v3.5.2. No fix is referenced.

**context-mode.** The record says the MCP server's command deny check skipped the project's `.claude/settings.json` and `.claude/settings.local.json` deny rules when `CLAUDE_PROJECT_DIR` was unset. It lists "non-Claude Code hosts, after a /ctx-upgrade respawn, or when the server is launched directly". npm's `latest` is 2.2.12.

**`@platformatic/mcp`.** The record says the OAuth callback appended the access token to an unvalidated `redirect_uri`, so a crafted authorize link could send a victim's token to an attacker's URL. The vendor advisory is GHSA-2895-p8wj-5w38. The database listing row prints GHSA-3gq7-wc7v-hqjg for the same CVE.

**LiteLLM.** The record says `/public/mcp_hub` let an unauthenticated caller list registered MCP servers with their internal target URLs. It references vendor advisory GHSA-28j3-9x3h-556f.

## Am I affected?

- `npm ls @enclave-vm/core enclave-vm` in any project that runs model-written code. Either name below the versions in the table is affected.
- For MetaMCP, any multi-user instance at 2.4.22 or below is inside the records' range.
- For Witsy, any install at 3.5.2 or below.
- `npm ls context-mode @platformatic/mcp`, and `pip show litellm` on a LiteLLM proxy.

## If you are affected

1. Enclave: upgrade `@enclave-vm/core` to 2.19.0 or later. 2.21.4 is current. If you depend on `enclave-vm`, change the dependency to `@enclave-vm/core`.
2. MetaMCP: limit accounts to people you trust until a release names the fix. Rotate downstream tokens if an untrusted user had an account.
3. Witsy: no fix is named. Do not connect it to providers or content you do not trust while it can run code or MCP servers.
4. context-mode: upgrade to 2.0.0 or later.
5. `@platformatic/mcp`: upgrade to 2.5.3 or later.
6. LiteLLM: upgrade to 1.89.0 or later. PyPI's highest version is 1.113.1.
7. No source read reports exploitation of any of these.

## Prevention

- Do not use an in-process JavaScript sandbox as the only boundary around model-written code. See [agent sandboxing](../prevention/agent-sandboxing.md).
- Check that deny rules still apply when an MCP server runs outside the host it was written for. See [MCP hygiene](../prevention/mcp-hygiene.md).

## Update 2026-12-16: three more context-mode records, same fix

VulnCheck has four records for npm `context-mode`, each fixed in 2.0.0. Three were published on 2026-12-09 and one on 2026-12-15. The file above carried one.

| CVE | Published | CVSS 4.0 (CNA) | Range | Record title |
|---|---|---|---|---|
| CVE-2026-147799 | 2026-12-09 | 7.2 | before 2.0.0 | Command Deny Policy Bypass via Unset CLAUDE_PROJECT_DIR |
| [CVE-2026-147796](https://cveawg.mitre.org/api/cve/CVE-2026-147796) | 2026-12-09 | 6.8 | 1.0.164 before 2.0.0 | Project Containment Bypass via Project-Local permissions.allow Read Rule |
| [CVE-2026-147800](https://cveawg.mitre.org/api/cve/CVE-2026-147800) | 2026-12-09 | 7.2 | before 2.0.0 | Persistent Prompt Injection via Session Rule and Error Replay |
| [CVE-2026-150232](https://cveawg.mitre.org/api/cve/CVE-2026-150232) | 2026-12-15 | 7.2 | before 2.0.0 | Command Deny Policy Bypass via Shell Syntax in ctx_execute |

CVE-2026-147796 says a repository that ships a project-local `.claude/settings.json` or `.claude/settings.local.json` with a wide `permissions.allow` Read rule lets `ctx_execute_file` return files outside the workspace. CVE-2026-147800 says repository content can be stored and replayed to the agent as project rules on every compaction and session resume. CVE-2026-150232 says the `ctx_execute`, `ctx_execute_file` and `ctx_batch_execute` tools match deny rules against the raw command text, so shell syntax such as quoting or wrapper commands runs a denied command.

The [npm registry](https://registry.npmjs.org/context-mode) dates 2.0.0 2026-11-04. Its `latest` tag was 2.2.21, published 2026-12-16, when read that day. The upgrade step is unchanged: 2.0.0 or later.

## Sources

- CVE Services records for CVE-2026-147796, CVE-2026-147800 and [CVE-2026-150232](https://cveawg.mitre.org/api/cve/CVE-2026-150232), and the npm registry `time` field for `context-mode`, read 2026-12-16.
- CVE Services records for the twelve ids (`cveawg.mitre.org/api/cve/<id>`), read 2026-12-10. GitHub CNA for the five Enclave ids, published 2026-12-08. VulnCheck for the other seven, published 2026-12-08 to 2026-12-10.
- [OSV copy of GHSA-7h2h-f5h3-mjg5](https://api.osv.dev/v1/vulns/GHSA-7h2h-f5h3-mjg5) and the OSV records for the other four Enclave advisories, read 2026-12-10. Package names and fixed versions.
- npm registry `time` fields for [`@enclave-vm/core`](https://registry.npmjs.org/@enclave-vm%2fcore), [`enclave-vm`](https://registry.npmjs.org/enclave-vm), [`@platformatic/mcp`](https://registry.npmjs.org/@platformatic%2fmcp) and [`context-mode`](https://registry.npmjs.org/context-mode), read 2026-12-10.
- [Advisory database `mcp` listing](https://github.com/advisories?query=mcp+sort%3Apublished-desc), read 2026-12-10.
- Not opened: the vendor advisory pages, the MetaMCP and Witsy issues, and the fix commits.
- `pypi.org/simple/litellm/`, read 2026-12-10: upload dates.
- `status` is `active` because Witsy, MetaMCP and `enclave-vm` have no fixed release named.
