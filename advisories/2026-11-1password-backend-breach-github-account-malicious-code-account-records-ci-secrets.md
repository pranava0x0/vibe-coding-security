---
id: 2026-11-1password-backend-breach-github-account-malicious-code-account-records-ci-secrets
title: "1Password: a GitHub token stolen through a fake job interview let an attacker deploy backend code and copy account records; vaults not affected"
date_disclosed: 2026-11-25
last_updated: 2026-12-18
severity: high
status: contained
ecosystems: [saas, 1password, github, ci-cd]
tools_affected: ["1Password accounts", "1Password SCIM Bridge and Hosted Provisioning invitations", "1Password account recovery emails"]
tags: [incident, vendor-incident, saas-breach, github-account-compromise, ci-cd, source-code-theft, phishing-risk, contained]
---

## TL;DR

[1Password's root-cause post](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026) of 2026-12-17 says the November incident began on 2026-11-14 with a fake job interview. A developer ran a "live coding challenge" on a personal computer, and 1Password's investigation indicates the attacker then reached a corporate Linux device and stole a GitHub token. On 2026-11-19 the attacker pushed code that the release process deployed to one production backend service, and downloaded account records for a subset of users in the U.S. environment. 1Password "found no evidence that vault data was accessed or downloaded", and its earlier post asks for no account changes. Expect phishing that mentions 1Password.

## What happened

The summary of this incident on 2026-11-26 read:

> [1Password says](https://1password.com/blog/update-on-nov-2026-security-incident) an attacker used an employee's corporate GitHub account to push malicious code to backend services and copy account records for a subset of customers. The records hold names, sign-in email addresses and tokens from invitation and recovery emails. 1Password says vault contents and the keys that protect them were not accessed. It asks for no account changes. Expect phishing that mentions 1Password.

1Password published the post on 2026-11-25. It says the investigation began on 2026-11-19, when it saw signs that an attacker had access to an employee's corporate GitHub account. The post gives no earlier date and does not say how the account was taken. It says 1Password revoked "the stolen token" and removed "the access the attacker created", and explains neither.

Per the post, the attacker "used the account to access source code and push malicious code to backend services, which downloaded administrative data pertaining to our customers". The attacker also copied source code from private repositories and "gained access to our CI/CD system". 1Password says the CI/CD system holds infrastructure secrets and that it "triggered a rotation of all credentials which may have been exposed".

Data in the downloaded account records, per the post:

- Names and email addresses
- Account and user identifiers, and account creation and last sign-in times
- Public keys
- Secure Remote Password protocol parameters
- Tokens present in certain emailed links for invitations, provisioning and account recovery
- Other non-secret account metadata

The post says an emailed-link token completes an invitation or recovery only with an SSO sign-in or a code sent to the user's registered email address. 1Password changed that code from six numeric digits to ten alphanumeric characters. It says "a small number of users" had a pending invitation or recovery and were notified.

The post lists as not affected: vaults and their items, the keys that protect vaults, account recovery keys, and the 1Password apps and browser extensions. It says 1Password does not store account passwords or Secret Keys. It reports "no internal evidence of user account takeovers or compromise using any exposed account provisioning tokens".

The post gives no count of affected customers. It does not say how long the malicious code ran or which backend services ran it.

[SecurityWeek](https://www.securityweek.com/1password-breach-exposes-customer-data-internal-source-code/) reports that a 1Password representative said on the company's community forum that the stolen data included Secure Remote Password verifiers derived from account passwords and Secret Keys. SecurityWeek also quotes a community manager: "We have no evidence that encrypted vaults were downloaded or accessed". The forum thread was not opened for this file. [The Register](https://www.theregister.com/security/2026/11/26/hackers-help-themselves-to-1passwords-source-code-and-customer-data/5312317) says 1Password did not answer its questions about how a GitHub account led to code running on backend services.

## Am I affected?

- 1Password says the records belong to "a subset of our users" and that users with a pending invitation or recovery "have been specifically notified". The post does not say whether everyone in the subset gets an email.
- The exposed-data list in the post has no API or service token other than the emailed-link tokens.
- The post says a provisioning invite is used for SCIM Bridge or Hosted Provisioning, so teams that provision that way should check for pending invites.

## If you are affected

1. Be cautious of unexpected email, texts and calls that mention 1Password, invitations or account recovery. 1Password says it "will never contact you to ask for your account password or Secret Key".
2. Enter the account password and Secret Key only in the app, or on the site after typing the address yourself.
3. As a caution beyond the post: if 1Password notified you about a pending invitation or recovery, cancel it and start a new one.
4. Report anything suspicious to the address in 1Password's post.

1Password says: "You do not need to update anything in your 1Password account."

## Prevention

- The attacker used one employee's GitHub account to push code that backend services ran. Require review and protected environments for deploys. See [CI/CD hardening](../prevention/ci-cd-hardening.md).
- Keep long-lived infrastructure secrets out of CI where short-lived credentials work. See [credential hygiene](../prevention/credential-hygiene.md).
- If a personal access token of yours may be exposed, follow [if your GitHub PAT leaked](../playbooks/if-your-github-pat-leaked.md).

## Update 2026-12-18: root cause and remediation

1Password published a [root-cause post](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026) and a [technical analysis](https://1password.com/blog/security-incident-technical-analysis-nov-2026) on 2026-12-17. It says the investigation is complete and that CrowdStrike is validating it.

| Date | Event, per the root-cause post |
|---|---|
| 2026-11-14 | "Someone claiming to be a recruiter contacted a developer." The developer ran a coding challenge that held the attacker's code on a personal computer. |
| 2026-11-14 to 2026-11-17 | "Investigation indicates" the attacker used an SSH connection from that computer to the developer's 1Password Linux device and stole a GitHub CLI OAuth token. |
| 2026-11-17 | The attacker downloaded 1Password's repositories with the token. |
| 2026-11-19 | The attacker pushed code and tagged it as a release, "which triggered the release automation". The service downloaded "a subset of rows from two database tables". Responders rolled it back 24 minutes after it went live. |
| 2026-11-26 | "The last evidence of an unauthorized access attempt". |

The post names three gaps:

- A remote connection from a personal computer reached a corporate Linux device that "did not have the full suite of security tooling deployed".
- The attacker "was able to tag code for deployment without that code first going through the pull-request review and approval process".
- "Workflows running on the threat actor's branch of code were able to access repository-level secrets, despite that branch being unreviewed."

The technical analysis says the two tables are the main `users` table and a `file_references` table, both from the U.S. environment (1Password.com). The root-cause post lists names, email addresses and language setting, user status, type, permissions and preferences, and tokens used in some invitation and recovery emails. It also lists account and user identifiers, SRP verifiers and parameters, public keys, the non-secret start of a Secret Key, and metadata on which file belongs to which item. Private repositories are on the list too. It says the verifier "does not give anyone a way to sign in or read a vault". The Canadian and European environments were not affected.

The technical analysis says sign-in attempts and web fetches by the attacker carried user agents "associated with OpenCode, an AI coding agent", and that the speed and commit messages "support the plausibility of AI assistance".

Changes 1Password lists:

- Inbound remote access to corporate devices is blocked by a technical control.
- Only approved release automation can create release tags.
- Publishing credentials are issued per job, "strictly to reviewed code".
- Recovery and provisioning codes moved from six numeric digits to 10 alphanumeric characters.

For your own repositories, the three gaps translate to checks:

1. Protect release tags with a ruleset so that only your release automation can create them.
2. Keep deploy and publish secrets in protected environments, not at repository level, so a workflow on an unreviewed branch does not receive them. See [CI/CD hardening](../prevention/ci-cd-hardening.md).
3. Treat a take-home or live coding task from a recruiter as untrusted code. Run it on a machine with no route to work devices or credentials.

## Sources

- [1Password: November 2026 security incident: Root cause and remediation](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026), 2026-12-17, read 2026-12-18.
- [1Password: November 2026 Security Incident: Technical Analysis](https://1password.com/blog/security-incident-technical-analysis-nov-2026), 2026-12-17, read 2026-12-18. Read for the tables, regions and the AI-assistance assessment.
- [The Hacker News, 2026-12-18](https://thehackernews.com/2026/12/1password-hack-began-with-fake-job.html), outlet coverage of the two posts, not read past the headline.

- [1Password: Update on a security incident involving 1Password's backend systems](https://1password.com/blog/update-on-nov-2026-security-incident), dated 2026-11-25, read 2026-11-26 with `curl`. Dates, data list, quotations and user steps.
- [SecurityWeek, 2026-11-26](https://www.securityweek.com/1password-breach-exposes-customer-data-internal-source-code/): the community forum statements on verifiers and on vault downloads.
- [The Register, 2026-11-26](https://www.theregister.com/security/2026/11/26/hackers-help-themselves-to-1passwords-source-code-and-customer-data/5312317): the unanswered questions.
- [The Hacker News, 2026-11-26](https://thehackernews.com/2026/11/1password-hacked-customer-data-and.html): restates the post.
- [Hacker News item 50644817](https://news.ycombinator.com/item?id=50644817): 1,549 points when read on 2026-11-26.
- Not opened: the 1Password community forum thread SecurityWeek cites.
