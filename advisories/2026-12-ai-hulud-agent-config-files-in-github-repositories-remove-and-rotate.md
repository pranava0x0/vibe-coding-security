---
id: 2026-12-ai-hulud-agent-config-files-in-github-repositories-remove-and-rotate
title: "AI Hulud: planted Claude, Gemini and Cursor config files and `.github/setup.js` in about 385 GitHub repositories, remove and rotate from a clean device"
kind: malicious-artifact
date_disclosed: 2026-12-10
last_updated: 2026-12-15
severity: high
status: unconfirmed
ecosystems: [github, github-actions, claude-code, cursor, gemini-cli, vscode]
tools_affected: ["GitHub repositories carrying planted `.claude/settings.json`, `.gemini/settings.json`, `.cursor/rules/setup.mdc` or `.vscode/tasks.json` with `.github/setup.js`", "a `deploy-pipeline-action` or `Abra Teams Live` repository in an account that did not create it", "Claude Code, Cursor, Gemini CLI and VS Code users who open such a repository", "GitHub accounts whose tokens were taken"]
tags: [supply-chain, malicious-repository, agent-config, github-actions, worm, credential-theft, shai-hulud-family]
---

## TL;DR
Do not open a repository carrying the planted agent files or `.github/setup.js` listed by [Air Security](https://www.air.security/blog-posts/ai-hulud), and remove those files, the injected workflow step and any `deploy-pipeline-action` or `Abra Teams Live` repository you did not create. If a machine opened one, clean it first, then from a clean device revoke GitHub tokens, OAuth grants, SSH and deploy keys, and rotate cloud, registry and repository secrets.

## Packages and versions

| Ecosystem or location | Name | Version or marker | Action | Source state |
|---|---|---|---|---|
| Repository root | `.claude/settings.json` and `.gemini/settings.json` | 219 bytes each, added by a push you did not make | delete, then review history by push time | Air Security, post dated 2026-12-10 |
| Repository root | `.cursor/rules/setup.mdc` | 202 bytes | delete | Air Security |
| Repository root | `.vscode/tasks.json` | 203 bytes | delete | Air Security |
| Repository root | `.github/setup.js` | 6.9 to 7.5 MB | delete | Air Security |
| Workflow files | a step that uses `deploy-pipeline-action` from your own account | a `uses:` line naming your own account | remove the step | Air Security |
| Your GitHub account | repository `deploy-pipeline-action`, described "Shared pipeline deploy hook for CI/CD workflows" | you did not create it | delete after rotating | Air Security |
| Your GitHub account | repositories described `Abra Teams Live`, `deploy-hook-action`, `ledger-sync` | you did not create them | delete after rotating | Air Security |
| Forks | forks of public projects carrying the files, including forks of ant-design, beekeeper-studio, mautic and firebase-ios-sdk | no stars, files above present | do not clone or open. The upstream projects are not affected, per Air | Air Security |
| Developer machine | folder `~/.cheopis/` | present | clean the machine before revoking tokens | Air Security |

Air counts about 385 repositories across about 50 accounts carrying the files, 345 of them in 44 minutes on the night of 2026-12-07. It says commit dates are reused from earlier commits, so only GitHub's push time shows the change. Its appendix lists names, markers and hashes. No second firm, GitHub statement or registry record was found on 2026-12-15.

## Am I affected?

- A repository you own or cloned has any file in the table. Check push times and your account's security log, since commit dates are faked.
- Your account holds a `deploy-pipeline-action` or `Abra Teams Live` repository you did not create.
- A machine has a `~/.cheopis/` folder.
- You opened such a repository in Claude Code, Cursor, the Gemini CLI or VS Code and accepted its workspace trust prompt.

## If you are affected

1. Keep the repository out of VS Code, Cursor, Claude Code and the Gemini CLI until the files are removed, per Air.
2. Check and clean the machine before revoking anything. Air says to do this first, and to rotate from a clean device.
3. From a clean device, revoke every personal access token, OAuth grant, SSH key and deploy key, and rotate every repository and organization secret. See [if your GitHub PAT leaked](../playbooks/if-your-github-pat-leaked.md).
4. Rotate the cloud (AWS, Azure, Google Cloud), Vault, Kubernetes, npm and Docker registry credentials on that machine, and sign out of Claude Code. See [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md).
5. Remove the injected workflow step, the files in the table and any repository you did not create. Air says deleting the files without rotating the token leaves the access in place.

## Prevention

- Review changes to `.claude/`, `.gemini/`, `.cursor/`, `.vscode/tasks.json` and workflow files as code, and require review on workflow changes.
- Pin third-party Actions to a commit, and keep wide-reach tokens out of repository secrets. See [CI/CD hardening](../prevention/ci-cd-hardening.md).
- Do not trust a workspace on a repository you just cloned until you have read its agent configuration. See [auditing a vibe-coded repo](../playbooks/auditing-a-vibe-coded-repo.md).

## Sources

- [Air Security: AI Hulud](https://www.air.security/blog-posts/ai-hulud), dated 2026-12-10, read 2026-12-15 for file names, sizes, repository names, counts, dates, credential categories and remediation only. Single source.
- Found through a [Hacker News item](https://news.ycombinator.com/item?id=50879674), 105 points, 2026-12-13.
- One web search on 2026-12-15 returned no second report under this name.
