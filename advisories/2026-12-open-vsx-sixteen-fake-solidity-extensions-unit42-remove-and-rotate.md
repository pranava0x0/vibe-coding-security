---
id: 2026-12-open-vsx-sixteen-fake-solidity-extensions-unit42-remove-and-rotate
title: "Sixteen fake Solidity extensions on Open VSX, reported by Unit 42: uninstall them and rotate developer credentials"
kind: malicious-artifact
date_disclosed: 2026-12-15
last_updated: 2026-12-21
severity: high
status: unconfirmed
ecosystems: [openvsx, vscode]
tools_affected: ["editors that install extensions from Open VSX, such as Cursor, Windsurf and VSCodium", "Solidity developers on Windows, macOS and Linux"]
tags: [supply-chain, malicious-extension, openvsx, solidity, credential-rotation, single-source]
---

## TL;DR

Uninstall the 16 Open VSX extension IDs below, which [Unit 42](https://unit42.paloaltonetworks.com/open-vsx-solidity-malware-ethereum/) reported as malicious on 2026-12-15. If one was installed, remove the files it left and rotate the developer credentials, access tokens and secrets on that machine.

## Packages and versions

| Ecosystem | Name | Bad versions | Clean version or action | Registry state (2026-12-21) | Record |
|---|---|---|---|---|---|
| Open VSX | `blanco.solidity` | not stated | uninstall | not found | none found |
| Open VSX | `crypto.solidity` | not stated | uninstall | not found | none found |
| Open VSX | `ethers.solidity` | not stated | uninstall | not found | none found |
| Open VSX | `hard-hat.hardhat-solidity` | not stated | uninstall | not found | none found |
| Open VSX | `hardhat.solidity` | not stated | uninstall | not found | none found |
| Open VSX | `jaunblanco.solidity-vscode-ext` | not stated | uninstall | not found | none found |
| Open VSX | `juan-.solidity` | not stated | uninstall | not found | none found |
| Open VSX | `juanbanco-.solidity` | not stated | uninstall | not found | none found |
| Open VSX | `juanblancows.solidity` | not stated | uninstall | not found | none found |
| Open VSX | `juanblanco--.solidity` | not stated | uninstall | not found | none found |
| Open VSX | `juanblanoc.solidity` | not stated | uninstall | not found | none found |
| Open VSX | `juunfranbIanco.solidity` | not stated | uninstall | not found | none found |
| Open VSX | `juannegro.solidity` | not stated | uninstall | not found | none found |
| Open VSX | `sepolia.solidity` | not stated | uninstall | not found | none found |
| Open VSX | `sol.solidity-vscode-ext` | not stated | uninstall | not found | none found |
| Open VSX | `web3.solidity` | not stated | uninstall | not found | none found |

The IDs are as Unit 42's page printed them when read through a summarizing fetch on 2026-12-21. Check them against the Unit 42 page before adding them to a blocklist.

Unit 42 says Open VSX had removed the extensions before its investigation began in April 2026. The Open VSX API answered "Extension not found" for all 16 IDs on 2026-12-21. An extension removed from the marketplace stays installed in an editor until it is uninstalled.

Unit 42 says the extensions showed more than 200,000 installs and assesses the numbers as artificially inflated. The post gives no version numbers and no publication dates.

## Am I affected?

List the installed extensions in each editor and compare the IDs with the table.

Unit 42 lists these traces:

- A `~/.solidity/` directory on macOS or Linux holding files named `darwin_amd64`, `darwin_arm64`, `linux_amd64` or `linux_arm64`.
- `C:\Users\Public\solidity\solidity-compiler.js` on Windows.
- A LaunchAgent on macOS, a systemd user service on Linux, or a Registry Run key on Windows that you did not create.

## If you are affected

Unit 42's steps:

1. Uninstall any of the 16 extensions.
2. Remove the files and startup entries listed above.
3. Assume credentials on the machine are compromised. Isolate it and rotate secrets.

Rotate developer credentials, access tokens and secrets that were stored on or reachable from the machine.

See [if you ran malicious postinstall](../playbooks/if-you-ran-malicious-postinstall.md) and [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md).

## Prevention

- Check the publisher ID of an extension against the project's own documentation before installing it.
- Do not treat an install count as a sign of safety. Unit 42 says these counts were inflated.
- See the [package vetting checklist](../prevention/package-vetting-checklist.md).

## Sources

- [Unit 42, Open VSX Solidity extensions report](https://unit42.paloaltonetworks.com/open-vsx-solidity-malware-ethereum/), 2026-12-15, read 2026-12-21 through a summarizing fetch. Single source: one firm.
- Open VSX API, `open-vsx.org/api/<publisher>/<name>`, queried for each ID on 2026-12-21 at 15:18 UTC.
- The Hacker News ThreatsDay roundup of 2026-12-17 is where the sweep found the report. eSecurity Planet's coverage appeared in a search and was not opened.
- No OSV or GitHub Advisory Database record was looked up for these IDs.
