---
id: 2026-11-trojanpony-fake-coding-agent-skill-forks-github-skills-sh-remove-and-rotate
title: "TrojanPony fake coding-agent skills and plugins on GitHub and skills.sh: remove them and rotate GitHub tokens"
kind: malicious-artifact
date_disclosed: 2026-11-26
last_updated: 2026-12-08
severity: high
status: active
ecosystems: [github, agent-skills, claude-code, windows]
tools_affected: ["coding agents that install skills or plugins from GitHub repositories or skills.sh", "Claude Code skills and plugins folders on Windows", "repositories whose maintainer installed one of the listed skills"]
tags: [supply-chain, malicious-skill, agent-skills, github, windows, credential-rotation]
---

## TL;DR

Remove any skill or plugin from the list below that came from the GitHub account `0xwilliamortiz` or one of its forks, per [AIR Research](https://www.air.security/blog-posts/trojanpony). If one ran on a Windows machine, reimage it and rotate every credential it held, starting with GitHub tokens.

## Packages and versions

AIR's post is dated 2026-11-26. [StepSecurity](https://www.stepsecurity.io/blog/trojanpony-fake-ai-agent-skill-forks-analysis) followed on 2026-12-02. Neither gives version numbers for the skills. AIR says the account published between 2026-07-26 and 2026-08-01, and StepSecurity dates the first upload to 2026-07-20.

| Ecosystem | Name | Bad versions | Clean version or action | Registry state (date checked) | Record |
|---|---|---|---|---|---|
| GitHub skill | `ponytail-improved` | every copy | remove; use the original author's `ponytail` | account deleted, 125 forks listed by AIR (2026-11-26) | AIR, StepSecurity |
| GitHub skill | `andrej-karpathy-skills` | copies from the account and its forks | remove; no clean copy from this publisher | 48 forks listed by AIR (2026-11-26) | AIR, StepSecurity |
| GitHub skill | `agents-council` | every copy | remove | 35 forks listed by AIR (2026-11-26) | AIR |
| GitHub skill | `openclaude-improved` | every copy | remove | 36 forks listed by AIR (2026-11-26) | AIR |
| GitHub skill | `humanizer-cli` | every copy | remove | 67 forks listed by AIR. Listed on SkillsLLM (2026-11-26) | AIR, StepSecurity |
| GitHub skill | `ratchet` | copies from the account and its forks | remove | 85 forks listed by AIR (2026-11-26) | AIR |
| GitHub skill | `FlashKDA` | copies from the account and its forks | remove | 13 forks listed by AIR (2026-11-26) | AIR |
| GitHub skill | `yoinks` | copies from the account and its forks | remove | 3 forks listed by AIR (2026-11-26) | AIR |
| GitHub skill | `claude-code-skills`, a book-to-skill skill | copies from the account and its forks | remove | 1 fork listed by AIR (2026-11-26) | AIR |
| skills.sh listing | 12 skills from the deleted account | every listing | do not run the install command | still listed, per StepSecurity (2026-12-02) | StepSecurity |
| GitHub repository | AI-app lures `rightform`, `studsmith`, `PromptReel` | v0.1.0 (2026-11-08), v0.2.0 (2026-11-13) | remove | not stated | AIR |
| GitHub repository | `learning-cmake` and about 20 repositories under the `Akagi201` and `longcipher` accounts | commits pushed with a stolen token | check history for commits and workflows the owner did not make | attacker commits force-pushed out, per StepSecurity (2026-12-02) | AIR, StepSecurity |

AIR counts 487 public repositories "at the time of writing". StepSecurity counts 500 forks owned by 339 accounts, all still live six days after disclosure. The two counts use different dates and this file does not reconcile them. AIR says skills.sh showed one of the skills with three security audits marked PASS on 2026-11-26.

AIR says the affected operating system is Windows. StepSecurity names a `taste-skill` listing that AIR's report does not. No registry record or vendor statement from GitHub or skills.sh was found.

## Am I affected?

- List the skills and plugins your agent has installed, for example under `~/.claude/skills` and `~/.claude/plugins`, and compare the names with the table.
- Check where each one came from. A copy from `0xwilliamortiz`, or from a fork with a generated-looking account name, is in scope.
- AIR's file indicators: an `.exe` file with `gup.xml` and `libcurl.dll` beside it inside a skill, plugin or repository folder, and a `RuntimeBroker.exe` under `C:\ProgramData\Windows\Microsoft\`. AIR notes the legitimate file of that name is in `System32`.
- The full list of executable names is in AIR's post.
- On macOS and Linux, neither firm reports an effect. Remove the skill anyway.

## If you are affected

AIR's steps:

1. Isolate any machine where a listed skill or plugin was installed or run.
2. If it ran, reimage the machine.
3. From a clean device, rotate every credential used on that machine, starting with GitHub tokens.
4. Check the GitHub security log for commits or workflows you did not make.
5. Rotate CI secrets in repositories and organizations the machine's tokens could reach.

See [if your GitHub PAT leaked](../playbooks/if-your-github-pat-leaked.md) and [if your local AI agent was exploited](../playbooks/if-your-local-ai-agent-was-exploited.md).

## Prevention

- Install a skill only from its original author. Both firms say an "improved" copy with fast star growth is a warning sign.
- StepSecurity's advice: treat a skill that ships an executable as a binary package, and read what it launches, not its README.
- A marketplace audit badge is not proof. AIR reports PASS marks on a listed skill.
- See [package vetting checklist](../prevention/package-vetting-checklist.md) and [agent sandboxing](../prevention/agent-sandboxing.md).

## Sources

- [AIR Research: TrojanPony](https://www.air.security/blog-posts/trojanpony), 2026-11-26. Names, counts, file indicators and steps. Read through a summarizing fetch on 2026-12-08.
- [StepSecurity: TrojanPony fake AI agent skill forks analysis](https://www.stepsecurity.io/blog/trojanpony-fake-ai-agent-skill-forks-analysis), 2026-12-02. Fork and account counts, skills.sh listings, the hijacked repositories. Read through a summarizing fetch on 2026-12-08.
- [CSO Online: Trojanized AI coding skills steal credentials and propagate malware](https://www.csoonline.com/article/4254936/trojanized-ai-coding-skills-steal-credentials-and-propagate-malware.html), 2026-11-30. Outlet account of AIR's report.
- [The Hacker News weekly recap](https://thehackernews.com/2026/12/weekly-recap-exchange-0-day-iphone.html), 2026-12-07, where the item surfaced.
- Not opened: skills.sh, SkillsLLM and the GitHub repositories.
