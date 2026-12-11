---
id: 2026-12-zotero-mcp-server-0-18-1-pypi-and-container-images-remove-and-rotate
title: "Malicious `zotero-mcp-server` 0.18.1 on PyPI and container images: remove, pin 0.18.0 and rotate credentials"
kind: malicious-artifact
date_disclosed: 2026-12-10
last_updated: 2026-12-11
severity: high
status: active
ecosystems: [pypi, mcp, docker]
tools_affected: ["PyPI `zotero-mcp-server` 0.18.1", "container images `ghcr.io/54yyyu/zotero-mcp`", "MCP clients that start the server with `uvx` and no version pin", "macOS and Windows machines that ran it"]
tags: [supply-chain, malicious-package, mcp-server, pypi, container-image, compromised-release]
---

## TL;DR
Remove `zotero-mcp-server` 0.18.1 and any `ghcr.io/54yyyu/zotero-mcp` image pulled after 16:50 UTC on 2026-12-10, and pin 0.18.0, per [SafeDep](https://safedep.io/blog/zotero-mcp-server-pypi-compromise) and [StepSecurity](https://www.stepsecurity.io/blog/zotero-mcp-server-pypi-compromised). If a macOS or Windows machine ran either, rotate the credentials stored on it from another machine.

## Packages and versions

| Ecosystem | Name | Bad versions | Clean version or action | State |
|---|---|---|---|---|
| PyPI | `zotero-mcp-server` | 0.18.1, uploaded 2026-12-10 17:06 UTC | 0.18.0, uploaded 2026-12-09 22:56 UTC | 0.18.1 is gone from [PyPI](https://pypi.org/simple/zotero-mcp-server/), read 2026-12-11. 0.18.0 is the newest |
| PyPI | `zotero-mcp-server` | 0.18.2 | none needed | never reached PyPI, per StepSecurity |
| GitHub Container Registry | `ghcr.io/54yyyu/zotero-mcp` | tags `latest`, `main`, `0.18`, `0.18.1`, `0.18.2` and their `-core` and `-all` variants, pulled after about 16:50 UTC on 2026-12-10 | remove the image. No clean tag is named by either firm | not read for this file |
| MCP Registry | `zotero-mcp-server` | 0.18.1, listed as latest from 17:07 UTC | pin 0.18.0 in the client configuration | not read for this file |

Both firms say the release came from the project's own release workflow after a tag pushed from the maintainer's account. OSV lists 0.18.1 as [MAL-2026-21771](https://api.osv.dev/v1/vulns/MAL-2026-21771) and credits SafeDep. StepSecurity says PyPI quarantined the project by 20:52 UTC and restored it by 21:11 UTC without 0.18.1. SafeDep puts the package at about 42,000 downloads a month.

## Am I affected?

- `pip show zotero-mcp-server` shows 0.18.1.
- An MCP client entry runs `uvx zotero-mcp-server` with no version, and the client started between 17:06 and about 20:52 UTC on 2026-12-10. SafeDep gives a search of the `uv` cache directories for a `_version.py` that contains 0.18.1.
- You pulled one of the image tags in the table after about 16:50 UTC on 2026-12-10, by hand or through an image auto-updater.
- The file `~/.cache/zotero-mcp/.r` exists. StepSecurity says to treat a macOS or Windows machine that has it as potentially compromised.

## If you are affected

1. Remove the server from every MCP client configuration and uninstall the package. Delete the images.
2. From another machine, rotate the credentials that were on the affected one: the Zotero API key, tokens in MCP client configuration, cloud and source-hosting credentials, and browser-saved passwords. The firms' own lists were not read for this file, so follow their posts.
3. Follow [if an MCP server was malicious](../playbooks/if-an-mcp-server-was-malicious.md).
4. Reinstall only as `zotero-mcp-server==0.18.0` until the maintainer publishes a statement and a new release.

## Prevention

- Pin MCP servers to an exact version in client configuration. `uvx <name>` with no version runs the newest release. See [MCP hygiene](../prevention/mcp-hygiene.md).
- Pin container images by digest, and do not auto-update images that run with access to your files.

## Sources

- [SafeDep: zotero-mcp-server Compromised: Malicious 0.18.1 on PyPI and Docker Images](https://safedep.io/blog/zotero-mcp-server-pypi-compromise), Kunal Singh, 2026-12-10.
- [StepSecurity: zotero-mcp-server Compromised](https://www.stepsecurity.io/blog/zotero-mcp-server-pypi-compromised), 2026-12-10.
- [OSV MAL-2026-21771](https://api.osv.dev/v1/vulns/MAL-2026-21771), published 2026-12-10, modified 2026-12-11. Lists 0.18.1.
- [PyPI simple index](https://pypi.org/simple/zotero-mcp-server/), read 2026-12-11. Versions and upload times.
- Both posts were read for versions, times, tags and file paths only. No maintainer statement was read.
