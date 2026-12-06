---
id: 2026-12-bito-ai-code-reviews-extension-local-service-command-execution-akamai-no-vendor-response
title: "Bito AI Code Reviews extension 1.6.8 and 1.7.0: Akamai reports command execution through its local service, no vendor response"
date_disclosed: 2026-12-03
last_updated: 2026-12-06
severity: high
status: unconfirmed
ecosystems: [vscode, cursor, ide-extension]
tools_affected: ["Bito AI Code Reviews extension 1.6.8 and 1.7.0 for VS Code and Cursor"]
tags: [ide-extension, localhost-service, command-execution, session-token, no-cve, unconfirmed, vscode, cursor]
---

## TL;DR

[Akamai](https://www.akamai.com/blog/security-research/akamai-bito-flaw-950k-installs-command-execution) reported on 2026-12-03 a chain of flaws in the Bito AI Code Reviews extension for VS Code and Cursor that ends in command execution. It names "versions 1.6.8 and 1.7.0, the latest release". Users are exposed when other software or web content on the same machine can reach the extension's local service. There is no CVE and Akamai says Bito did not answer its report. Akamai's advice is to disable the extension "until a fix is available".

## What happened

The post is by Aviad Gispan. It says LayerX, now part of Akamai, ran the disclosure. It reports more than 952,000 installs on the Visual Studio Marketplace. Akamai's timeline:

| Date | Event per Akamai |
|---|---|
| 2026-06-01 | Asked Bito support for a security contact. Bito asked for the findings by email. |
| 2026-06-09 | Sent the technical report. |
| 2026-06-28 | Followed up and got an automated acknowledgment. |
| 2026-08-27 | Warned that the 90-day window would close on 2026-09-07. No response. |
| 2026-12-03 | Published. |

Akamai also says signing out did not invalidate existing session tokens in its testing.

The Visual Studio Marketplace query API, read on 2026-12-06, lists these versions of `Bito.Bito`:

| Version | Date on the marketplace |
|---|---|
| 1.6.8 | 2026-04-29 |
| 1.6.9 | 2026-06-05 |
| 1.7.0 | 2026-08-12 |
| 1.7.1 | 2026-12-04 |

Version 1.7.1 appeared one day after the post. No source read says 1.7.1 contains a fix. Akamai's post does not mention 1.6.9. Open VSX and the Cursor marketplace were not queried.

This file is `unconfirmed`: one research team, no vendor statement, no CVE. [SecurityWeek](https://www.securityweek.com/in-other-news-exploited-veeam-bugs-ai-assisted-linux-hacking-plc2shell-vulnerabilities/) lists the post in its 2026-12-04 roundup.

## Am I affected?

- In VS Code or Cursor, open the Extensions view and look for Bito AI Code Reviews. Versions 1.6.8 and 1.7.0 are the ones Akamai names.
- Akamai's check for local services: `lsof -iTCP -sTCP:LISTEN` on macOS and Linux, `netstat -ano` on Windows. Look for editor or extension processes listening on loopback addresses.

## If you are affected

Akamai's steps:

1. Disable or uninstall the extension until a fixed version is available.
2. Ask Bito support to revoke existing session tokens.
3. Rotate SSH keys, API keys and other credentials stored in workspaces that were open while the extension ran.
4. Review recently modified files in those workspaces, shell startup files and Git hooks for changes you did not make.

If you find such changes, follow [if your local AI agent was exploited](../playbooks/if-your-local-ai-agent-was-exploited.md).

## Prevention

- Akamai suggests removing unused or unmaintained IDE and browser extensions.
- It also suggests browser and endpoint controls that stop web content and extensions from reaching localhost services.

## Sources

- [Akamai: Bito AI Code Reviews research post](https://www.akamai.com/blog/security-research/akamai-bito-flaw-950k-installs-command-execution), 2026-12-03, read 2026-12-06 through a summarizing fetch. Only the two quoted phrases are verbatim.
- [SecurityWeek: In Other News](https://www.securityweek.com/in-other-news-exploited-veeam-bugs-ai-assisted-linux-hacking-plc2shell-vulnerabilities/), 2026-12-04.
- Visual Studio Marketplace `extensionquery` API, search text "Bito", read 2026-12-06.
- Single research source. Outlet coverage of the same post is not a second source.
