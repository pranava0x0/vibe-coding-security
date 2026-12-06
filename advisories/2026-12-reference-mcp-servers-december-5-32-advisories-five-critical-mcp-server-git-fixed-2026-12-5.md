---
id: 2026-12-reference-mcp-servers-december-5-32-advisories-five-critical-mcp-server-git-fixed-2026-12-5
title: "Reference MCP servers: 32 advisories on 2026-12-05, five Critical in mcp-server-git; fixed in 2026.12.5"
date_disclosed: 2026-12-05
last_updated: 2026-12-06
severity: critical
status: patched
ecosystems: [pypi, npm, mcp, git]
tools_affected: ["mcp-server-git (PyPI) below 2026.12.5", "mcp-server-fetch (PyPI) below 2026.12.5", "@modelcontextprotocol/server-filesystem (npm) below 2.4.2", "@modelcontextprotocol/server-memory (npm) below 2.2.3", "@modelcontextprotocol/server-everything (npm) below 2.4.1", "coding agents that open repositories received as archives, shared folders or vendored trees"]
tags: [mcp, mcp-server-git, git-config, command-execution, path-confinement, reference-servers, no-cve, patched]
---

## TL;DR

The [reference MCP servers tab](https://github.com/modelcontextprotocol/servers/security/advisories) shows 32 advisories dated 2026-12-05: five Critical, 11 High, nine Moderate and seven Low, none with a CVE. All five Critical rows are on `mcp-server-git`, patched in 2026.12.5, and their pages give no conditions. Two of the three High pages read describe an untrusted checkout that makes the server run a program. Upgrade `mcp-server-git` and `mcp-server-fetch` to 2026.12.5 and the npm servers to the releases of the same morning. Two High pages question their own patched field.

## What happened

The tab was read on 2026-12-06, pages 1 to 5 of 7. Pages 1 to 3 hold 30 rows dated 2026-12-05 and page 4 holds two more above rows from 2026-11-27. The counts were made in code from the rows as listed.

| Severity label | Rows |
|---|---|
| Critical | 5 |
| High | 11 |
| Moderate | 9 |
| Low | 7 |

Row titles name the git, fetch, filesystem, memory and everything servers. Five advisory pages were opened. All five name pip `mcp-server-git` and print "No known CVE".

| Advisory | Label and score | Affected as printed | Patched field | What the page says |
|---|---|---|---|---|
| [GHSA-3r4g-w7c3-fqrx](https://github.com/modelcontextprotocol/servers/security/advisories/GHSA-3r4g-w7c3-fqrx) | Critical, no score | below 2026.12.5 | 2026.12.5 | Title: the server runs a repository's `gpg.program` through `git_merge` and `git_branch`. No conditions, workaround or credit are printed. |
| [GHSA-pjvq-3c9r-6h2q](https://github.com/modelcontextprotocol/servers/security/advisories/GHSA-pjvq-3c9r-6h2q) | Critical, no score | below 2026.12.5 | 2026.12.5 | Title: the hardening ignores `core.worktree`, so repository-defined filters run. No conditions are printed. |
| [GHSA-j4hr-p3xr-v32q](https://github.com/modelcontextprotocol/servers/security/advisories/GHSA-j4hr-p3xr-v32q) | High, 7.8 | 2026.11.27 and below | 2026.12.5 | With Git 2.54 or later, hooks defined in a repository's `.git/config` run on `git_status`, `git_add`, `git_reset` and `git_checkout`. Older Git ignores those keys. |
| [GHSA-33p6-82cm-6c2c](https://github.com/modelcontextprotocol/servers/security/advisories/GHSA-33p6-82cm-6c2c) | High, 7.3 | 2026.11.27 | 2026.12.5 | A crafted checkout with a nested submodule runs a command on `git_add`. It depends on a Git version that ignores `GIT_NO_LAZY_FETCH`. The body says a fixed version for this path was not verified. |
| [GHSA-f3r7-67gq-3pp6](https://github.com/modelcontextprotocol/servers/security/advisories/GHSA-f3r7-67gq-3pp6) | High, 5.6 base | 2026.11.27 | 2026.12.5 | A local account that can write in the repository's parent directory can make the server disclose committed content from a second repository. The body says "No patched version is identified." |

The two Critical pages say the technical details were given to the maintainers in a comment on the report, and both cite one commit. The other three Critical rows were not opened. Their titles name filter drivers and filters that run through `mcp-server-git`.

GHSA-f3r7-67gq-3pp6 also prints a higher score that its reporter requested for one multi-user HTTP deployment. Its base score is 5.6.

The registries show these releases, all on 2026-12-05 between 09:10 and 09:12 UTC:

| Package | Registry | Release |
|---|---|---|
| `mcp-server-git` | PyPI | 2026.12.5 |
| `mcp-server-fetch` | PyPI | 2026.12.5 |
| `@modelcontextprotocol/server-filesystem` | npm | 2.4.2 |
| `@modelcontextprotocol/server-memory` | npm | 2.2.3 |
| `@modelcontextprotocol/server-everything` | npm | 2.4.1 |

The advisory pages for the fetch, filesystem, memory and everything rows were not opened, so their patched fields were not read. Earlier batches for these servers are in [the 2026-11-27 file](2026-11-reference-mcp-servers-november-27-eight-advisories-mcp-server-git-lfs-filter-fixed-2026-11-27.md) and [the 2026-11-18 file](2026-11-mcp-server-git-repository-config-runs-commands-six-high-advisories-fixed-2026-11-18.md).

## Am I affected?

- `pip show mcp-server-git` or `uvx` cache: a version below 2026.12.5 is inside the range of both Critical pages read.
- Two of the three High pages read need a repository whose `.git` contents someone else wrote, plus a call to one of the named tools. One page gives an unpacked archive, a shared folder and a vendored tree as examples.
- GHSA-f3r7-67gq-3pp6 needs a local account that can write in the parent directory of the configured repository.
- GHSA-j4hr-p3xr-v32q applies only with Git 2.54 or later. `git --version` shows it.
- The two Critical pages print no conditions. Treat any agent that points `mcp-server-git` at a repository it did not create as in scope.

## If you are affected

1. Upgrade `mcp-server-git` and `mcp-server-fetch` to 2026.12.5.
2. Upgrade the npm servers to the releases in the table. Each was published on the advisory day. Open the advisory for your server to confirm its patched field.
3. Clients that start a server with `uvx` or `npx` may hold an older cached copy. Restart the client after clearing or refreshing the cache.
4. If an agent ran `mcp-server-git` on a repository from an untrusted source, follow [if your local AI agent was exploited](../playbooks/if-your-local-ai-agent-was-exploited.md).

## Prevention

- Do not point `mcp-server-git` at a repository whose `.git` directory came from someone else. A fresh clone you made yourself is the safer input.
- Run MCP servers that touch repositories inside a sandbox. See [agent sandboxing](../prevention/agent-sandboxing.md) and [MCP hygiene](../prevention/mcp-hygiene.md).

## Sources

- [modelcontextprotocol/servers advisory tab](https://github.com/modelcontextprotocol/servers/security/advisories), pages 1 to 5 of 7 read 2026-12-06. Pages 6 and 7 were not opened. Page 5 held rows from 2026-11-18 and 2026-11-11.
- The five advisory pages linked in the table, read 2026-12-06 through a summarizing fetch. Conditions are paraphrased.
- PyPI simple index for `mcp-server-git` and `mcp-server-fetch`, and the npm registry `time` field for the three npm servers, read 2026-12-06.
- OSV had no record for the three High ids on 2026-12-06.
- Single source: the vendor.
