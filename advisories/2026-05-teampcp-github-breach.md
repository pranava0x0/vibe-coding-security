---
id: 2026-05-teampcp-github-breach
title: "TeamPCP breaches GitHub's internal repos via poisoned VS Code extension (May 2026)"
date_disclosed: 2026-05-20
last_updated: 2026-12-11
severity: high
status: contained
ecosystems: [vscode, github, npm, pypi]
tools_affected: [vscode, cursor, windsurf, github, any-ide-extension-user]
tags: [supply-chain, ide-extension, credential-theft, source-code-theft, teampcp, dev-tool]
---

## TL;DR
GitHub closed its review on 2026-12-10 with about 4,300 internal repositories copied and customer-provided information found in some. See the [2026-12-11 update](#update-2026-12-11-githubs-final-review-counts-about-4300-repositories-and-customer-information-in-some). The paragraph below is the May 2026 account.

On **2026-05-20**, GitHub confirmed that attackers exfiltrated **~3,800 of its own internal repositories** after a GitHub employee installed a **poisoned VS Code extension** on their device. As of **2026-05-21** GitHub and researchers have **named the extension**: the trojanized **Nx Console** build (`nrwl.angular-console` **v18.95.0**) — see the dedicated [Nx Console compromise advisory](2026-05-nx-console-vscode-compromise.md) — and **linked the breach to the [TanStack / Mini Shai-Hulud wave](2026-05-tanstack-mini-shai-hulud.md)**, which leaked the Nx contributor token used to publish it. The actor is **TeamPCP** (aka PCPcat / DeadCatx3 / UNC6780) — the same group behind the [Mini Shai-Hulud npm/PyPI worm](2026-05-mini-shai-hulud-may19-wave.md) — who listed the stolen source for sale at **$50,000** and threatened to leak it free if no buyer appeared. GitHub says it removed the malicious extension version, isolated the endpoint, and found **no evidence** that customer data stored outside its internal repos was affected (investigation ongoing). The takeaway for vibe coders: your **IDE extension marketplace is an unaudited supply-chain surface** sitting directly on top of every credential your editor can reach.

## What happened
GitHub launched an investigation after TeamPCP publicly claimed it had breached GitHub's private codebase. GitHub's findings: the attacker compromised a GitHub employee's device through a **malicious version of a Visual Studio Code extension**, then used that foothold to access and exfiltrate GitHub-internal repositories. The attacker's claim of **~3,800 repositories** is, per GitHub, "directionally consistent" with the investigation so far.

This is the latest escalation in the TeamPCP campaign that has run all year — the group has previously trojanized Aqua's **Trivy** scanner, **Checkmarx KICS**, **LiteLLM**, the **Telnyx** SDK, **TanStack**, **MistralAI**, and most recently Microsoft's [`durabletask` PyPI SDK and the @antv npm ecosystem](2026-05-mini-shai-hulud-may19-wave.md). The through-line: TeamPCP keeps weaponizing **developer trust surfaces** — package registries, CI tokens, and now IDE extensions — to reach source code and credentials.

GitHub's response so far: removed the malicious extension version, isolated the compromised endpoint, and began incident response. The company stated it has no evidence customer information outside GitHub-internal repos was impacted, with the caveat that the investigation is ongoing.

> **Update 2026-05-21 — extension named.** The malicious extension is now confirmed to be the trojanized **Nx Console** build `nrwl.angular-console@18.95.0`, published 2026-05-18 (live ~11–18 min) using an Nx contributor's GitHub token that had leaked in the [TanStack / Mini Shai-Hulud wave](2026-05-tanstack-mini-shai-hulud.md). The GitHub employee who installed it became TeamPCP's foothold. Full payload/IOC analysis lives in the [Nx Console compromise advisory](2026-05-nx-console-vscode-compromise.md). Other orgs caught in the same credential-leak fallout reportedly include OpenAI, Mistral AI, and Grafana Labs.

## Am I affected?
This is a breach of GitHub's *own* internal repos, not a directly distributed payload — so most readers are not directly compromised. The actionable risk is the **attack pattern**: a poisoned IDE extension on a developer machine.

```bash
# List installed VS Code / Cursor / Windsurf extensions and their versions
code --list-extensions --show-versions 2>/dev/null
cursor --list-extensions --show-versions 2>/dev/null

# Review what auto-updated recently (extensions auto-update silently by default)
ls -lat ~/.vscode/extensions/ 2>/dev/null | head
ls -lat ~/.cursor/extensions/ 2>/dev/null | head
```

Things to check:
- Disable **automatic extension updates** for high-privilege editors (`extensions.autoUpdate: false`) so a compromised maintainer can't silently push a trojanized version to you.
- Audit extensions that request broad capabilities (terminal, file-system, network, secret access).
- Treat any extension that runs on `folderOpen` / startup as you would a postinstall script.

### IOCs

| Type | Value |
|---|---|
| Threat actor | TeamPCP (aka PCPcat, DeadCatx3, UNC6780) |
| Initial access vector | Poisoned VS Code extension on employee device |
| Malicious extension name | **`nrwl.angular-console` (Nx Console) v18.95.0** — see [advisory](2026-05-nx-console-vscode-compromise.md) |
| Root cause | Nx contributor GitHub token leaked in [TanStack / Mini Shai-Hulud wave](2026-05-tanstack-mini-shai-hulud.md) |
| Impact | ~3,800 GitHub-internal repositories exfiltrated |
| Extortion | Source listed for sale at $50,000; leak threat if unsold |

## If you are affected
→ [playbooks/if-an-mcp-server-was-malicious.md](../playbooks/if-an-mcp-server-was-malicious.md) — closest analogue for "a tool inside my editor was hostile"; same rotation logic applies.
→ [playbooks/if-your-github-pat-leaked.md](../playbooks/if-your-github-pat-leaked.md)
→ [playbooks/rotating-cloud-credentials.md](../playbooks/rotating-cloud-credentials.md)

## Prevention
→ [prevention/agent-sandboxing.md](../prevention/agent-sandboxing.md)
→ [prevention/credential-hygiene.md](../prevention/credential-hygiene.md)
→ Pin and review IDE extensions like any other dependency. Disable silent auto-update for editors that hold cloud/GitHub credentials. Prefer first-party / verified-publisher extensions, and watch for sudden ownership or maintainer changes — the same trust-transfer pattern that drove the [Amazon Q wiper](2025-07-amazon-q-wiper.md) and the [postmark-mcp backdoor](2025-09-postmark-mcp-backdoor.md).

## Update 2026-12-11: GitHub's final review counts about 4,300 repositories and customer information in some

[GitHub's update of 2026-12-10](https://blog.github.com/security/update-on-the-may-2026-github-security-incident/) closes its review of the incident.

- The count of copied internal repositories is "approximately 4,300", up from the approximately 3,800 reported in May.
- The entry point was a GitHub CLI OAuth token on an employee's laptop that had Nx Console v18.95.0 installed. Workflows were run in 11 internal repositories to extract their secrets.
- Some internal repositories "contained a limited amount of customer-provided information, primarily operational and administrative information", in some cases "personal information such as names and business contact details".
- GitHub notified affected enterprise customers on 2026-12-10. It says an organization whose security contact was not contacted has no customer-provided information identified in the review.
- "No data hosted within customer enterprises, organizations, or repositories was impacted."
- One copied repository held the private key that signs GitHub Enterprise Server update packages. GitHub rotated it and published guidance for GHES administrators on 2026-05-26.
- GitHub considers the incident contained as of 2026-05-23.

What GitHub asks of readers:

1. If you received a notification, follow it. Most customers need do nothing.
2. GitHub Enterprise Server administrators: follow the 2026-05-26 guidance and rotate the GPG public keys on the instance.
3. Confirm Nx Console v18.95.0 was never installed. If it was, follow the [Nx Console file](2026-05-nx-console-vscode-compromise.md) and rotate credentials that were on that machine.

GitHub lists its own changes, among them an allowlist and auto-update controls for VS Code extensions on employee devices, and third-party Actions pinned to full commit SHAs across about 1,950 internal repositories. It adds a note for Slack administrators: deactivating or reinstalling a Slack app does not change its OAuth token, and rotating it needs a full uninstall.

[The Hacker News](https://thehackernews.com/2026/12/github-confirms-enterprise-customer.html) covered the update on 2026-12-11.

## Sources
- [GitHub Blog: Update on the May 2026 GitHub security incident](https://blog.github.com/security/update-on-the-may-2026-github-security-incident/), Alexis Wales, 2026-12-10, read 2026-12-11
- [The Hacker News: GitHub Confirms Enterprise Customer Data Exposure in Breach of About 4,300 Internal Repositories](https://thehackernews.com/2026/12/github-confirms-enterprise-customer.html), 2026-12-11
- [Help Net Security — TeamPCP breached GitHub's internal codebase via poisoned VS Code extension](https://www.helpnetsecurity.com/2026/05/20/github-breached-teampcp/)
- [The Record — GitHub confirms being hacked by TeamPCP, says customer data unaffected](https://therecord.media/github-confirms-teampcp-hack-customers-unaffected)
- [The Hacker News — GitHub Breached — Employee Device Hack Led to Exfiltration of 3,800+ Internal Repos](https://thehackernews.com/2026/05/github-investigating-teampcp-claimed.html)
- [Hackread — GitHub Breach: TeamPCP Steals 3,800 Repositories via VS Code Extension](https://hackread.com/github-breach-teampcp-repositories-vs-code-extension/)
- [SecurityAffairs — A Malicious VS Code Extension Just Breached GitHub's Internal Repositories](https://securityaffairs.com/192440/cyber-crime/a-malicious-vs-code-extension-just-breached-github-s-internal-repositories.html)
- [Phoenix Security — GitHub Internal Repository Breach via Poisoned VS Code Extension (May 2026)](https://phoenix.security/vs-code-extension-malware-github-breach-teampcp-2026/)
- [Cybernews — GitHub hacked after poisoned VS Code extension infects employee device](https://cybernews.com/security/github-vscode-extension-breach-sourcecode/)
- [The Hacker News — GitHub Internal Repositories Breached via Malicious Nx Console VS Code Extension](https://thehackernews.com/2026/05/github-internal-repositories-breached.html)
- [BleepingComputer — GitHub links repo breach to TanStack npm supply-chain attack](https://www.bleepingcomputer.com/news/security/github-links-repo-breach-to-tanstack-npm-supply-chain-attack/)
- [Aikido — GitHub Breached via VS Code Extension](https://www.aikido.dev/blog/github-breached-vs-code-extension)
