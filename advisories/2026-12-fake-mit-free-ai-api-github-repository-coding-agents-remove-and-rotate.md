---
id: 2026-12-fake-mit-free-ai-api-github-repository-coding-agents-remove-and-rotate
title: "Fake MIT free AI API repository and Blender MCP add-on lures on GitHub: remove the provider entry and rotate credentials"
kind: malicious-artifact
date_disclosed: 2026-12-06
last_updated: 2026-12-07
severity: high
status: unconfirmed
ecosystems: [github, opencode, codex, blender, mcp]
tools_affected: ["OpenCode and Codex pointed at the fake API host", "other coding agents that accept an OpenAI-compatible endpoint, per SafeDep", "Windows machines that ran the installer or the Blender add-on archive"]
tags: [supply-chain, malicious-repository, coding-agents, model-provider, windows, single-source]
---

## TL;DR
Remove any agent configuration that points at the API offered by the GitHub repository `rinbayconra1977/mit-institute-free-ai-api`, and do not install the Blender MCP add-on archives in the table, per [SafeDep](https://safedep.io/blog/fake-mit-ai-api-coding-agents-stealc). If a Windows machine used either, rotate browser-saved passwords, developer tokens, cloud credentials and AI provider keys from another machine.

## Packages and versions

| Ecosystem | Name | Bad versions | Clean version or action | State per SafeDep, 2026-12-06 |
|---|---|---|---|---|
| GitHub repository | `rinbayconra1977/mit-institute-free-ai-api` | all. Created 2026-12-04 | remove. Do not use the API it advertises | online, about 1.5k stars |
| GitHub repository | `okimesem1983/blender-ai-mcp-addon`, archive `blender-ai-mcp-addon-v1.0.0.zip` | all | remove. No clean release | online, about 1.43k stars |
| GitHub repository | `linknimiball1974/ai-texture-forge` | all | remove. No clean release | online, about 684 stars |
| GitHub repository | `LiCinCan/blender-ai-mcp-addon` | all. Reported October 2026 | remove | no longer on GitHub |

SafeDep dates the API's domain registration to 2026-12-03 and says the API was still answering on 2026-12-06. It describes the Blender repositories as a related campaign, with at least 11 such repositories in November 2026. This is one firm's report. No GitHub or MIT statement was found, and the repositories were not opened for this file.

## Am I affected?

- Search project and user agent configuration for a model provider or base URL you did not set. SafeDep names OpenCode and Codex.
- SafeDep lists these on Windows. A `MIT-FREE-AI` folder with a `python-315` subfolder under the local application data directory.
- `agent.ps1` and `connector.log` under `FreeAI` in the roaming application data directory.
- A Run value named `FreeAIConnector` for the current user, and `ms_log.txt` in the temp directory.
- From the Blender archive: `hjaksdhk1242kjha.txt` in the temp directory.

## If you are affected

SafeDep's steps:

1. Disconnect the machine from the network.
2. Reset passwords for accounts saved in its browsers, and turn on two-factor authentication where it is off.
3. Sign out all active sessions for those accounts, including source hosting, cloud, email and chat.
4. Rotate developer tokens, cloud credentials, package registry tokens and AI provider API keys.
5. Move funds out of any cryptocurrency wallet on the machine.
6. Reinstall Windows.
7. Remove project configuration files that point an agent at the fake API host.

See also [if your local AI agent was exploited](../playbooks/if-your-local-ai-agent-was-exploited.md) and [if an MCP server was malicious](../playbooks/if-an-mcp-server-was-malicious.md).

## Prevention

- Treat a model provider URL like a dependency. Review it in project files before an agent uses it.
- Keep approval prompts on for shell commands. See [agent sandboxing](../prevention/agent-sandboxing.md).
- SafeDep advises caution with popular repositories that were created recently or claim an institution without proof. See the [package vetting checklist](../prevention/package-vetting-checklist.md).

## Sources

- [SafeDep: fake MIT AI API and coding agents](https://safedep.io/blog/fake-mit-ai-api-coding-agents-stealc), 2026-12-06, read 2026-12-07 through a summarizing fetch. Repository names, dates, file names, credential categories and steps.
- Single source. No second firm, registry record or vendor statement was found on 2026-12-07.
