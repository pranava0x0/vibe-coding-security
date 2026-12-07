---
id: 2026-12-hashicorp-ci-bot-accounts-secrets-taken-12-repositories-release-signing-credentials-pin-versions
title: "HashiCorp CI: two bot accounts pushed code to 12 repositories on 2026-12-05 and CI secrets left, per Aikido and SafeDep; pin versions"
date_disclosed: 2026-12-07
last_updated: 2026-12-07
severity: high
status: active
ecosystems: [terraform, vault, packer, consul, github-actions]
tools_affected: ["Terraform providers for AWS, Google, Azure and HCP", "Vault", "Packer", "Consul", "install instructions on developer.hashicorp.com", "coding agents and CI jobs that run `terraform init -upgrade` or pull `latest` images"]
tags: [supply-chain, ci-cd, github-actions, signing-keys, vendor-breach, no-vendor-statement]
---

## TL;DR

[Aikido](https://www.aikido.dev/blog/stolen-hashicorp-release-keys-users-at-risk) reports that two HashiCorp bot accounts pushed branches to 12 HashiCorp repositories on 2026-12-05, and that CI credentials left at least six of them. Aikido says the credentials appear to include release keys and signing-service credentials. Aikido found no malicious code on a default branch or in a release at the time of writing. [SafeDep](https://safedep.io/blog/hashicorp-ci-bot-secret-theft) says no default branch changed. No HashiCorp statement was found on 2026-12-07. Pin the versions you run now and hold upgrades of the affected projects.

## What happened

Both firms date the activity to 2026-12-05. SafeDep puts it between 13:59 and 19:54 UTC and says none of the pushed code was merged.

| Fact | Aikido, 2026-12-07 | SafeDep, 2026-12-07 |
|---|---|---|
| Accounts | `hc-github-team-secure-vault-core` and `hashibot-web` | the same two, described as Vault release automation and docs repository sync |
| Repositories pushed to | 12 | 12 |
| Repositories where credentials left CI | "at least six": Vault, Packer, dev-portal and the AWS, Google and Azure providers. The HCP provider "very likely" too | run logs show secrets leaving four repositories, and release and signing credentials written to downloadable artifacts in a fifth |
| Default branches, releases | no malicious code found on a default branch, a release branch, a release or a production deploy of the developer site "at the time of writing" | "No default branch changed" |

The two counts differ and this file does not reconcile them.

Aikido says the credentials "appear to include" HashiCorp's release keys, credentials for its Signore signing service, an Artifactory token, a Terraform Registry sync token, several GitHub tokens and a Vercel token for the developer site. It says none has been used to publish anything it can see. SafeDep says only HashiCorp's internal logs can show whether anyone used the signing credentials afterwards.

Neither post says how the two accounts were taken over. Neither links the event to another campaign.

HashiCorp's [security bulletin category](https://discuss.hashicorp.com/c/security/52) showed HCSEC-2026-63, dated 2026-12-02, as its newest topic when read on 2026-12-07. No HashiCorp or IBM statement about this event was found.

## Am I affected?

- You are in scope if you install Vault, Consul, Packer, or the AWS, Google, Azure or HCP Terraform providers, or follow install commands on developer.hashicorp.com.
- Versions you already run are not reported as changed. Aikido says the checksums in an existing `.terraform.lock.hcl` still protect the versions recorded there.
- The exposure Aikido describes is a future release. It says a valid signature on a new release "is not enough on its own" because signing credentials were among those taken.

## If you are affected

Aikido's steps, until HashiCorp confirms the credentials are rotated:

1. Pin exact versions of the affected providers, and of Vault and Consul, and commit `.terraform.lock.hcl`.
2. Hold automatic upgrades for these projects. Aikido names Dependabot, Renovate, `terraform init -upgrade` and image tags such as `latest`.
3. Before adopting a new release, check that it appears in HashiCorp's normal release channels with a matching tag, changelog and announcement.
4. Treat a release published at an unusual time, by an unusual account, or without a matching tag and changelog as suspect.
5. Check published checksums before installing, and use only packages published before 2026-12-05.
6. Do not copy install commands or download links from the developer site without checking them against another source.

As this file's suggestion, tell coding agents that manage infrastructure not to upgrade these providers or binaries until a HashiCorp statement exists.

## Prevention

- SafeDep's controls for maintainers: keep release secrets in environments with deployment-branch rules, require approval for workflow runs triggered by bot accounts, and give bots short-lived tokens with the least access they need.
- See [CI/CD hardening](../prevention/ci-cd-hardening.md) and [supply-chain attack surface](../prevention/supply-chain-attack-surface.md).

## Sources

- [Aikido: Stolen HashiCorp release keys put Terraform and Vault users at risk](https://www.aikido.dev/blog/stolen-hashicorp-release-keys-users-at-risk), 2026-12-07. Accounts, repositories, credential list and user steps.
- [SafeDep: Two HashiCorp Bots Pushed Secret-Stealing Code to 12 Repositories](https://safedep.io/blog/hashicorp-ci-bot-secret-theft), 2026-12-07. Times, counts and maintainer controls. It credits Aikido with the first report and bases its counts on run logs.
- [HashiCorp security bulletins](https://discuss.hashicorp.com/c/security/52), read 2026-12-07. No topic about this event.
- [Hacker News item 50793412](https://news.ycombinator.com/item?id=50793412), 2026-12-07, 9 points.
- `status.hashicorp.com/history.json` returned 404. The HashiCorp blog was not opened.
