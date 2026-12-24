---
id: 2026-12-google-agent-mesh-five-cves-allowed-tools-bypass-upstream-credential-exposure-fixed-0-3-0
title: "Google Agent Mesh 0.1.0-rc.9 through 0.2.0: five CVEs bypass `allowed_tools`, expose upstream credentials and mint tokens for other destinations; fixed in 0.3.0"
date_disclosed: 2026-12-23
date_fixed: 2026-11-27
last_updated: 2026-12-24
severity: high
status: patched
ecosystems: [go, mcp, a2a, agent-mesh, google]
tools_affected: ["google/agentmesh 0.1.0-rc.9 to before 0.3.0", "MCP servers behind an Agent Mesh node whose callers are limited by `allowed_tools`", "upstream credentials and cloud tokens brokered by the `agentmesh-node` sidecar", "Agent Mesh control planes that issue border JWTs through `POST /sts/token`"]
tags: [cve, mcp, a2a, agent-mesh, google, authorization-bypass, header-spoofing, json-parsing-differential, credential-exposure, missing-authentication, token-audience, cna-google, db-published-later, patched]
---

## TL;DR

Google published five CVE records for Agent Mesh on 2026-12-23, scored 7.1 to 8.6, covering `github.com/google/agentmesh` 0.1.0-rc.9 to before 0.3.0. Per [CVE-2026-158226](https://cveawg.mitre.org/api/cve/CVE-2026-158226) and CVE-2026-158227, a caller limited to some MCP tools can call others. Per CVE-2026-158228, a local process or in-cluster peer that holds a Biscuit for an egress destination can read the upstream credential the sidecar brokers for it. The Go module proxy dates 0.3.0 2026-11-27. Upgrade to 0.3.0 or later and rotate the static secrets the node held.

## What happened

All five records are from the Google CNA and were read on 2026-12-24. Each gives the range "0.1.0-rc.9" to before "0.3.0" and references the v0.3.0 release. Scores are the CNA's CVSS 4.0 scores.

| Id | Score | What the record says | Fix in 0.3.0, per the record |
|---|---|---|---|
| CVE-2026-158226 | 8.6 | with a non-empty `X-Mesh-Mcp-Tool` header, the node checks `allowed_tools` against the header and skips the JSON-RPC body, so a caller names an allowed tool in the header and calls another in the body | the header is ignored and the tool is read only from the body |
| CVE-2026-158229 | 8.6 | when an egress destination pins no audience, `POST /sts/token` accepts the caller's audience, so an enrolled node can mint a border JWT that another destination's cloud IAM trust policy accepts | the audience comes only from egress policy |
| CVE-2026-158227 | 7.6 | the node parses MCP JSON-RPC with case-insensitive, last-duplicate-wins rules and forwards the raw bytes, so a case-sensitive backend can run a tool the policy check did not see | strict, case-sensitive parsing that rejects duplicate keys |
| CVE-2026-158230 | 7.6 | `POST /sts/token` ignored storage errors when reading egress destinations and skipped the `served_by` and audience checks | fails closed with HTTP 500 |
| CVE-2026-158228 | 7.1 | the `agentmesh-node` sidecar's `/ext_authz`, gRPC and `/oauth/token` endpoints did not authenticate the caller as a trusted gateway and returned the brokered upstream credential to any caller with a Biscuit for that destination | credentials are returned only over the Unix socket or to a verified mTLS client certificate |

CVE-2026-158226 and CVE-2026-158227 need a caller that already holds a task-attenuated Biscuit. CVE-2026-158228 needs a Biscuit authorized for the egress destination. CVE-2026-158229 needs an enrolled node authorized for a destination with no broker.

The Go module proxy lists v0.2.0 (2026-11-02), v0.3.0 (2026-11-27) and v0.4.0 for `github.com/google/agentmesh`. The records were published 26 days after the fixed tag.

Each record references a vendor advisory on the repository: GHSA-qp8f-gxq7-x6h9, GHSA-g9hr-vm84-pjjr, GHSA-2g97-3v45-p9f4, GHSA-gwq9-733j-cg85 and GHSA-g2j8-hmvc-5r3x. Those pages were not opened.

The [file of 2026-09-04](2026-10-google-agent-mesh-sam-unauthenticated-libp2p-ingress-open-oidc-enrollment-mesh-wide-mcp-tool-execution.md) covers the alpha releases. An install updated for it can still be inside this range.

## Am I affected?

- Your `go.mod`, image tag or binary is `github.com/google/agentmesh` from v0.1.0-rc.9 through v0.2.0.
- You rely on `allowed_tools` task rules to limit which MCP tools an agent can call.
- The node brokers static secrets or cloud tokens for egress destinations, and other processes or pods can reach the sidecar's endpoints.

## If you are affected

1. Upgrade the nodes and the control plane to v0.3.0 or later.
2. After the upgrade, the sidecar returns credentials only over the Unix socket set with `--socket-path` or to an mTLS client verified with `--tls-ca`, per CVE-2026-158228. Check that your gateway uses one of them.
3. Rotate static secrets held in the node secrets directory if untrusted processes or pods could reach the sidecar on an affected version.
4. Review MCP tool calls made through the mesh on affected versions for tools outside each task's `allowed_tools`.

Steps 3 and 4, and the check in step 2, are cautions and are not in the records.

See [MCP hygiene](../prevention/mcp-hygiene.md).

## Prevention

- Do not treat a tool allowlist at a proxy as the only control. Give each backend MCP server credentials scoped to what its tools need.
- Keep sidecar endpoints off shared networks.

## Sources

- CVE Services records [CVE-2026-158226](https://cveawg.mitre.org/api/cve/CVE-2026-158226), [CVE-2026-158227](https://cveawg.mitre.org/api/cve/CVE-2026-158227), [CVE-2026-158228](https://cveawg.mitre.org/api/cve/CVE-2026-158228), [CVE-2026-158229](https://cveawg.mitre.org/api/cve/CVE-2026-158229) and [CVE-2026-158230](https://cveawg.mitre.org/api/cve/CVE-2026-158230), Google CNA, published 2026-12-23, read 2026-12-24.
- [Go module proxy version list for github.com/google/agentmesh](https://proxy.golang.org/github.com/google/agentmesh/@v/list) and the `.info` files for v0.2.0 and v0.3.0, read 2026-12-24.
- [GitHub Advisory Database, `agent` listing](https://github.com/advisories?query=agent+sort%3Apublished-desc), read 2026-12-24. Where the sweep found the rows.
- Single source: the vendor CNA. The vendor advisory pages, the commits and the release page were not opened. X, Bluesky and Reddit were not covered.
