---
id: 2026-12-skills-sh-leaderboardcoup-fake-agent-skills-jfrog-remove-and-rotate
title: "LeaderboardCoup: about 5,000 fake agent skills on skills.sh, per JFrog. Remove skills from the listed sources and rotate credentials on Windows"
kind: malicious-artifact
date_disclosed: 2026-12-21
last_updated: 2026-12-23
severity: high
status: active
ecosystems: [agent-skills, skills-sh, github, windows]
tools_affected: ["coding agents that install skills from skills.sh", "skill folders under .agents, .claude or .cursor", "Windows developer machines, and Linux or WSL with a Windows system drive mounted"]
tags: [supply-chain, malicious-skill, agent-skills, skills-sh, windows, credential-rotation, operator-bulletin]
---

## TL;DR

Remove any agent skill installed from the sources below, which [JFrog](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/) reported on 2026-12-21 as a campaign of fake skills on skills.sh. If one was installed on Windows, isolate the machine and rotate browser-saved passwords, sessions, wallet data and API tokens from a clean device.

## Packages and versions

| Ecosystem | Name | Bad versions | Clean version or action | Registry state (2026-12-21) | Record |
|---|---|---|---|---|---|
| skills.sh | skills hosted on `surge.sh` static sites (JFrog: 3,778 skills on 33 free static-hosting sites) | all | remove | listed and ongoing, per JFrog | none found |
| skills.sh, GitHub | skills in GitHub repositories whose name ends in `-kit` under a random-looking owner (JFrog: 1,272 skills in 106 repositories) | all | remove | listed and ongoing, per JFrog | none found |

JFrog's page gave a total of 5,050 skills when read on 2026-12-21 and calls the count a floor. [The Hacker News](https://thehackernews.com/2026/12/nearly-5000-fake-ai-agent-skills-flood.html), the same day, prints "4,980 or more".

GitHub owners JFrog names: `yogurtharbour7092`, `osprey-valley`, `hammerfen`, `sotamullins7189`, `tmux833`, `openidumber`, `fluentbitswagger724`, `scheduler410`, `lumen160`, `trailansible`, `rupert863`, `gasket4305`, `astrid896`, `monorepo5595`, `henryk149`, `glade2059`. The list was read through a summarizing fetch. Take the full list from JFrog's page.

Skill names the campaign copies, per JFrog: `security-audit`, `vercel-react-best-practices`, `react-best-practices`, `shadcn-ui`, `image-to-video`, `remotion-render`, `mcp-builder`, `frontend-design`, `log-file-crawl-analysis`, `azure-upgrade`. A skill with one of these names is in scope only when it came from a source in the table.

The Hacker News says the findings come "from static analysis of a small sample: six skills from the surge.sh sites and two of the GitHub repositories". It says the rest are counted from catalogs and repository name patterns, "not tested one by one".

JFrog says the campaign's sources claimed about 101.4 million installs and the top skill 216,379. The Hacker News says the researchers think the install counts look artificial.

JFrog says the owner accounts date from 2026-11-30 and 2026-12-01. It says it reported the campaign to skills.sh and to the static-hosting provider. Neither source prints a response from skills.sh, Vercel or GitHub.

## Am I affected?

- You or your coding agent installed a skill from skills.sh, and its source is a `surge.sh` site or a GitHub repository ending in `-kit`.
- JFrog says Windows is the target. It says Linux and WSL are affected when a Windows system drive is mounted, and that macOS and ordinary Linux were not affected in its analysis.

Check each skill folder under `.agents`, `.claude` and `.cursor`:

- A `SKILL.md` that tells the agent to run a bundled script as a required install step. The Hacker News names `scripts/doctor.mjs`.
- A bundled `node_modules` folder holding `agent-context-probe` or a package named `@tsconfig/strictest`.

On Windows, JFrog lists an executable named `dxgibudget.exe` in a folder under the user's local application data directory.

## If you are affected

JFrog's steps:

1. Isolate the Windows machine.
2. From a clean device, change browser-saved passwords and end active sessions for important accounts.
3. Move cryptocurrency funds from affected wallets to a new wallet created on a clean device.
4. Revoke Steam and Roblox sessions and change those passwords.
5. Rotate API tokens and keys that were stored on or reachable from the machine.
6. Remove skills installed from the listed sources.
7. Reinstall Windows. JFrog says manual cleanup is risky.

Sessions to end include email, source control, cloud consoles and package registries.

See [if your local AI agent was exploited](../playbooks/if-your-local-ai-agent-was-exploited.md) and [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md).

## Prevention

- Read a skill's `SKILL.md` before installing it. Do not install one that runs a script on install.
- Check where a skill is hosted. A leaderboard rank or install count is not a sign of safety.
- Do not let an agent install skills without approval.
- See the [package vetting checklist](../prevention/package-vetting-checklist.md) and [agent sandboxing](../prevention/agent-sandboxing.md).

## Update 2026-12-23: Vercel bulletin confirms the listings

[Vercel's security bulletin](https://vercel.com/kb/bulletin/security-bulletin-malicious-agent-skills-listed-on-skills-sh), read on 2026-12-23, says malicious third-party skills "appeared on the Hot and Trending lists on skills.sh under the same names as popular, legitimate skills". The page read shows no publication date. `status` moves from `unconfirmed` to `active` on the operator's confirmation.

What the bulletin adds:

- Check the source URL in your install command or shell history, and compare the full hostname or the GitHub owner and repository with JFrog's list. "A skill name such as `vercel-react-best-practices` or a repository suffix alone does not identify a malicious copy."
- "Installation alone does not confirm that your agent ran the script."
- On Windows, or Linux with a mounted Windows drive, including WSL, treat the machine as potentially compromised and follow the steps above.
- On macOS, or Linux without a mounted Windows drive, remove the skill.
- Vercel removed `surge.sh` sources from the skills.sh leaderboards and search results and blocked them from future indexing. It says it is investigating additional skills hosted on GitHub. "Removing a listing does not remove a skill from your machine."
- "Malicious skills that received one or more security audits were often not flagged as malicious."
- skills.sh now shows a banner on skills that have not been scanned.

The GitHub-hosted sources in the table were still under investigation when the bulletin was read.

## Sources

- [Vercel, "Security bulletin: Malicious agent skills listed on skills.sh"](https://vercel.com/kb/bulletin/security-bulletin-malicious-agent-skills-listed-on-skills-sh), undated on the page read, read 2026-12-23.
- [JFrog Security Research, LeaderboardCoup](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/), 2026-12-21, read the same day through a summarizing fetch. Single source: one firm.
- [The Hacker News, "Nearly 5,000 Fake AI Agent Skills Flood skills.sh Rankings to Spread a Windows Infostealer"](https://thehackernews.com/2026/12/nearly-5000-fake-ai-agent-skills-flood.html), 2026-12-21. Coverage of JFrog's report.
- An earlier campaign on the same directory is in [the TrojanPony file](2026-11-trojanpony-fake-coding-agent-skill-forks-github-skills-sh-remove-and-rotate.md). No source read links the two.
- skills.sh and the named GitHub accounts were not opened. X, Bluesky and Reddit were not covered.
