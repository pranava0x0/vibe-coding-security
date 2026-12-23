---
id: 2026-12-agent-and-mcp-records-december-21-23-aws-serverless-mcp-tidewave-flowise-agent-sandbox-better-auth
title: "Seven agent and MCP records read on 2026-12-23: AWS Serverless MCP Server, Tidewave for Rails, Flowise, Agent Sandbox, mcp-shell-server, chrome-devtools-axi, better-auth"
date_disclosed: 2026-12-21
last_updated: 2026-12-23
severity: high
status: active
ecosystems: [pypi, npm, rubygems, mcp, aws, kubernetes]
tools_affected: ["awslabs.aws-serverless-mcp-server before 0.2.5", "tidewave gem (Tidewave for Rails) 0.2.0 before 0.9.2", "Flowise 3.1.0 through 3.1.4", "Agent Sandbox operator (Red Hat build)", "mcp-shell-server before 1.1.2", "chrome-devtools-axi before 0.1.27", "better-auth 1.2.6-beta.8 before 1.7.16"]
tags: [cve, cve-batch, mcp-server, prompt-injection, insecure-default, dns-rebinding, agent-sandbox, aws-bulletin, no-fix]
---

## TL;DR

Four of these records were published on 2026-12-21 and 2026-12-22, and three older ones (2026-12-01 and 2026-12-11) were on the listings read on 2026-12-23. [AWS bulletin 2026-237-AWS](https://aws.amazon.com/security/security-bulletins/2026-237-aws/) says an actor who controls content the agent processes might create IAM roles in your account through AWS Serverless MCP Server before 0.2.5. Tidewave for Rails before 0.9.2 allowed remote access by default, per [VulnCheck's record](https://cveawg.mitre.org/api/cve/CVE-2026-158256). Flowise 3.1.0 through 3.1.4 returns MCP tokens from public chatflows, and the record lists no fix. Upgrade the five packages with a fix, and take Flowise and the Agent Sandbox router off untrusted networks.

## The records

All records were read from CVE Services on 2026-12-23. Registry dates are from PyPI, npm and RubyGems on the same day.

| Product | CVE | CNA, published | Score | Affected | Fixed |
|---|---|---|---|---|---|
| AWS Serverless MCP Server | CVE-2026-155803 | AWS, 2026-12-21 | 8.4 (CVSS 4.0) | before 0.2.5 | 0.2.5, PyPI 2026-12-21 |
| Tidewave for Rails | CVE-2026-158256 | VulnCheck, 2026-12-22 | 8.7 (CVSS 4.0) | 0.2.0 before 0.9.2 | 0.9.2, RubyGems 2026-12-22 |
| Flowise | CVE-2026-158234 | VulnCheck, 2026-12-22 | 8.7 (CVSS 4.0) | 3.1.0 through 3.1.4 | none |
| Agent Sandbox (Red Hat build) | CVE-2026-158192 | Red Hat, 2026-12-22 | 9.9 (CVSS 3.1) | "Affected", no version | none listed |
| mcp-shell-server | CVE-2026-85735 | GitHub, 2026-12-11 | 7.7 (CVSS 4.0) | before 1.1.2 | 1.1.2, PyPI 2026-07-18 |
| chrome-devtools-axi | CVE-2026-102343 | GitHub, 2026-12-11 | 8.3 (CVSS 3.1) | before 0.1.27 | 0.1.27, npm 2026-07-22 |
| better-auth | CVE-2026-141323 | VulnCheck, 2026-12-01 | 6.9 (CVSS 4.0) | 1.2.6-beta.8 before 1.7.16, and 1.8.0-beta.0 before 1.8.0-beta.5 | 1.7.16, npm 2026-11-03 |

**AWS Serverless MCP Server.** The bulletin says the flaw is in the web application deployment tool. An actor "who controls content the agent processes" might create resources, "including IAM roles, in the user's AWS account", and might change the CloudFront Function that serves the deployed site. It affects servers started with `--allow-write`, "which the README's recommended configuration enables". The bulletin says: "Upgrading does not change resources that were already deployed."

**Tidewave for Rails.** [The record](https://cveawg.mitre.org/api/cve/CVE-2026-158256) says `allow_remote_access` defaulted to true. An unauthenticated attacker on the network who can reach a Rails development server bound to a non-loopback interface can call Tidewave's MCP tools, including `project_eval`, and run Ruby code. VulnCheck's vector is adjacent-network.

**Flowise.** [The record](https://cveawg.mitre.org/api/cve/CVE-2026-158234) says an unauthenticated request for a public chatflow returns MCP bearer tokens, CustomMCP configurations and authentication headers in `flowData`. Its references are a researcher's gist and source lines, with no fix commit. The range ends at 3.1.4. The project's archive status and last release are in [the Flowise file](2026-11-flowise-cve-2026-130796-mcp-server-token-disclosure-no-fix-project-archived-supergateway-nocodb-hyperframes.md).

**Agent Sandbox.** [Red Hat's record](https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-158192.json) rates it Important. The description says a source review found possible unauthenticated cross-namespace access through the router. "In the reviewed allow-all configuration, a caller able to reach the router can name another tenant's sandbox and proxy requests into it, including sandbox process-execution requests." Red Hat's statement says the audit "did not execute the code against a cluster". It adds: "Network reachability and the deployed authorization mode must be verified." The record's title describes RBAC role aggregation and its description describes the router. The record lists one Red Hat package as "Affected" and no fixed release. No upstream `kubernetes-sigs/agent-sandbox` advisory was opened.

**mcp-shell-server.** [The record](https://cveawg.mitre.org/api/cve/CVE-2026-85735) says that when `git` is allowlisted, an attacker who can influence the tool's arguments can use `git -c` configuration keys to run other commands with the server's privileges. The fix has been on PyPI since 2026-07-18. The newest release when read was 1.1.15.

**chrome-devtools-axi.** [The record](https://cveawg.mitre.org/api/cve/CVE-2026-102343) says the local HTTP bridge had no authentication and no Host or Origin check. While the bridge runs, a web page the user visits can reach it through DNS rebinding and send commands to the user's Chrome session. The newest release when read was 0.1.46.

**better-auth.** [The record](https://cveawg.mitre.org/api/cve/CVE-2026-141323) says the phone-number plugin lets an unauthenticated attacker create verified accounts and sessions by submitting another plugin's verification key as a phone number. It applies to apps that enable the phone-number plugin. The database listed the vendor advisory GHSA-q747-mqgr-4gh7 on 2026-12-22 as High. VulnCheck scores it 6.9. `latest` on npm was 1.7.31 when read.

The vendor advisory pages on GitHub were not opened for any row. No source read reports exploitation of any of the seven.

## Am I affected?

- `pip show awslabs.aws-serverless-mcp-server` prints a version below 0.2.5 and you start the server with `--allow-write`.
- Your Gemfile.lock has `tidewave` below 0.9.2 and your development server listens on an address other machines can reach.
- You run any Flowise 3.1.x with a public chatflow that uses MCP nodes.
- You run the Agent Sandbox router where callers you do not trust can reach it.
- You run `mcp-shell-server` below 1.1.2 with `git` allowed, or `chrome-devtools-axi` below 0.1.27.
- Your app uses `better-auth` below 1.7.16 with the phone-number plugin.

## If you are affected

1. Upgrade: `awslabs.aws-serverless-mcp-server` 0.2.5, `tidewave` 0.9.2, `mcp-shell-server` 1.1.2 or later, `chrome-devtools-axi` 0.1.27 or later, `better-auth` 1.7.16 or later.
2. AWS Serverless MCP Server: review CloudFormation stacks deployed with the web application deployment tool for unexpected resources, "particularly IAM roles". This is the bulletin's step. Its workaround is to start the server without `--allow-write`.
3. Flowise: the record lists no fix, and the Flowise file records the project as archived. Make chatflows private or take the instance off the internet, and rotate every MCP token and header stored in a public chatflow.
4. Agent Sandbox: check the router's authorization mode and restrict who can reach it, as Red Hat's statement says to verify.
5. Tidewave: bind the development server to loopback.

See [MCP hygiene](../prevention/mcp-hygiene.md) and [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md).

## Prevention

- Start MCP servers that can change cloud resources in read-only mode, and turn on write access per task.
- Keep development servers and local bridges on loopback.

## Sources

- [AWS security bulletin 2026-237-AWS](https://aws.amazon.com/security/security-bulletins/2026-237-aws/), published 2026-12-21, read 2026-12-23.
- CVE Services records, read 2026-12-23: [CVE-2026-155803](https://cveawg.mitre.org/api/cve/CVE-2026-155803), [CVE-2026-158256](https://cveawg.mitre.org/api/cve/CVE-2026-158256), [CVE-2026-158234](https://cveawg.mitre.org/api/cve/CVE-2026-158234), [CVE-2026-158192](https://cveawg.mitre.org/api/cve/CVE-2026-158192), [CVE-2026-85735](https://cveawg.mitre.org/api/cve/CVE-2026-85735), [CVE-2026-102343](https://cveawg.mitre.org/api/cve/CVE-2026-102343), [CVE-2026-141323](https://cveawg.mitre.org/api/cve/CVE-2026-141323).
- [Red Hat security data for CVE-2026-158192](https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-158192.json), read 2026-12-23.
- [GitHub Advisory Database `mcp` listing](https://github.com/advisories?query=mcp+sort%3Apublished-desc), [`agent` listing](https://github.com/advisories?query=agent+sort%3Apublished-desc) and [reviewed npm listing](https://github.com/advisories?query=type%3Areviewed+ecosystem%3Anpm+sort%3Apublished-desc), read 2026-12-23.
- Registry dates: [PyPI simple index for awslabs-aws-serverless-mcp-server](https://pypi.org/simple/awslabs-aws-serverless-mcp-server/), [PyPI simple index for mcp-shell-server](https://pypi.org/simple/mcp-shell-server/), [RubyGems versions API for tidewave](https://rubygems.org/api/v1/versions/tidewave.json), [npm registry for chrome-devtools-axi](https://registry.npmjs.org/chrome-devtools-axi), [npm registry for better-auth](https://registry.npmjs.org/better-auth).
