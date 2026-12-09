---
id: 2026-12-agent-and-stack-records-december-8-9-aio-sandbox-auth-bypass-mobile-mcp-frontmcp-kserve-clearml-db-gpt-stable-baselines3-qlib
title: "Records read on 2026-12-09: AIO Sandbox auth bypass with no fix, Mobile MCP, FrontMCP, KServe, ClearML, DB-GPT, llm-d-router, Stable Baselines3 and Qlib 0-days"
date_disclosed: 2026-12-08
last_updated: 2026-12-09
severity: critical
status: active
ecosystems: [mcp, npm, pypi, kubernetes, agent-sandbox, machine-learning]
tools_affected: ["AIO Sandbox through 1.11.0 (CVE-2026-147579)", "npm `@mobilenext/mobile-mcp` before 0.0.51 (CVE-2026-108391)", "npm `frontmcp` before 1.5.7 (CVE-2026-67534)", "KServe through 0.21.0 (CVE-2026-147437)", "PyPI `clearml` before 2.4.0 (CVE-2026-147433)", "DB-GPT 0.8.0 through 0.8.3 (CVE-2026-147354)", "llm-d-router 0.4.0 through 1.1.0 (CVE-2026-147571)", "Stable Baselines3 (four ZDI 0-day pages)", "Microsoft Qlib (three ZDI 0-day pages)"]
tags: [cve, batch, agent-sandbox, auth-bypass, mcp, path-traversal, ssrf, model-loading, deserialization, zdi, zero-day, no-fix, vendor-disputes]
---

## TL;DR

