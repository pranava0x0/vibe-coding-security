---
id: 2026-12-fivetran-terraform-provider-ci-secrets-taken-signing-key-possibly-exposed-hold-versions
title: "Fivetran Terraform provider: CI secrets and the release-signing key exposed on 2026-12-08 and 2026-12-09, per StepSecurity and SafeDep; stay on v1.9.58"
date_disclosed: 2026-12-10
last_updated: 2026-12-11
severity: high
status: active
ecosystems: [terraform, opentofu, go, github-actions]
tools_affected: ["Terraform provider `fivetran/fivetran` (repository `fivetran/terraform-provider-fivetran`)", "Go module `go-fivetran`", "coding agents and CI jobs that run `terraform init -upgrade` or `go get -u`"]
tags: [supply-chain, ci-cd, github-actions, signing-keys, vendor-ci, terraform-provider, no-vendor-statement]
---

## TL;DR

[StepSecurity](https://www.stepsecurity.io/blog/fivetran-ci-secret-theft-timeline) and [SafeDep](https://safedep.io/blog/fivetran-ci-secret-theft) each report that three accounts with write access pushed code to Fivetran's Terraform provider repository on 2026-12-08 and 2026-12-09 that took CI secrets. Both infer from the size of one data set that it holds the release-signing key. No release changed: the Terraform Registry's newest is v1.9.58 from 2026-12-02. No Fivetran statement was found on 2026-12-11. Commit `.terraform.lock.hcl` and stay on v1.9.58 until Fivetran says the key is rotated. Stay on go-fivetran v1.3.22 until it says the accounts are secured.

## What happened

StepSecurity worked from GitHub's public records of commits, pull requests and workflow runs. It says it did not download run logs, artifacts or the taken data, so the signing-key finding is an inference from size.

What the post reports:

- The activity ran from 22:12 UTC on 2026-12-08 to 01:35 UTC on 2026-12-09, from one machine account and two personal accounts. One personal account also pushed to `fivetran/go-fivetran`.
- Four of six attempts ran in CI. None of the code was merged. Every pull request was closed within six minutes and its branch deleted.
- The test jobs held staging API keys and secrets. One attempt also passed the release-signing key and its passphrase to the test job.
- The provider's last release is v1.9.58 from 2026-12-02. go-fivetran's is v1.3.22 from 09:23 UTC on 2026-12-08, before the activity.
- On 2026-12-09 the provider's test and release workflows and go-fivetran's test workflow were disabled, and a ruleset restricting `v*` tags was added to both.
- The Terraform Registry still listed the same signing key for the provider when StepSecurity wrote.

StepSecurity says: "We couldn't find a statement or advisory from Fivetran, and issue #705 has no reply." It also says it "found nothing that ties" this to the [HashiCorp CI incident](2026-12-hashicorp-ci-bot-accounts-secrets-taken-12-repositories-release-signing-credentials-pin-versions.md) of 2026-12-05.

This file was `unconfirmed` on 2026-12-10: one research firm and no vendor statement.

## Am I affected?

- Search your Terraform or OpenTofu configuration for the `fivetran/fivetran` provider, and your `go.mod` files for `go-fivetran`.
- Check the version in `.terraform.lock.hcl`. v1.9.58 and earlier predate the activity.
- StepSecurity says OpenTofu's registry holds no key for this provider, so `tofu init` does not check its signatures. A committed lock file is what pins the build there.

## If you are affected

1. Commit `.terraform.lock.hcl`. Do not run `terraform init -upgrade` for this provider, and stop automated dependency updates for it and for go-fivetran.
2. Stay on provider v1.9.58 or earlier and go-fivetran v1.3.22 or earlier. These are StepSecurity's version lines.
3. Wait for a Fivetran statement that the signing key and the accounts are secured before taking a newer release.
4. Nothing in the post says customer data or Fivetran's service was reached. No credential of yours needs rotating on the strength of this report.

## Prevention

- Pin providers with a committed lock file and review version bumps by hand. See [CI/CD hardening](../prevention/ci-cd-hardening.md).
- In your own repositories, keep release-signing keys out of test jobs and give test workflows a read-only token. StepSecurity lists both.

## Update 2026-12-11: SafeDep reports the same events

[SafeDep's post](https://safedep.io/blog/fivetran-ci-secret-theft), dated 2026-12-09, is a second firm's reading of the same public GitHub records.

- It counts five pushes to `terraform-provider-fivetran` and one to `go-fivetran` between 22:12 and 01:35 UTC, from three accounts that "had write access". It says none of the code was merged.
- It says one push changed the test workflow to pass the release-signing key and its passphrase to the test step. The data collected in that run is 8,189 bytes, against 1,068 bytes in a run without the key.
- "No release has appeared since the attack. The latest is still `v1.9.58` from 2 December, and `main` did not change."
- "How these accounts got write access to the repositories is still unknown."
- The data was encrypted to keys the attacker holds, so neither firm read its contents.

The [Terraform Registry](https://registry.terraform.io/v1/providers/fivetran/fivetran), read on 2026-12-11, lists 1.9.58 as the newest version, published 2026-12-02. [Fivetran's status feed](https://status.fivetran.com/api/v2/incidents.json), read the same day, has no entry about it.

`status` moves from `unconfirmed` to `active`: two firms report it from the public record and the vendor has said nothing. The steps above are unchanged.

## Sources

- [SafeDep: Fivetran's Release-Signing Key Exposed in CI Attack](https://safedep.io/blog/fivetran-ci-secret-theft), Kunal Singh, 2026-12-09, read 2026-12-11.
- [Terraform Registry API](https://registry.terraform.io/v1/providers/fivetran/fivetran) and [Fivetran status feed](https://status.fivetran.com/api/v2/incidents.json), read 2026-12-11.

- [StepSecurity: Fivetran CI secret theft timeline](https://www.stepsecurity.io/blog/fivetran-ci-secret-theft-timeline), 2026-12-10, read 2026-12-10. Every fact in the sections above the Update.
- Found through a [Hacker News item](https://news.ycombinator.com/item?id=50837901) on 2026-12-10.
- Not opened: the repositories, issue #705 and Fivetran's blog or trust pages.
