---
id: 2026-12-amazon-q-language-servers-mcp-consent-command-injection-five-cves-fixed-1-81-0
title: "Amazon Q Developer language servers: five CVEs in MCP consent, code review and workspace checks; fixed in 1.81.0"
date_disclosed: 2026-12-01
last_updated: 2026-12-02
severity: high
status: patched
ecosystems: [npm, vscode, jetbrains, eclipse, visual-studio, aws]
tools_affected: ["Language Servers for AWS before 1.81.0", "@aws/lsp-codewhisperer before 0.0.130", "Amazon Q Developer plugins for VS Code, JetBrains, Eclipse and Visual Studio"]
tags: [amazon-q, language-servers, mcp, consent-bypass, command-injection, symlink, workspace-boundary, incomplete-fix, patched]
---

## TL;DR
Language Servers for AWS before 1.81.0, the runtime under the Amazon Q Developer IDE plugins, let crafted workspace content make the agent run commands with the user's privileges, per [AWS bulletin 2026-206](https://aws.amazon.com/security/security-bulletins/rss/2026-206-aws/). Four more CVEs cover MCP server consent and symbolic links in the workspace. Three are remaining issues from fixes AWS shipped earlier. Update the plugin and restart the IDE.

## What happened

AWS published the bulletin on 2026-12-01. The runtime is on npm as `@aws/lsp-codewhisperer`.

| CVE | What the bulletin says | Affected runtime | Fixed runtime | Fixed npm | CNA score, CVSS 4.0 |
|---|---|---|---|---|---|
| CVE-2026-137933 | The code review tool passed agent-supplied file paths to a shell command. Crafted content in an opened workspace could make the agent run commands. "The user does not need to request a code review." | before 1.81.0 | 1.81.0 | 0.0.130 | 8.5 |
| CVE-2026-137931 | The MCP consent fingerprint missed some environment variables and headers. A changed configuration could run code "without a new consent prompt". Needs registry mode and an approved workspace MCP server from npm or PyPI. | 1.65.0 to before 1.78.0 | 1.78.0 | 0.0.127 | 7.3 |
| CVE-2026-137932 | The MCP consent check accepted the fingerprint or the workspace "instead of requiring both" | 1.65.0 to before 1.71.0 | 1.71.0 | 0.0.120 | 7.3 |
| CVE-2026-137935 | A symbolic link whose outside target did not yet exist counted as inside the workspace, so a file write could land outside | 1.69.0 to before 1.74.0 | 1.74.0 | 0.0.123 | 8.5 |
| CVE-2026-137934 | The shell tool's boundary check did not resolve symbolic links, so read-only commands could read outside files with no prompt | before 1.81.0 | 1.81.0 | 0.0.130 | 6.7 |

Scores are from the Amazon CNA records, read on 2026-12-02.

Limits the bulletin states:

- CVE-2026-137933 affects only the VS Code and JetBrains plugins. Eclipse and Visual Studio do not register the code review tool.
- For CVE-2026-137934, commands classed as modifying, destructive or network-capable still needed approval. The read "does not by itself deliver them to the actor".
- For CVE-2026-137935, the destination file must not exist and its parent directory must be writable.

The bulletin calls CVE-2026-137931 and CVE-2026-137932 remaining issues in the fix for CVE-2026-12957, and CVE-2026-137935 a remaining issue in the fix for CVE-2026-12958. Those two are in [the Amazon Q MCP workspace file](2026-06-amazon-q-mcp-workspace-rce.md).

[The npm registry](https://registry.npmjs.org/@aws%2Flsp-codewhisperer) shows 0.0.130 published on 2026-10-08 and `latest` 0.0.135 on 2026-11-18. The bulletin followed on 2026-12-01.

## Am I affected?

The bulletin says the plugin version alone does not show which runtime is in use. Plugins "normally load the latest compatible" runtime when the IDE starts, and downloading it needs network access.

You may be on an old runtime if the IDE has no network access to the download, if the runtime is pinned, or if a fallback runtime is in use. The bulletin names those three cases.

For a project that depends on the npm package:

```bash
npm ls @aws/lsp-codewhisperer
```

The bulletin's npm ranges for CVE-2026-137933 and CVE-2026-137934 start at 0.0.65 and 0.0.33 and end below 0.0.130.

## If you are affected

1. Update the Amazon Q Developer plugin and restart the IDE.
2. On an offline or pinned install, move the runtime to 1.81.0 or later.
3. Patch forks. The bulletin asks for "any forked or derivative code" to take the fixes.
4. If you opened an untrusted repository in VS Code or JetBrains with an older runtime, treat it as having been able to run commands. Follow [the local agent playbook](../playbooks/if-your-local-ai-agent-was-exploited.md).

## Prevention

- Review workspace MCP server configuration in a cloned repository before approving it. See [MCP hygiene](../prevention/mcp-hygiene.md).
- Open untrusted repositories in a container or a throwaway profile. See [agent sandboxing](../prevention/agent-sandboxing.md).

## Sources

- [AWS security bulletin 2026-206-AWS](https://aws.amazon.com/security/security-bulletins/rss/2026-206-aws/), 2026-12-01: descriptions, ranges, fixed versions and limits. Single source: the vendor.
- CVE records from the Amazon CNA, published 2026-12-01: [CVE-2026-137931](https://cveawg.mitre.org/api/cve/CVE-2026-137931), [CVE-2026-137932](https://cveawg.mitre.org/api/cve/CVE-2026-137932), [CVE-2026-137933](https://cveawg.mitre.org/api/cve/CVE-2026-137933), [CVE-2026-137934](https://cveawg.mitre.org/api/cve/CVE-2026-137934), [CVE-2026-137935](https://cveawg.mitre.org/api/cve/CVE-2026-137935).
- [npm registry, @aws/lsp-codewhisperer](https://registry.npmjs.org/@aws%2Flsp-codewhisperer): publish times.
