---
id: 2026-12-agent-mcp-records-december-28-vibe-kanban-opencoop-ecc-jupyter-mcp-aegra-agent-orchestrator
title: "Ten agent and MCP tool records read on 2026-12-28: Vibe Kanban, OpenCOOP, ECC, Jupyter MCP Server, Aegra and five more"
date_disclosed: 2026-12-27
last_updated: 2026-12-28
severity: high
status: active
ecosystems: [mcp, ai-agents, npm, pypi, claude-code, opencode]
tools_affected: ["vibe-kanban before 0.1.47 (CVE-2026-160695)", "@opencoop/opencode-plugin before 1.15.0 (CVE-2026-160567)", "ecc-universal 1.10.0 before 2.2.2 (CVE-2026-160584)", "jupyter-mcp-server 0.22.1 before 2.2.6 (CVE-2026-160650)", "aegra-cli before 0.14.1 (CVE-2026-160625)", "agent-orchestrator 0.14.0 through 0.14.5 (CVE-2026-160196)", "obsidian-mcp-plugin before 0.13.4 (CVE-2026-160654)", "drawio-mcp-server before 2.6.0 (CVE-2026-160652)", "fastapi-fullstack 0.2.8 before 0.2.23 (CVE-2026-160698)", "model-context-shell through 0.0.8 (CVE-2026-160183)"]
tags: [cve, batch, research-cna, dns-rebinding, missing-authentication, command-injection, hooks, mcp, websocket, insecure-default, no-fixed-release]
---

## TL;DR

