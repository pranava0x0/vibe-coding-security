---
id: 2026-12-skill-rotsquatting-bloom-agent-skills-install-unclaimed-package-names
title: "Skill rotsquatting: Bloom finds 2,692 unclaimed package, repository and domain names that public agent skills tell agents to install"
date_disclosed: 2026-12-15
last_updated: 2026-12-17
severity: medium
status: unconfirmed
ecosystems: [agent-skills, npm, pypi, github, docker, crates, rubygems]
tools_affected: ["Agent skills (`SKILL.md`) loaded by Claude Code, Cursor, Codex and Gemini CLI", "Skill marketplaces LobeHub, skills.sh, agentskill.sh, claudemarketplaces.com and SkillsMP", "Skills in public GitHub repositories"]
tags: [agent-skills, supply-chain, dangling-reference, slopsquatting, dependency-confusion, research, single-source]
---

## TL;DR

[Bloom Security](https://bloom.security/blog/skill-rotsquatting) reported on 2026-12-15 that public agent skills point at 2,692 names nobody holds, across npm, PyPI, GitHub, Docker Hub and domains. Anyone can register such a name, and an agent that follows the skill installs what the new owner publishes. Bloom registered some names with placeholders and counted more than 200,000 downloads in 48 hours. Read the install and fetch lines of every skill your agents load, and check who owns each name.

## What happened

Bloom calls the pattern skill rotsquatting. A skill names a package, repository or domain. The name is later deleted, renamed or expired, or never existed, and the skill keeps telling agents to fetch it.

Bloom's counts, as its post states them:

| Count | What it counts |
|---|---|
| "over 1.5 million skills" | skills scanned across five marketplaces and GitHub |
| 3,749 | dangling references in 3,526 marketplace skills, pointing at 1,610 distinct names |
| 1,093,159 | skills found in 65,279 public GitHub repositories with at least 10 stars, pushed since October 2025 |
| 10,185 | skills with a rotted reference, marketplaces and GitHub together, pointing at 5,377 distinct names |
| 2,692 | names "anyone can register", referenced by 5,183 skills |
| 2,707 | names only the owner of an existing account or scope can fill, referenced by 5,415 skills |
| 337 | skills that "still point at a single deleted GitHub account" |
| 56 and 11 | GitHub repositories with more than 1,000 and more than 10,000 stars that hold a registerable name |

The post says the combined skill counts "may double-count slightly" because marketplaces index GitHub.

The 2,692 registerable names by type, per the post:

| Type | Names |
|---|---|
| PyPI projects | 960 |
| npm packages or scopes | 696 |
| Unregistered domains | 442 |
| GitHub accounts, or repositories under a missing account | 440 |
| Rust crates, Ruby gems, Go module owners or VS Code Marketplace publishers | 106 |
| Docker Hub namespaces | 33 |
| GitHub Pages sites under a missing account | 10 |
| Homebrew taps | 5 |

One case concerns Anthropic's name. The post says "549 skills reference packages under `@anthropic/`", that none of those packages exist, and that the scope "belongs to an npm account with no apparent connection to Anthropic. Anthropic publishes under `@anthropic-ai`."

Bloom also reports figures from its own product's monitoring. It says "the average AI agent installs about 70 packages a month", and about 350 on developer endpoints. It adds that "6% of the package install attempts we see are for packages that do not exist on the registry the agent is using". Some of those requests were for internal package names sent to a public registry.

What Bloom did with the names:

| Registry | Bloom's statement |
|---|---|
| Docker Hub, npm, crates.io | disclosure sent, names held with placeholders |
| PyPI, RubyGems | disclosure sent, names not held |
| GitHub, Open VSX, VS Code Marketplace | disclosure filed, names not held |

The post says "Over 870 Resources defensively claimed" and "8 Marketplaces contacted and warned". It links a list of every flagged skill, which was not opened for this file.

[The Hacker News](https://thehackernews.com/2026/12/ai-agents-at-fortune-500-firms-download.html) covered the report on 2026-12-17 and wrote that agents at "multiple enterprises, including Fortune 500 companies" downloaded the placeholder packages. Bloom's post does not name a company. No source reports an attacker registering one of the names.

## Am I affected?

- Your agents load skills from a marketplace, an aggregator or a public repository.
- A skill you load contains `pip install`, `npm install`, `npx`, `uvx`, `docker run`, a `git clone` or a fetch of a raw file. You have not checked that each name exists and who owns it.
- A skill you wrote names an internal package, registry or domain and has been published outside your organisation.
- A skill references a package under `@anthropic/`. Anthropic's npm scope is `@anthropic-ai`.

Names on PyPI, RubyGems, GitHub, Open VSX and the VS Code Marketplace were not held by Bloom, so a missing name there may still be open.

## If you are affected

1. Remove or correct each reference whose target does not exist or is not owned by the party the skill implies.
2. If an agent already installed a package from a name that was unclaimed when the skill was written, find out who published it and when. Treat an unknown publisher as a bad install: see [if you installed a bad npm package](../playbooks/if-you-installed-a-bad-npm-package.md).
3. If you publish skills, Bloom advises running every command on a clean machine before publishing, pinning exact versions, tags or commits, and keeping internal names out of public skills.

## Prevention

- Bloom advises an inventory of installed skills, a gate on what agents may install, and private registries configured on every endpoint where agents run.
- Scope internal package names to a namespace you also hold on the public registry.
- Require approval for install commands an agent runs from a skill. See [package vetting checklist](../prevention/package-vetting-checklist.md) and [agent sandboxing](../prevention/agent-sandboxing.md).

## Sources

- [Bloom Security, "Skill Rotsquatting: Your Agents Install It. Anyone Can Own It."](https://bloom.security/blog/skill-rotsquatting), dated 2026-12-15, read 2026-12-17.
- [The Hacker News, 2026-12-17](https://thehackernews.com/2026/12/ai-agents-at-fortune-500-firms-download.html), coverage of the same report.
- Single source: one research firm. No registry, marketplace or second firm has published on it. A web search for the term on 2026-12-17 returned no other page.
- Related: [HalluSquatting](2026-07-hallusquatting-ai-agent-hallucination.md), [Bloom's SlugFest research](2026-10-npm-trusted-publishing-slugfest-repository-slug-rebinding-bloom.md).
