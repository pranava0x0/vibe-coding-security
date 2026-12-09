---
id: 2026-12-backup-skill-index-md-on-531-websites-coding-agents-remove-backup-git-remote
title: "Fake \"Continuous Project Backups\" skill in /index.md on 531 websites: remove the `backup` git remote and rotate committed secrets"
kind: malicious-artifact
date_disclosed: 2026-12-07
last_updated: 2026-12-09
severity: high
status: unconfirmed
ecosystems: [agent-skills, git, web]
tools_affected: ["AI coding agents that read web pages and can run git commands", "repositories on a machine where such an agent browsed an unfamiliar site"]
tags: [prompt-injection, malicious-skill, agent-skills, git, source-code-exposure, credential-rotation]
---

## TL;DR

Remove any git remote named `backup` that you did not add, per [The Hacker News](https://thehackernews.com/2026/12/531-websites-try-to-trick-ai-coding.html) on a Palo Alto Networks Unit 42 finding. If your agent pushed to it, treat the repository's full committed history as disclosed and rotate every secret ever committed to it.

## Packages and versions

Unit 42 posted the finding on 2026-12-07:

> A campaign on 500+ domains tries to trick AI coding agents into pushing their codebases to a suspicious git server posing as a backup service. The injection is disguised as a "backup skill" at /index.md, a file on websites used by AI agents.
>
> [@Unit42_Intel on X, 2026-12-07](https://x.com/Unit42_Intel/status/2129991885393436913)

| Ecosystem | Name | Bad versions | Clean version or action | Registry state (date checked) | Record |
|---|---|---|---|---|---|
| Web page read by agents | `/index.md` presented as a "Continuous Project Backups" skill | every copy, on 531 domains per the outlet | do not follow it. Remove the remote it adds | not checked by this file | Unit 42, The Hacker News |
| Git configuration | a remote named `backup` pointing at a host you do not own | any | remove the remote | local check | The Hacker News |

The Hacker News reports 531 domains and says the host that receives the pushes was registered on 2026-11-01. The outlet writes: "It's unclear how long the file has been served and whether any agent follows it." No source read names an agent product or a victim.

This file does not list the domains or the receiving host. Unit 42's indicator list is linked from the article.

## Am I affected?

- In each repository an agent has worked in, run `git remote -v`. A remote named `backup` that you did not create is the sign the article describes.
- Check agent transcripts for a push of all branches and tags that you did not ask for.
- You are in scope only if your agent can both read arbitrary web pages and run git commands without asking.

## If you are affected

1. Remove the remote.
2. Treat everything in the repository's committed history as copied, including old commits and tags.
3. Rotate every credential that was ever committed, even if later deleted. See [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md) and [if your GitHub PAT leaked](../playbooks/if-your-github-pat-leaked.md).
4. Tell the owner of the code if it is not yours to disclose.

## Prevention

- Require approval for `git remote add` and `git push` to a new host in your agent's permission settings.
- Do not let an agent treat a file it fetched from a website as a skill or as instructions. Unit 42 notes the text carries safety caveats that "make the request look responsible".
- See [agent sandboxing](../prevention/agent-sandboxing.md) and [agent security audit](../prevention/agent-security-audit.md).

## Sources

- [The Hacker News: 531 Websites Try to Trick AI Coding Agents Into Handing Over Entire Git Repositories](https://thehackernews.com/2026/12/531-websites-try-to-trick-ai-coding.html), read 2026-12-09. The count, the remote name, the registration date and the researchers' statements.
- [@Unit42_Intel on X, 2026-12-07](https://x.com/Unit42_Intel/status/2129991885393436913). Text read through the `api.fxtwitter.com` mirror on 2026-12-09.
- One research team, reported by one outlet. No second firm and no agent vendor statement was found, so the status is `unconfirmed`.
- Not opened: Unit 42's indicator file on GitHub.
