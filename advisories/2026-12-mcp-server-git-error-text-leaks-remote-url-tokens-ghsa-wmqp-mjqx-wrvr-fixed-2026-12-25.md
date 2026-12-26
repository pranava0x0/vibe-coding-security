---
id: 2026-12-mcp-server-git-error-text-leaks-remote-url-tokens-ghsa-wmqp-mjqx-wrvr-fixed-2026-12-25
title: "mcp-server-git through 2026.12.18 returns Git error text holding remote URL tokens to the model (GHSA-wmqp-mjqx-wrvr); fixed in 2026.12.25"
date_disclosed: 2026-12-25
last_updated: 2026-12-26
severity: high
status: patched
ecosystems: [pypi, mcp, git]
tools_affected: ["mcp-server-git (PyPI) 2026.12.18 and older", "coding agents that use the reference Git MCP server on partial clones", "repositories whose remote URL carries a token"]
tags: [mcp, mcp-server-git, reference-servers, credential-leak, git-remote-url, partial-clone, no-cve, patched]
---

## TL;DR

`mcp-server-git` 2026.12.18 and older returns raw Git error text to the MCP client, per [advisory GHSA-wmqp-mjqx-wrvr](https://github.com/modelcontextprotocol/servers/security/advisories/GHSA-wmqp-mjqx-wrvr) of 2026-12-25, labelled High. On a partial clone whose remote URL holds a token, a failed fetch can put that token in the model's context. Version 2026.12.25 fixes it. The advisory has no CVE id. Upgrade, and move tokens out of remote URLs.

## What happened

| Fact | Value | Source |
|---|---|---|
| Package | `mcp-server-git` (pip) | vendor advisory |
| Affected | 2026.12.18 and older | vendor advisory |
| Fixed | 2026.12.25, on PyPI 2026-12-25 23:46 UTC | vendor advisory, PyPI |
| Label | High | vendor advisory |
| Score | 8.2 (CVSS 4.0), which the page gives as the reporter's local score | vendor advisory |
| CVE | "No known CVE" when read on 2026-12-26 | vendor advisory |
| Reporter | wirsbf | vendor advisory |

The page says the maintainers "may reasonably triage it as Medium or High". It ties the reporter's no-privilege score to servers run with the opt-in, unauthenticated Streamable HTTP transport.

The page states these conditions:

- The repository's `remote.*.url`, including `insteadof` rewrites, holds a token in the username segment, the query string or the fragment.
- The repository is a partial clone with missing objects, and the lazy fetch for them fails.
- The failure happens where Git cannot prompt and has no credential helper.
- A caller invokes a Git tool. The page names `git_diff`, `git_show` and `git_checkout` as examples.

The page says the error text is "echoed verbatim to the client/model context". It says Git masks the `user:password` form itself, and that the server's URL redaction ran only on the `git_remote` output.

The vendor tab's first page also showed three Low rows that have no file here and were not opened: GHSA-hv7x-73r7-c6pf (`mcp-server-fetch`, 2026-12-11), GHSA-3vc8-qc33-7g2j (`mcp-server-git`, 2026-12-18) and GHSA-rppc-7pwm-qf4p (`server-filesystem`, 2026-12-18). Later pages of the tab were not read on 2026-12-26.

## Am I affected?

- `pip show mcp-server-git` shows 2026.12.18 or older, or your MCP configuration pins such a version.
- `git config --get-regexp '^remote\..*\.url$'` and `git config --get-regexp 'insteadof'` print a URL with a token before `@`, after `?` or after `#`.
- `git config --get remote.origin.promisor` prints `true`, which marks a partial clone.

All three must hold. The page also requires that Git cannot prompt and has no credential helper.

## If you are affected

1. Upgrade to `mcp-server-git` 2026.12.25. If your MCP configuration pins a version, change the pin.
2. Move tokens out of remote URLs into a credential helper, then check the commands above print none.
3. If an agent ran Git tools on such a repository with an affected version, rotate the token. Transcripts and model provider logs may hold it. Rotation is this file's advice. The advisory lists no rotation step.

See [if your GitHub PAT leaked](../playbooks/if-your-github-pat-leaked.md).

## Prevention

- Keep credentials out of Git remote URLs on machines where an agent works.
- Do not run the server with the unauthenticated HTTP transport on a shared network.
- See [MCP hygiene](../prevention/mcp-hygiene.md) and [credential hygiene](../prevention/credential-hygiene.md).

## Sources

- [modelcontextprotocol/servers advisory GHSA-wmqp-mjqx-wrvr](https://github.com/modelcontextprotocol/servers/security/advisories/GHSA-wmqp-mjqx-wrvr), published 2026-12-25, read 2026-12-26. Single source: the vendor.
- [The reference servers' advisory tab](https://github.com/modelcontextprotocol/servers/security/advisories), page 1, read 2026-12-26.
- [PyPI simple index for `mcp-server-git`](https://pypi.org/simple/mcp-server-git/), read 2026-12-26 for upload times.
- OSV had no record for the id when queried on 2026-12-26.
- Earlier batches on this server: [2026-12-05](2026-12-reference-mcp-servers-december-5-32-advisories-five-critical-mcp-server-git-fixed-2026-12-5.md), [2026-11-27](2026-11-reference-mcp-servers-november-27-eight-advisories-mcp-server-git-lfs-filter-fixed-2026-11-27.md).
