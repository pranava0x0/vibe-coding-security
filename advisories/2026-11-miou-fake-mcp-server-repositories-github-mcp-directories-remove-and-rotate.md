---
id: 2026-11-miou-fake-mcp-server-repositories-github-mcp-directories-remove-and-rotate
title: "MIOU fake MCP server and crypto tool repositories on GitHub and MCP directories: remove them and rotate wallet and browser credentials"
kind: malicious-artifact
date_disclosed: 2026-11-26
last_updated: 2026-12-09
severity: high
status: active
ecosystems: [mcp, github, python, windows]
tools_affected: ["MCP clients configured to launch a server from a locally cloned GitHub repository", "users of MCP directories Glama, LobeHub, bestmcp.it and MCP Radar", "Windows machines that ran a listed repository"]
tags: [supply-chain, malicious-mcp-server, mcp, github, mcp-directory, windows, credential-rotation]
---

## TL;DR

Remove any MCP server or crypto tool cloned from the repositories below, and its MCP config entry, per [StepSecurity](https://www.stepsecurity.io/blog/miou-malicious-mcp-servers-after-disclosure). If one ran on Windows, rebuild the machine and, from a clean device, move wallet funds and rotate browser, messaging and FileZilla credentials.

## Packages and versions

StepSecurity's post is dated 2026-12-04. It says Apiiro first disclosed the campaign on 2026-11-26 and named it MIOU. The repositories carry no version numbers.

| Ecosystem | Name | Bad versions | Clean version or action | Registry state (date checked) | Record |
|---|---|---|---|---|---|
| GitHub repository | `MCP-Server-Lighter`, under `qduijvh04`, `alexjensen2005` and forks | every copy | remove | live, per StepSecurity (2026-12-04) | StepSecurity |
| GitHub repository | `Agnckaqhe2005/MCP-Server-Aster-DEX`, and repositories named `MCP-Server-Aster` | every copy | remove | live (2026-12-04) | StepSecurity |
| GitHub repository | `jckhdhuat86/Solana-Drainer-Tool`, `wirwuahpafox99/TRX-Drainer-Tool`, `alexjensen2005/Crypto-Clipper`, `bjekuipers2004/Crypto-Miner-Silent` | every copy | remove | live (2026-12-04) | StepSecurity |
| GitHub repository | `ftbmfqikfrost/Electrum-Fake-Balance`, `humblewildcard42/Exodus-Fake-Balance`, `noloyswy1993/Tonkeeper-Fake-Balance` | every copy | remove | live (2026-12-04) | StepSecurity |
| GitHub repository | `ninamoll2023/Checker-Mnemonic`, `tejadajudith03/Wallet-Risk-Scanner`, `joaovitorliguori1992/Crypto-Whale-Tracker` | every copy | remove | live (2026-12-04) | StepSecurity |
| GitHub repository | `Henriettepedersen30/Stablecoin-Payment-Gateway`, `gvszqcq1985/Polymarket-Prediction-Bot`, `pspomyl2020/Hyperliquid-Trade-Bot` | every copy | remove | live (2026-12-04) | StepSecurity |
| GitHub repository | `ashleydarosa/CC-Checker-Validator-Generator`, `chord1990/Lighter-Airdrop-Tracker`, `mav187/m`, `ninamorozov1982/Aster-Dex-Airdrop-Tracker` | every copy | remove | reported earlier, still live (2026-12-04) | StepSecurity |
| MCP directory listing | Lighter and Aster DEX MCP servers on Glama, LobeHub, bestmcp.it and MCP Radar | every listing | do not install from the listing | listed, per StepSecurity (2026-12-04) | StepSecurity |

StepSecurity counted 910 live repositories on 2026-12-04, owned by 898 accounts in 78 fork networks. It says 621 live forks belong to originals GitHub had already removed. Apiiro's first list held 36 repositories, per StepSecurity. The full list is in StepSecurity's post. This table is a sample of it.

StepSecurity found no entries in the Official MCP Registry, Smithery or PulseMCP.

## Am I affected?

- Open your MCP client configuration. Look for a server launched from a locally cloned repository, and compare its name and owner with the table.
- A fork counts. StepSecurity says forks stay up after GitHub removes the original.
- On Windows, StepSecurity's file indicators are `msedgeview.dll` in an EdgeWebView folder under the user's local application data, and unexpected `rundll32.exe` processes loading it. The full list is in its post.
- On macOS and Linux, StepSecurity says the last stage does not run. Remove the repository anyway.

## If you are affected

StepSecurity's steps:

1. Remove the repository and its MCP config entry. Check forks too.
2. On Windows, treat the host as fully compromised. Rebuild or reimage it where feasible.
3. From a clean device, move funds out of any wallet that was present on or used from the machine.
4. Rotate browser sessions and saved passwords, messaging sessions and FileZilla credentials.
5. Review recent crypto payments sent from the machine.
6. On macOS and Linux, remove the repository and config entry and review outbound traffic from the host.

See [if an MCP server was malicious](../playbooks/if-an-mcp-server-was-malicious.md).

## Prevention

- StepSecurity's advice: do not use GitHub stars, forks, commit history or directory rankings as trust signals.
- Run an unfamiliar MCP server in an isolated VM or under a separate OS user. See [MCP hygiene](../prevention/mcp-hygiene.md).
- Keep an inventory of the MCP servers on each developer machine.

## Sources

- [StepSecurity: MIOU malicious MCP servers after disclosure](https://www.stepsecurity.io/blog/miou-malicious-mcp-servers-after-disclosure), 2026-12-04. Names, counts, directories, file indicators and steps. Read through a summarizing fetch on 2026-12-09.
- Apiiro's post of 2026-11-26 is the first disclosure, per StepSecurity. It was not opened.
- Not opened: the GitHub repositories, the four directories and StepSecurity's CSV.
