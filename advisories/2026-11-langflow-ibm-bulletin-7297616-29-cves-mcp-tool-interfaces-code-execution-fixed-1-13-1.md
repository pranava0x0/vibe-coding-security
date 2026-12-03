---
id: 2026-11-langflow-ibm-bulletin-7297616-29-cves-mcp-tool-interfaces-code-execution-fixed-1-13-1
title: "Langflow: IBM bulletin lists 29 CVEs in 1.0.0 through 1.13.0, two at 9.9, with code execution for logged-in users; fixed in 1.13.1"
date_disclosed: 2026-11-20
last_updated: 2026-12-03
severity: critical
status: patched
ecosystems: [pypi, docker, mcp, ai-agents, langflow]
tools_affected: ["Langflow OSS 1.0.0 through 1.13.0"]
tags: [cve-batch, langflow, ibm, mcp, code-execution, ssrf, authorization-bypass, credential-exposure]
---

## TL;DR
Langflow OSS 1.0.0 through 1.13.0 has 29 CVEs, per [IBM security bulletin 7297616](https://www.ibm.com/support/pages/node/7297616). IBM scores two at 9.9 and eleven more at 7.5 or above. Nine of those thirteen let an authenticated user run code or commands on the server, and one lets an unauthenticated caller run code through public flow build. IBM says to upgrade to 1.13.1. The CVE records were published on 2026-12-03, so scanners flag from that date.

## What happened

IBM's bulletin gives 2026-11-20 as its initial publication date. All 29 CVE records were published on 2026-12-03 by IBM as the CNA. Each record references only the bulletin and gives the range 1.0.0 through 1.13.0. None of the 29 ids was in this corpus before this file. The bulletin labels 25 entries `CVEID` and the last four `ID`.

IBM scores two at 9.9, eleven between 7.5 and 8.8, and sixteen between 4.2 and 6.5. Three of the 29 need no login: CVE-2026-120068 and CVE-2026-115549 below, and CVE-2026-127066 at 6.5, which lets a caller trigger another user's flows through an agent-to-agent discovery endpoint.

The thirteen rows at 7.5 or above, in IBM's scoring order:

| CVE | IBM score | Caller | What the bulletin says |
|---|---|---|---|
| CVE-2026-115550 | 9.9 | authenticated user | Code execution through a sandbox escape that bypasses the AST filter |
| CVE-2026-115555 | 9.9 | authenticated user | Code execution through the import of arbitrary Python modules |
| CVE-2026-120069 | 8.8 | authenticated user | Code execution through a bypass of the code denylist |
| CVE-2026-127065 | 8.8 | authenticated user | Code execution through unneutralized input used in code |
| CVE-2026-127067 | 8.8 | authenticated user | Read, tamper or denial of service through a name collision between user and flow storage |
| CVE-2026-128867 | 8.8 | authenticated user | MCP tool call builds a stored flow, running its custom code, before the administrator-only check |
| CVE-2026-128876 | 8.8 | authenticated user | MCP tool listing instantiates stored components before the administrator-only check |
| CVE-2026-120601 | 8.8 | authenticated user | Command execution with elevated privileges through unvalidated input |
| CVE-2026-122088 | 8.8 | authenticated user | Code execution through unneutralized input in expression evaluation |
| CVE-2026-128877 | 8.5 | authenticated user | Agentic MCP endpoint sends its internal requests to the host named in the `Host` header, with authentication headers and environment secrets |
| CVE-2026-120068 | 8.1 | none | Code execution through a missing authorization check in public flow build |
| CVE-2026-120078 | 7.5 | authenticated user | Code execution past the administrator-only code policy on stored workflow definitions |
| CVE-2026-115549 | 7.5 | none | Sensitive information disclosure through improper input validation |

CVE-2026-120068 is scored 8.1 with high attack complexity. The bulletin does not say what the complexity is. IBM gives the two 9.9 rows a changed scope and does not say what lies beyond the server process.

The sixteen Medium rows cover request forgery, cross-user reads and deletes, a path traversal, environment disclosure through jq expressions and error messages, command execution as a normal user (CVE-2026-120054, 6.3), and two credential exposures. CVE-2026-120038 lets a user point the OpenAI `base_url` at their own host, and the server sends its OpenAI API key there. CVE-2026-128879 writes an API key sent in a query string to the server and access logs in clear text. The sixteen ids are CVE-2026-120038, CVE-2026-120039, CVE-2026-120054, CVE-2026-120071, CVE-2026-120073, CVE-2026-120077, CVE-2026-120079, CVE-2026-120083, CVE-2026-120087, CVE-2026-120598, CVE-2026-120628, CVE-2026-127061, CVE-2026-127066, CVE-2026-128866, CVE-2026-128878, CVE-2026-128879.

### Versions

The bulletin says "Some of these issues were first addressed in earlier Langflow OSS releases (1.11.2, 1.12.6, 1.12.7, and 1.13.0); those corrections are included in Langflow OSS 1.13.1." It does not say which id was fixed where. Every record's range still ends at 1.13.0 inclusive.

From PyPI, read on 2026-12-03:

| Version | Uploaded | Position |
|---|---|---|
| 1.13.0 | 2026-10-22 | Last version in the range |
| 1.13.1 | 2026-11-04 | IBM's fixed version |
| 1.12.9 | 2026-11-04 | Inside the range, on the 1.12 line |
| 1.12.10 | 2026-11-05 | Inside the range, on the 1.12 line |
| 1.13.5 | 2026-12-01 | Newest release |

The bulletin names no fixed release on the 1.12 line. Treat 1.12.9 and 1.12.10 as affected.

The bulletin lists no workaround.

## Am I affected?

```bash
pip show langflow 2>/dev/null | grep -E '^(Name|Version)'
docker images | grep -i langflow
```

- Any version from 1.0.0 through 1.13.0, including 1.12.9 and 1.12.10, is inside the range.
- Eleven of the thirteen rows at 7.5 or above need an account. An instance where people other than the administrator can log in is exposed to them.
- An instance reachable without login is exposed to CVE-2026-120068, CVE-2026-115549 and CVE-2026-127066.

## If you are affected

1. Upgrade to 1.13.1 or later. IBM gives `pip install --upgrade "langflow==1.13.1"` and the Docker image `langflowai/langflow:1.13.1`.
2. Before upgrading, IBM says to back up the database, the secret key and uploaded files. If the deployment uses automatic login, IBM says to prepare the existing account for password sign-in first.
3. If an untrusted user had an account, or the instance was reachable without login, rotate the provider keys and secrets stored in Langflow. The bulletin does not ask for this. It is this file's caution, because nine rows give code execution on the server.
4. If clients sent API keys in query strings, rotate those keys and restrict access to the logs. This step is also this file's, not IBM's.

## Prevention

- Keep Langflow off the public internet and give accounts only to people you would trust with the server. See [the agent security audit](../prevention/agent-security-audit.md).
- Run the newest release, because each IBM batch has moved the fixed version. Earlier batches: [eleven CVEs](2026-09-langflow-ibm-psirt-eleven-cve-batch.md), [the 1.13.0 bulletin](2026-10-langflow-1-13-0-ibm-bulletin-seven-cves-auth-bypass-code-generation-rce.md), [the 2026-10-19 bulletins](2026-10-langflow-october-19-ibm-bulletins-thirty-cves-unauthenticated-rce-cve-2026-104339-fixed-1-12-4-1-12-5.md).

## Sources

- [IBM security bulletin 7297616](https://www.ibm.com/support/pages/node/7297616), initial publication 2026-11-20, read 2026-12-03. Single source: the vendor.
- CVE records, all published 2026-12-03 by IBM and read the same day:
  - [CVE-2026-115549](https://cveawg.mitre.org/api/cve/CVE-2026-115549), [CVE-2026-115550](https://cveawg.mitre.org/api/cve/CVE-2026-115550), [CVE-2026-115555](https://cveawg.mitre.org/api/cve/CVE-2026-115555), [CVE-2026-120038](https://cveawg.mitre.org/api/cve/CVE-2026-120038), [CVE-2026-120039](https://cveawg.mitre.org/api/cve/CVE-2026-120039).
  - [CVE-2026-120054](https://cveawg.mitre.org/api/cve/CVE-2026-120054), [CVE-2026-120068](https://cveawg.mitre.org/api/cve/CVE-2026-120068), [CVE-2026-120069](https://cveawg.mitre.org/api/cve/CVE-2026-120069), [CVE-2026-120071](https://cveawg.mitre.org/api/cve/CVE-2026-120071), [CVE-2026-120073](https://cveawg.mitre.org/api/cve/CVE-2026-120073).
  - [CVE-2026-120077](https://cveawg.mitre.org/api/cve/CVE-2026-120077), [CVE-2026-120078](https://cveawg.mitre.org/api/cve/CVE-2026-120078), [CVE-2026-120079](https://cveawg.mitre.org/api/cve/CVE-2026-120079), [CVE-2026-120083](https://cveawg.mitre.org/api/cve/CVE-2026-120083), [CVE-2026-120087](https://cveawg.mitre.org/api/cve/CVE-2026-120087).
  - [CVE-2026-120598](https://cveawg.mitre.org/api/cve/CVE-2026-120598), [CVE-2026-120601](https://cveawg.mitre.org/api/cve/CVE-2026-120601), [CVE-2026-120628](https://cveawg.mitre.org/api/cve/CVE-2026-120628), [CVE-2026-122088](https://cveawg.mitre.org/api/cve/CVE-2026-122088), [CVE-2026-127061](https://cveawg.mitre.org/api/cve/CVE-2026-127061).
  - [CVE-2026-127065](https://cveawg.mitre.org/api/cve/CVE-2026-127065), [CVE-2026-127066](https://cveawg.mitre.org/api/cve/CVE-2026-127066), [CVE-2026-127067](https://cveawg.mitre.org/api/cve/CVE-2026-127067), [CVE-2026-128866](https://cveawg.mitre.org/api/cve/CVE-2026-128866), [CVE-2026-128867](https://cveawg.mitre.org/api/cve/CVE-2026-128867).
  - [CVE-2026-128876](https://cveawg.mitre.org/api/cve/CVE-2026-128876), [CVE-2026-128877](https://cveawg.mitre.org/api/cve/CVE-2026-128877), [CVE-2026-128878](https://cveawg.mitre.org/api/cve/CVE-2026-128878), [CVE-2026-128879](https://cveawg.mitre.org/api/cve/CVE-2026-128879).
- PyPI `langflow` upload times, read 2026-12-03.
- Not opened: the Langflow 1.13.1 release notes and the Langflow advisory tab.
