---
id: 2026-12-jetbrains-ides-2026-3-2-fourteen-cves-safe-mode-bypasses-mcp-debugger-tools-claude-code-hook-migration
title: "JetBrains IDEs 2026.3.2: 14 CVEs, five Safe Mode code-execution bypasses, plus MCP debugger tools and Claude Code hook migration"
date_disclosed: 2026-12-18
date_fixed: 2026-12-17
last_updated: 2026-12-19
severity: high
status: patched
ecosystems: [jetbrains, ide, mcp]
tools_affected: ["IntelliJ IDEA before 2026.3.2", "PyCharm before 2026.3.2", "DataGrip before 2026.3.2", "Rider 2026.3 before 2026.3.2", "IDEs built on IntelliJ Platform before 2026.3.2"]
tags: [cve, jetbrains, ide, safe-mode, untrusted-project, mcp, claude-code, hooks, jupyter, credential-disclosure]
---

## TL;DR

JetBrains published 14 CVE records on 2026-12-18 for IntelliJ IDEA, PyCharm, DataGrip, Rider and the IntelliJ Platform. Nine say code execution was possible, five of those in Safe Mode, which is the mode for projects you have not trusted. [CVE-2026-152692](https://cveawg.mitre.org/api/cve/CVE-2026-152692) is code execution "in untrusted projects via MCP server debugger tools", and [CVE-2026-152690](https://cveawg.mitre.org/api/cve/CVE-2026-152690) is the same in Rider "via Claude Code hook migration". Update every JetBrains IDE to 2026.3.2, released 2026-12-17.

## What happened

Each record is one sentence from the JetBrains CNA. The fixed versions and scores below are the records' own. Twelve of the 14 score 7.0 or higher on CVSS 3.1.

| CVE | Product | Record says | Fixed versions | CNA score |
|---|---|---|---|---|
| [CVE-2026-152748](https://cveawg.mitre.org/api/cve/CVE-2026-152748) | IntelliJ Platform | unauthorized plugin repository configuration was possible from a Remote Development backend | 2026.1.5.3, 2026.2.7, 2026.3.2 | 8.8 |
| [CVE-2026-152692](https://cveawg.mitre.org/api/cve/CVE-2026-152692) | IntelliJ Platform | code execution was possible in untrusted projects via MCP server debugger tools | 2026.1.5.3, 2026.2.7, 2026.3.2 | 7.8 |
| [CVE-2026-152693](https://cveawg.mitre.org/api/cve/CVE-2026-152693) | IntelliJ Platform | arbitrary file write was possible via backend IDE archive installation | 2026.3.2 | 7.0 |
| [CVE-2026-152680](https://cveawg.mitre.org/api/cve/CVE-2026-152680) | IntelliJ IDEA | code execution was possible in Safe Mode via Gradle JVM configuration | 2025.2.6.6, 2025.3.6.4, 2026.1.5.3, 2026.2.7, 2026.3.2 | 8.3 |
| [CVE-2026-152683](https://cveawg.mitre.org/api/cve/CVE-2026-152683) | IntelliJ IDEA | code execution was possible in Safe Mode via Maven toolchains configuration | 2026.2.7, 2026.3.2 | 8.3 |
| [CVE-2026-152705](https://cveawg.mitre.org/api/cve/CVE-2026-152705) | PyCharm | code execution was possible in Safe Mode via a project virtual environment | 2026.3.2 | 8.6 |
| [CVE-2026-152686](https://cveawg.mitre.org/api/cve/CVE-2026-152686) | PyCharm | code execution was possible via a crafted settings archive during settings import | 2026.3.2 | 7.8 |
| [CVE-2026-152688](https://cveawg.mitre.org/api/cve/CVE-2026-152688) | PyCharm | code execution was possible in Safe Mode via the project interpreter during PEP 8 checks and Quick Documentation | 2026.3.2 | 7.8 |
| [CVE-2026-152703](https://cveawg.mitre.org/api/cve/CVE-2026-152703) | PyCharm | arbitrary file read was possible via untrusted Jupyter notebooks | 2025.2.6.5, 2025.3.6.4, 2026.1.5.3, 2026.2.7, 2026.3.2 | 7.1 |
| [CVE-2026-152704](https://cveawg.mitre.org/api/cve/CVE-2026-152704) | PyCharm | local file disclosure was possible via the reStructuredText preview | 2026.3.2 | 5.5 |
| [CVE-2026-152687](https://cveawg.mitre.org/api/cve/CVE-2026-152687) | DataGrip | code execution was possible in untrusted projects via SQL data source settings | 2026.1.4.3, 2026.2.9, 2026.3.2 | 7.8 |
| [CVE-2026-152702](https://cveawg.mitre.org/api/cve/CVE-2026-152702) | DataGrip | code execution was possible in Safe Mode via data source history | 2026.3.2 | 7.8 |
| [CVE-2026-154229](https://cveawg.mitre.org/api/cve/CVE-2026-154229) | DataGrip | stored database credentials could be sent to another host via the MCP connection editing tool | 2026.3.2 | 6.1 |
| [CVE-2026-152690](https://cveawg.mitre.org/api/cve/CVE-2026-152690) | Rider | code execution was possible in untrusted projects via Claude Code hook migration | 2026.3.2 | 7.8 |

Every record's vector has `UI:R`. The records say nothing more about the user action than the sentences above.

The description of CVE-2026-152748 names 2026.2.7 and 2026.3.2. Its `affected` list also carries the 2026.1 line, fixed in 2026.1.5.3.

The [JetBrains release API](https://data.services.jetbrains.com/products/releases?code=IIU&latest=false&type=release), read 2026-12-19, dates 2026.3.2 of IntelliJ IDEA, PyCharm, DataGrip and Rider 2026-12-17. It dates IntelliJ IDEA 2026.2.7, PyCharm 2026.2.7 and DataGrip 2026.2.9 the same day.

The only reference on each record is the JetBrains [fixed security issues page](https://www.jetbrains.com/privacy-security/issues-fixed/). The page returned no issue rows to the fetch on 2026-12-19, so this file has no issue ids or reporter names.

Eight records list 2026.3.2 as the only fixed version. The Rider record is one of them and covers the 2026.3 line only.

## Am I affected?

- You open cloned repositories, pull requests or downloaded projects in a JetBrains IDE older than 2026.3.2. Safe Mode did not stop the five flaws the records place in Safe Mode.
- You use the IDE's built-in MCP server with an agent. Two records name MCP tools: the debugger tools and DataGrip's connection editing tool.
- You use Rider 2026.3 with Claude Code.
- You open notebooks from other people in PyCharm.

Check the version in each IDE's About dialog.

## If you are affected

1. Update each JetBrains IDE to 2026.3.2.
2. If you must stay on an older line, use the fixed build the table lists for that line. Eight of the 14 records list no fixed build on an older line.
3. Until you update, do not open projects from sources you do not control, in Safe Mode or otherwise.
4. If you opened an untrusted project in an affected build, treat credentials on that machine as exposed. See [if your local AI agent was exploited](../playbooks/if-your-local-ai-agent-was-exploited.md).
5. If an agent used DataGrip's MCP tools on an affected build, rotate the passwords of the data sources stored in the IDE.

## Prevention

- Open unfamiliar repositories in a container or a disposable VM. Safe Mode is one control and has been bypassed here by project files.
- Turn off the IDE's MCP server when no agent needs it.
- See [agent sandboxing](../prevention/agent-sandboxing.md) and [MCP hygiene](../prevention/mcp-hygiene.md).

## Sources

- The 14 CVE records linked in the table, JetBrains CNA, published 2026-12-18, read from CVE Services on 2026-12-19. Single source: the vendor. The counts in this file were made in code over those records.
- [NVD API keyword search for JetBrains, 2026-12-17 to 2026-12-19](https://services.nvd.nist.gov/rest/json/cves/2.0?keywordSearch=JetBrains&pubStartDate=2026-12-17T00:00:00.000&pubEndDate=2026-12-19T23:59:59.000&resultsPerPage=200), read 2026-12-19. It returned 15 records: these 14 and CVE-2026-155088 for Datalore, dated 2026-12-17, which this file does not cover.
- [JetBrains release API](https://data.services.jetbrains.com/products/releases?code=IIU&latest=false&type=release), read 2026-12-19 for the product codes IIU, PCP, DG and RD.
- [JetBrains, fixed security issues](https://www.jetbrains.com/privacy-security/issues-fixed/), opened 2026-12-19. The fetch returned the page without its issue table.
- [GitHub Advisory Database, `mcp` listing](https://github.com/advisories?query=mcp+sort%3Apublished-desc) and [`claude` listing](https://github.com/advisories?query=claude+sort%3Apublished-desc), read 2026-12-19. Where the sweep found the records.
