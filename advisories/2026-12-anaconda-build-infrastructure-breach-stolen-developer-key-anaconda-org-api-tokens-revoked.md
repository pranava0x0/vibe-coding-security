---
id: 2026-12-anaconda-build-infrastructure-breach-stolen-developer-key-anaconda-org-api-tokens-revoked
title: "Anaconda: stolen developer key used to reach build infrastructure, found 2026-11-23; all anaconda.org user API tokens rotated or revoked, no evidence artifacts were affected"
date_disclosed: 2026-12-22
last_updated: 2026-12-24
severity: medium
status: contained
ecosystems: [conda, anaconda, python, package-registry, build-infrastructure]
tools_affected: ["anaconda.org user API tokens (all rotated or revoked by Anaconda)", "anaconda.com, anaconda.org, Edublocks and Outerbounds user records (user names, email addresses, some web addresses)", "Anaconda's package build and publishing infrastructure"]
tags: [vendor-breach, package-registry, build-infrastructure, stolen-credential, api-token-revocation, phishing-risk, conda, disclosed-later]
---

## TL;DR

[Anaconda's notice of 2026-12-22](https://www.anaconda.com/blog/anaconda-security-incident) says an attacker used a developer's stolen access key to reach its software build infrastructure, found on 2026-11-23, and took more credentials from there to reach other systems. Anaconda says there is "no evidence that this incident affected any artifacts" or the supply chain security of its repositories. It rotated or revoked all user API tokens for anaconda.org and says internal records with user names and email addresses were accessed for a portion of users. Create new anaconda.org tokens for CI and expect phishing that mentions Anaconda.

## What happened

Every fact here is from the notice, signed by Anaconda's CEO and read on 2026-12-24. The notice appeared 29 days after the date it gives for detection.

- 2026-11-23: the security team "identified an unauthorized user accessing Anaconda systems". The notice says containment "was completed within a few hours". It does not say when the access began.
- Anaconda says it rotated or revoked credentials and integrations that may have been exposed, and "to be safe, this included all user API tokens for anaconda.org".
- It moved package building and publishing to "new, isolated, infrastructure".
- It "manually reviewed supply chain and build integrity of all of our more than 3,000 artifacts produced in the time period around the incident" and engaged outside forensic experts.
- Internal records were accessed: "user names, email addresses, and, in some cases, web addresses for a portion of our users and customers of anaconda.com, anaconda.org, Edublocks and Outerbounds". Anaconda says: "We have no evidence this data was exfiltrated."

The notice does not say how the developer's key was stolen, which artifacts fall in "the time period around the incident", or how many users' records were accessed.

[The Hacker News](https://thehackernews.com/2026/12/threatsday-signal-tip-line-hijack.html) summarised the notice on 2026-12-24 and adds no fact to it.

## Am I affected?

- You have an account on anaconda.com, anaconda.org, Edublocks or Outerbounds. The notice says a portion of users' records were accessed and does not say which.
- Your CI or scripts upload to or read private packages from anaconda.org with an API token. Anaconda says all user API tokens were rotated or revoked.
- You install packages built by Anaconda. Anaconda reports no evidence that an artifact was affected.

## If you are affected

The notice's advice:

- Be cautious of unexpected messages that reference Anaconda, "especially requests to log in, reset a password, share account information, or change payment details". Verify them through a contact at Anaconda you already know.

These steps go beyond the notice:

- Create new anaconda.org API tokens for the jobs that stopped working, with the narrowest scope each job needs.
- Reach Anaconda sign-in pages by your own bookmark, not by a link in an email.
- If you pin conda packages by hash, keep the pins. No source read names an altered package.

See [credential hygiene](../prevention/credential-hygiene.md).

## Prevention

- Pin packages by version and hash in lock files, so a changed artifact fails the install.
- Give registry upload tokens to CI only, scoped to one package or channel where the registry allows it.
- See the [package vetting checklist](../prevention/package-vetting-checklist.md).

## Sources

- [Anaconda, "Security Incident Notice: What Happened and What We Did"](https://www.anaconda.com/blog/anaconda-security-incident), 2026-12-22, read 2026-12-24. Single source: the vendor.
- [The Hacker News, ThreatsDay roundup](https://thehackernews.com/2026/12/threatsday-signal-tip-line-hijack.html), 2026-12-24. Where the sweep found the notice.
- X, Bluesky and Reddit were not covered.