Ten records published on 2026-12-27 and 2026-12-28 cover coding-agent and MCP tools. Per [the Vibe Kanban advisory](https://github.com/BloopAI/vibe-kanban/security/advisories/GHSA-6x2m-grfc-8m6f), a web page the user visits while Vibe Kanban before 0.1.47 runs can use DNS rebinding to run commands on the machine. Per [the OpenCOOP advisory](https://github.com/Pajand/opencoop/security/advisories/GHSA-8627-5r8q-pp5p), anyone who reaches `@opencoop/opencode-plugin` before 1.15.0 in host mode can read and write workspace files. Nine of the ten records name a fixed version. The model-context-shell record names none, and the Jupyter MCP Server vendor page lists no patched version beside the record's 2.2.6.

## What happened

The records were read on 2026-12-28. Three vendor advisories were opened. The other seven rows are single source, the CNA record.

| Product | Id, CNA, published | Score | Affected | Fixed, registry date | What the source says |
|---|---|---|---|---|---|
| Vibe Kanban (npm `vibe-kanban`) | CVE-2026-160695, MITRE 2026-12-28; vendor advisory 2026-11-29 | 8.8 (3.1) | 0.1.46 and earlier | 0.1.47, 2026-11-29 | the local API on 127.0.0.1 has no authentication and trusted an Origin that matched the Host header |
| OpenCOOP (npm `@opencoop/opencode-plugin`) | CVE-2026-160567, VulnCheck 2026-12-27; vendor advisory 2026-10-04 | 9.3 (4.0), 9.1 (3.1) CNA; High, no score, vendor | before 1.15.0 | 1.15.0, 2026-10-04 | in host mode the MCP endpoints and `/ui/api` accept calls with no authentication on a `0.0.0.0` listener or the public tunnel |
| ECC (npm `ecc-universal`) | CVE-2026-160584, VulnCheck 2026-12-27 | 7.7 (4.0), 7.5 (3.1) | 1.10.0 before 2.2.2 | 2.2.2, 2026-09-30 | the `mcp-health-check` hook puts an MCP server name into a reconnect command without sanitizing it |
| Jupyter MCP Server (PyPI `jupyter-mcp-server`) | CVE-2026-160650, VulnCheck 2026-12-28; vendor advisory 2026-11-17 | 7.1 CNA; Critical 9.6 vendor | CNA: 0.22.1 before 2.2.6. Vendor page: "<= commit fe0a1d4f0592" | CNA: 2.2.6, 2026-11-17. Vendor page: none listed | the `connect_to_jupyter` MCP tool lets a caller repoint the server at another Jupyter address and token |
| Aegra (PyPI `aegra-cli`) | CVE-2026-160625, VulnCheck 2026-12-27 | 8.7 (4.0), 8.3 (3.1) | before 0.14.1 | 0.14.1, 2026-12-27 | `aegra dev` binds to `0.0.0.0` with `AUTH_TYPE=noop` copied from `.env.example` |
| agent-orchestrator | CVE-2026-160196, VulDB 2026-12-27 | 9.4 (4.0), 9.6 (3.1) | 0.14.0 through 0.14.5 | 0.14.6 per the record | missing authorization in the Terminal Mux WebSocket handler |
| Semantic Notes Vault MCP (`obsidian-mcp-plugin`) | CVE-2026-160654, VulnCheck 2026-12-28 | 8.5 (4.0), 7.8 (3.1) | before 0.13.4 | 0.13.4 per the record | a crafted `.base` file in a shared or synced vault runs JavaScript when an MCP client queries it through the bases tool |
| drawio-mcp-server (npm) | CVE-2026-160652, VulnCheck 2026-12-28 | 5.3 (4.0), 6.3 (3.1) | before 2.6.0 | 2.6.0, 2026-11-29 | the extension WebSocket server on port 3333 checks neither Host nor Origin |
| full-stack-ai-agent-template (PyPI `fastapi-fullstack`) | CVE-2026-160698, MITRE 2026-12-28 | 5.4 (3.1) | 0.2.8 before 0.2.23 per the record's version field | 0.2.23, 2026-11-26 | generated FastAPI RAG applications let authenticated users reach other tenants' sync source credentials and collections, and one status stream needs no authentication |
| model-context-shell | CVE-2026-160183, VulDB 2026-12-27 | 6.9 (4.0), 7.3 (3.1) | 0.0.1 through 0.0.8 | none | OS command injection in `validate_command`. The record says the product is "no longer supported by the maintainer" |

Conditions the opened vendor pages state:

- Vibe Kanban: the server is running, the user keeps a malicious page open long enough for DNS rebinding, and the attacker finds the port, which is random on each start unless set. The fix checks the `Host` header. The advisory says "This can affect your setup": a custom hostname must be added to `VK_ALLOWED_HOSTS`.
- OpenCOOP: the plugin runs in host mode and the listener is reachable. From 1.15.0 the server binds to 127.0.0.1 by default and non-local requests need a token. The advisory lists more hardening in 1.15.1 and 1.15.2.
- Jupyter MCP Server: the vendor page was read once through a summarizing fetch. It printed patched versions "None" on 2026-12-28. The VulnCheck record of the same day names 2.2.6 and references a fix commit and the v2.2.6 release.

Conditions only the CNA records state:

- ECC: the record says an attacker "using prompt injection" triggers a failing MCP call whose server name holds shell metacharacters.
- Aegra: the record's vector is adjacent network. It names `/mcp` among the unauthenticated endpoints.
- agent-orchestrator: both scores require user interaction. Two of the record's reference URLs spell the repository owner `OrchestrInc` and the others `OrchestratorInc`. No registry was queried for this product.
- fastapi-fullstack: the record describes generated applications. No source read says whether upgrading the template changes an application already generated.

Jupyter MCP Server has two earlier files here. [The 2026-11-30 batch](2026-12-mcp-server-advisories-november-30-december-1-jupyter-fix-bypass-codebase-memory-ssh-manager-claw-code.md) gave 2.1.3 as the fixed version for CVE-2026-137189. That version is inside the new record's range.

This file's `severity` is `high`. The CNA scores above 9 apply to OpenCOOP in host mode and to an agent-orchestrator flaw that needs user interaction. The Jupyter MCP Server vendor page gives 9.6 against the CNA's 7.1.

Both VulDB records say an exploit is public. No source read reports attacks.

## Am I affected?

```bash
npm ls -g vibe-kanban @opencoop/opencode-plugin ecc-universal drawio-mcp-server 2>/dev/null
pip show jupyter-mcp-server aegra-cli fastapi-fullstack 2>/dev/null | grep -E '^(Name|Version)'
```

- Vibe Kanban below 0.1.47. If you start it with `npx vibe-kanban`, check which version the cache holds.
- `@opencoop/opencode-plugin` below 1.15.0, run in host mode.
- `ecc-universal` 1.10.0 through 2.2.1.
- `jupyter-mcp-server` 0.22.1 through 2.2.5, per the CNA record.
- `aegra-cli` below 0.14.1, started with `aegra dev` on a shared network.
- An application generated by `fastapi-fullstack` 0.2.8 through 0.2.22 with the RAG feature.
- model-context-shell 0.0.1 through 0.0.8, the versions the record lists.

## If you are affected

1. Vibe Kanban: upgrade with `npx vibe-kanban@latest`, the advisory's instruction. npm's newest was 0.1.48 on 2026-12-28. Until then, stop it when not in use.
2. OpenCOOP: upgrade to 1.15.0 or later. npm's newest was 1.16.0. If you cannot, the advisory says to bind the port to loopback and disable the public tunnel.
3. ECC: upgrade `ecc-universal` to 2.2.2 or later. npm's newest was 2.2.3.
4. Jupyter MCP Server: upgrade to 2.2.6 or later. PyPI's newest was 2.3.4 on 2026-12-28. Do not expose the server's port beyond the machine.
5. Aegra: upgrade to 0.14.1 and set a real `AUTH_TYPE` before running `aegra dev` on a network others share.
6. agent-orchestrator, obsidian-mcp-plugin, drawio-mcp-server: upgrade to the fixed version each record names.
7. fastapi-fullstack: upgrade the template, then compare your generated application's knowledge-base and RAG routes with a fresh one. This step is this file's advice.
8. model-context-shell: remove it. The record names no fix and says the product is unsupported.

See [if your local AI agent was exploited](../playbooks/if-your-local-ai-agent-was-exploited.md).

## Prevention

- A local agent server is reachable from a web page unless it checks the `Host` header, and the `Origin` header for WebSockets. The Vibe Kanban and drawio-mcp-server rows are both this.
- See [MCP hygiene](../prevention/mcp-hygiene.md) and [agent sandboxing](../prevention/agent-sandboxing.md).

## Sources

- CVE Services records, read 2026-12-28: [CVE-2026-160695](https://cveawg.mitre.org/api/cve/CVE-2026-160695), [CVE-2026-160567](https://cveawg.mitre.org/api/cve/CVE-2026-160567), [CVE-2026-160584](https://cveawg.mitre.org/api/cve/CVE-2026-160584), [CVE-2026-160650](https://cveawg.mitre.org/api/cve/CVE-2026-160650), [CVE-2026-160625](https://cveawg.mitre.org/api/cve/CVE-2026-160625), [CVE-2026-160196](https://cveawg.mitre.org/api/cve/CVE-2026-160196), [CVE-2026-160654](https://cveawg.mitre.org/api/cve/CVE-2026-160654), [CVE-2026-160652](https://cveawg.mitre.org/api/cve/CVE-2026-160652), [CVE-2026-160698](https://cveawg.mitre.org/api/cve/CVE-2026-160698), [CVE-2026-160183](https://cveawg.mitre.org/api/cve/CVE-2026-160183).
- [Vibe Kanban GHSA-6x2m-grfc-8m6f](https://github.com/BloopAI/vibe-kanban/security/advisories/GHSA-6x2m-grfc-8m6f), [OpenCOOP GHSA-8627-5r8q-pp5p](https://github.com/Pajand/opencoop/security/advisories/GHSA-8627-5r8q-pp5p) and [Jupyter MCP Server GHSA-rvjm-7hvp-f868](https://github.com/datalayer/jupyter-mcp-server/security/advisories/GHSA-rvjm-7hvp-f868), each read once through a summarizing fetch on 2026-12-28.
- Registry `time` fields, read 2026-12-28: npm `vibe-kanban`, `@opencoop/opencode-plugin`, `ecc-universal`, `drawio-mcp-server`; PyPI `jupyter-mcp-server`, `aegra-cli`, `fastapi-fullstack`.
- Not opened: the vendor advisories for Aegra, obsidian-mcp-plugin, drawio-mcp-server and the template, the VulDB pages, and every commit, pull request and release page.
- Listing rows read and not filed: VoiceMode (CVE-2026-160699), Magic and its MCP module (CVE-2026-160675, CVE-2026-160676), BorgBackup Server (CVE-2026-160636), Apache SkyWalking Python Agent (CVE-2026-157016), dots.ocr (CVE-2026-160205), changedetection.io (CVE-2026-160468), big-AGI (CVE-2026-160187).