[VulnCheck's record CVE-2026-147579](https://cveawg.mitre.org/api/cve/CVE-2026-147579) says an unauthenticated remote attacker can skip the API-key check of AIO Sandbox through 1.11.0, read files and get a root shell. No fixed version is named. Do not expose an AIO Sandbox port to any network you do not control. Upgrade Mobile MCP, FrontMCP and the ClearML SDK. ZDI published seven 0-day pages on Stable Baselines3 and Microsoft Qlib with no fix. On the three pages read, the vendors disputed or declined the reports.

## What happened

Nine items from the advisory database listings and the ZDI index, read on 2026-12-09. Each CVE record was fetched from CVE Services.

| Product | Id | CNA and score | Affected | Fix status |
|---|---|---|---|---|
| AIO Sandbox (`agent-infra/sandbox`) | CVE-2026-147579 | VulnCheck, 9.3 (CVSS 4.0), 9.8 (CVSS 3.1) | through 1.11.0 | none named |
| Mobile MCP (`@mobilenext/mobile-mcp`) | CVE-2026-108391 | GitHub, 8.7 | before 0.0.51 | 0.0.51, on npm since 2026-04-05 |
| FrontMCP (`frontmcp`) | CVE-2026-67534 | GitHub, 8.4 | before 1.5.7 | 1.5.7, on npm since 2026-07-26 |
| KServe | CVE-2026-147437 | VulnCheck, 7.1 | through 0.21.0 | none named |
| ClearML Python SDK (`clearml`) | CVE-2026-147433 | VulnCheck, 5.1 | before 2.4.0 | 2.4.0, on PyPI since 2026-12-08 |
| DB-GPT | CVE-2026-147354 | VulDB, 6.9 | 0.8.0 through 0.8.3 | pull request not merged, per the record |
| llm-d-router | CVE-2026-147571 | VulnCheck, 6.9 | 0.4.0 through 1.1.0 | none named |
| Stable Baselines3 | ZDI-26-1215 to ZDI-26-1218 | ZDI, 7.8 each | not stated | none. Vendor disputes (one page read) |
| Microsoft Qlib | ZDI-26-1211 to ZDI-26-1213 | ZDI, 7.8 each | not stated | none. Vendor declined or disputed (two pages read) |

**AIO Sandbox.** The record names protected endpoints for file download and a shell, and says the attacker ends with "a gem user shell with passwordless sudo to root". [Issue 261](https://github.com/agent-infra/sandbox/issues/261) in the vendor repository was opened on 2026-12-08, is open, and has no maintainer reply. Its author says a fix was sent privately two weeks earlier. The record's references include reproduction material, which this file does not link.

**Mobile MCP.** [The record](https://cveawg.mitre.org/api/cve/CVE-2026-108391) says starting the server in SSE mode with `--port` binds to `0.0.0.0` with no authentication "while the log indicates localhost". Anyone on the same network can call the server's tools on attached mobile devices. "The default stdio transport is not affected." npm's `latest` is 1.0.21.

**FrontMCP.** [The record](https://cveawg.mitre.org/api/cve/CVE-2026-67534) says `frontmcp install <source>` reads a fetched package's manifest without validating its `name`, so files the developer can write are overwritten "before any prompt". npm's `latest` is 1.15.2.

**KServe.** [The record](https://cveawg.mitre.org/api/cve/CVE-2026-147437) says an attacker who controls a `TrainedModel` storage bucket can write outside the model directory and overwrite other models' files on the shared volume. It references pull request 5714 and an Ada Logics audit of Kubeflow. PyPI's newest stable `kserve` is 0.21.0, with 0.22.0rc0 from 2026-11-28. No source read says the release candidate has the fix.

**ClearML.** [The record](https://cveawg.mitre.org/api/cve/CVE-2026-147433) says a user with configuration write access can store include directives. When another user or a ClearML agent loads the configuration, the SDK makes HTTP requests and reads local files.

**DB-GPT.** [The record](https://cveawg.mitre.org/api/cve/CVE-2026-147354) describes improper authentication in the Agent API through the `user-id` argument, and says "The pull request to fix this issue awaits acceptance." PyPI's newest `dbgpt` is 0.8.2 from 2026-08-26. The record lists 0.8.3, which PyPI does not have.

**llm-d-router.** [The record](https://cveawg.mitre.org/api/cve/CVE-2026-147571) says the routing sidecar's `--enable-ssrf-protection` "defaults to false". An unauthenticated client that reaches the sidecar port can make the decode pod send requests to internal services. The record references a commit tagged `related` and `patch`. No fixed version is named.

**Stable Baselines3.** [ZDI-26-1218](https://www.zerodayinitiative.com/advisories/ZDI-26-1218/) describes deserialization of untrusted data in `BaseModel.load`, which runs code when a user opens a crafted file. ZDI's timeline says it reported on 2026-06-18 and that on 2026-11-04 "the vendor communicated that the reported behavior was not a vulnerability". The index lists three sibling pages for `load_from_pkl`, `VecNormalize` and `json_to_data`. PyPI's newest release is 2.9.2 from 2026-10-26.

**Qlib.** [ZDI-26-1213](https://www.zerodayinitiative.com/advisories/ZDI-26-1213/) covers deserialization in the `Serializable` class, and [ZDI-26-1212](https://www.zerodayinitiative.com/advisories/ZDI-26-1212/) covers template injection in the `qrun` command. ZDI says Microsoft answered that one "did not meet the bar for immediate servicing" and the other "was not a security vulnerability". The index lists a third page on the expression parser. PyPI's newest `pyqlib` is 0.9.7 from 2025-08-15.

## Am I affected?

- **AIO Sandbox.** Any instance at 1.11.0 or below is inside the record's range. Check which networks can reach its port.
- **Mobile MCP.** `npm ls @mobilenext/mobile-mcp`, and whether you start it with `--port`.
- **FrontMCP.** `npm ls frontmcp`, and whether you ran `frontmcp install` on a package you did not write.
- **KServe.** Clusters at 0.21.0 or below where different teams' models share a model volume.
- **ClearML.** `pip show clearml`. Shared projects where others can write configuration objects.
- **DB-GPT and llm-d-router.** Instances whose API or sidecar port is reachable by clients you do not control.
- **Stable Baselines3 and Qlib.** Anyone who loads model files, pickles or workflow configuration from a source they do not control.

## If you are affected

- AIO Sandbox: put it behind a network boundary only your own agent can cross. Assume files in an exposed instance were readable.
- Mobile MCP: upgrade to 0.0.51 or later, or use the stdio transport.
- FrontMCP: upgrade to 1.5.7 or later.
- ClearML: upgrade to 2.4.0.
- KServe: limit who can create `TrainedModel` resources and which buckets they may reference, until a release names the fix.
- llm-d-router: set `--enable-ssrf-protection` and restrict the sidecar port to the gateway.
- Stable Baselines3 and Qlib: load only files you produced. ZDI's mitigation is to "restrict interaction with the product".

## Prevention

- Bind agent sandboxes and MCP servers to loopback. See [MCP hygiene](../prevention/mcp-hygiene.md) and [agent sandboxing](../prevention/agent-sandboxing.md).
- Treat a model file as code. Load third-party models in a container with no credentials.

## Sources

- CVE Services records for the seven CVE ids, linked above, read 2026-12-09. Descriptions, ranges, scores and references.
- [OSV: GHSA-7fcv-4hr6-54fw](https://api.osv.dev/v1/vulns/GHSA-7fcv-4hr6-54fw), read 2026-12-09. The Mobile MCP vendor advisory text.
- [agent-infra/sandbox issue 261](https://github.com/agent-infra/sandbox/issues/261), read through a summarizing fetch on 2026-12-09.
- [ZDI published advisories index](https://www.zerodayinitiative.com/advisories/published/), read 2026-12-09, and the three ZDI pages linked above. The other four ZDI pages were read as index rows only.
- GitHub Advisory Database listings for [`mcp`](https://github.com/advisories?query=mcp+sort%3Apublished-desc) and [`agent`](https://github.com/advisories?query=agent+sort%3Apublished-desc), read 2026-12-09.
- `registry.npmjs.org` and `pypi.org/simple/` for each package named, read 2026-12-09.
- Not opened: the vendor advisory pages on GitHub for Mobile MCP and FrontMCP, the KServe and DB-GPT pull requests, the llm-d-router commit and the VulnCheck advisory pages.
