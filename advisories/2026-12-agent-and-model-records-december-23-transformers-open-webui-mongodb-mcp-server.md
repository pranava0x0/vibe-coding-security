---
id: 2026-12-agent-and-model-records-december-23-transformers-open-webui-mongodb-mcp-server
title: "Four records of 2026-12-23: Transformers model loading runs code without `trust_remote_code`, Open WebUI chat link XSS, MongoDB MCP Server export reads"
date_disclosed: 2026-12-23
last_updated: 2026-12-24
severity: high
status: patched
ecosystems: [pypi, npm, python, mcp, huggingface, open-webui, mongodb]
tools_affected: ["transformers (PyPI) before 5.10.1 (CVE-2026-10614) and before 5.12.0 (CVE-2026-12499)", "open-webui 0.6.16 to before 0.12.4 (CVE-2026-154691)", "mongodb-mcp-server, @mongodb-js/mcp-cli and @mongodb-js/mcp-tools-mongodb 3.0.0 to before 3.6.0, HTTP transport with more than one user (CVE-2026-159017)"]
tags: [cve, batch, transformers, huggingface, model-loading, trust-remote-code, open-webui, xss, session-token, mcp, mcp-server, mongodb, missing-authorization, db-published-later, patched]
---

## TL;DR

Four CVE records published on 2026-12-23 cover tools this audience runs. Every one has a fixed release on its registry. Per [CVE-2026-10614](https://cveawg.mitre.org/api/cve/CVE-2026-10614), loading a model repository with `transformers` before 5.10.1 runs code from the repository with `trust_remote_code` set to False. Per [CVE-2026-154691](https://cveawg.mitre.org/api/cve/CVE-2026-154691), a crafted chat link gives an attacker a signed-in Open WebUI user's session token on 0.6.16 to before 0.12.4. Upgrade each package to the version in the table.

## What happened

| Product | Id, CNA, published | Score | Affected | Fixed, registry date | What the record says |
|---|---|---|---|---|---|
| `transformers` | CVE-2026-10614, huntr, 2026-12-23 | 7.8 | before 5.10.1 | 5.10.1, PyPI 2026-06-03 | the `sparsity_config.format` field of a repository's `config.json` reaches a plugin loader, so `AutoModelForCausalLM.from_pretrained` runs a file the repository names, "even with `trust_remote_code` set to False" |
| `transformers` | CVE-2026-12499, huntr, 2026-12-23 | 7.8 | before 5.12.0 | 5.12.0, PyPI 2026-06-12 | `generate()` with `custom_generate` set to a local directory imports and runs `custom_generate/generate.py` without `trust_remote_code` |
| Open WebUI | CVE-2026-154691, GitHub, 2026-12-23 | 8.1 | 0.6.16 to before 0.12.4 | 0.12.4, PyPI 2026-10-25 | the chat Input Variables form lets script run in the Open WebUI origin when a signed-in user opens a crafted chat link. Shared prompts, model suggestions and cloned shared chats reach the same form |
| MongoDB MCP Server | CVE-2026-159017, MongoDB, 2026-12-23 | 7.1 (CVSS 4.0), 6.5 (CVSS 3.1) | 3.0.0 to before 3.6.0 | 3.6.0, npm 2026-12-15 | on an HTTP transport instance that users share, any user can list and read data another user exported |

The records were read on 2026-12-24.

Both `transformers` records score 7.8 with a local vector that needs user interaction: the victim loads a model repository or directory the attacker controls. The record for CVE-2026-10614 names 5.9.0 in its description and gives a range of before 5.10.1.

The MongoDB record lists three npm packages and the Docker image `mongodb/mongodb-mcp-server`, each 3.0.0 to before 3.6.0. Its only reference is the v3.6.0 release.

PyPI's newest versions when read: `transformers` 5.27.1 and `open-webui` 0.14.3. npm `latest` for `mongodb-mcp-server` is 3.6.0.

## Am I affected?

- `pip show transformers` reports a version below 5.12.0 and you load model repositories you did not write.
- `pip show open-webui` reports 0.6.16 to below 0.12.4, or your Open WebUI image is in that range.
- You run MongoDB MCP Server 3.0.0 to below 3.6.0 over HTTP for more than one user. A single-user stdio setup is outside the record's description.

## If you are affected

1. Upgrade `transformers` to 5.12.0 or later. An agent or notebook that loaded an untrusted model repository on an older version may have run that repository's code with your user's access. Rotate the credentials that process could read.
2. Upgrade Open WebUI to 0.12.4 or later. If users opened chat links from outside before the upgrade, sign them out and rotate their API keys.
3. Upgrade MongoDB MCP Server to 3.6.0 and treat exports made on a shared instance as read by its other users.

The rotation and sign-out steps, and the advice on exports, are cautions and are not in the records.

See [if your local AI agent was exploited](../playbooks/if-your-local-ai-agent-was-exploited.md).

## Prevention

- Treat a model repository as code. Load models from publishers you have checked, in a process without cloud or Git credentials.
- Do not share one MCP server instance between users unless the server documents per-user isolation.
- See [MCP hygiene](../prevention/mcp-hygiene.md).

## Sources

- CVE Services records [CVE-2026-10614](https://cveawg.mitre.org/api/cve/CVE-2026-10614), [CVE-2026-12499](https://cveawg.mitre.org/api/cve/CVE-2026-12499), [CVE-2026-154691](https://cveawg.mitre.org/api/cve/CVE-2026-154691) and [CVE-2026-159017](https://cveawg.mitre.org/api/cve/CVE-2026-159017), read 2026-12-24.
- PyPI simple indexes for [transformers](https://pypi.org/simple/transformers/) and [open-webui](https://pypi.org/simple/open-webui/), and the [npm registry record for mongodb-mcp-server](https://registry.npmjs.org/mongodb-mcp-server), read 2026-12-24.
- [GitHub Advisory Database, `mcp` listing](https://github.com/advisories?query=mcp+sort%3Apublished-desc), read 2026-12-24.
- [HOL, "Forgejo Actions Unpatched Exploit Hits Codeberg Repo"](https://hol.org/blog/forgejo-actions-unpatched-exploit), whose news list named the Transformers and Open WebUI ids.
- Not opened: the huntr reports, the Open WebUI vendor advisory, the MongoDB release page. Each row is single source: its CNA record. X, Bluesky and Reddit were not covered.
