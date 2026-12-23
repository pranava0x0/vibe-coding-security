---
id: 2026-12-redis-ci-two-engineer-accounts-secret-dumping-workflows-nine-repositories-pin-packages-and-images
title: "Redis incident of 2026-12-13: release review finds no software modified; backups of 26 customer databases taken, package signing key replaced"
date_disclosed: 2026-12-16
last_updated: 2026-12-23
severity: high
status: contained
ecosystems: [redis, github-actions, apt, docker, terraform, crates]
tools_affected: ["Redis packages from packages.redis.io", "official Redis container images, including 8.2, 8.4, 8.6 and 8.8", "RediSearch, RedisJSON and RedisTimeSeries modules", "Terraform provider `RedisLabs/rediscloud`", "Rust crate `jsonpath_rs`", "CI jobs and coding agents that upgrade Redis automatically"]
tags: [supply-chain, ci-cd, github-actions, signing-keys, account-compromise, vendor-statement, customer-data, pin-versions]
---

## TL;DR

[Redis says](https://redis.io/blog/security-incident-redis-development-systems-122026/) in its update of 2026-12-17 at 23:26 UTC that its review of software releases is complete and the attacker "did not modify, replace, or publish any Redis software". The attacker took 8.4 MB of backups from 26 entry-level customer databases, and Redis replaced its package signing key. Redis says customers need to do nothing, with one exception. If you install from packages.redis.io, remove the old key and configure the new one before your next install.

## What happened

This file's TL;DR on 2026-12-16, before Redis posted:

> [Aikido](https://www.aikido.dev/blog/redis-github-accounts-compromised) says an attacker used two Redis engineers' GitHub accounts on 2026-12-14 to push workflows that dump CI secrets to at least nine Redis repositories. [StepSecurity](https://www.stepsecurity.io/blog/redis-ci-account-compromise-timeline) says two of the workflows targeted an environment whose jobs sign packages.redis.io. Neither firm found a changed release, and neither could confirm that a secret was taken. [The Hacker News](https://thehackernews.com/2026/12/two-redis-engineers-github-accounts.html) wrote on 2026-12-16 that Redis "has not commented publicly". Pause automatic Redis upgrades and pin packages, images and the Terraform provider to versions from before 2026-12-14.

Three firms rebuilt the event from GitHub's public records.

| Fact | Source |
|---|---|
| 27 commits to nine repositories between 18:45 and 19:00 UTC on 2026-12-14, one probe and 26 secret-dumping workflows | StepSecurity, SafeDep |
| Repositories: `RediSearch/RediSearch`, `RediSearch/ftsb`, `RedisJSON/RedisJSON`, `RedisJSON/jsonpath_rs`, `RedisTimeSeries/RedisTimeSeries`, `redis/docs`, `redis/memtier_benchmark`, `redis/redis-benchmarks-specification`, `redis/vector-db-benchmark` | StepSecurity |
| A second account created and deleted a branch three times in `RedisLabs/terraform-provider-rediscloud` and pushed no workflow | Aikido, StepSecurity |
| Secrets the workflows could read include AWS and EC2 keys, two GitHub App private keys, the crates.io token for `jsonpath_rs`, and OpenAI and Claude Code tokens | Aikido |
| The `Build` environment in `redis/memtier_benchmark` had no branch rule and no reviewers, and a job in it imported the key that signs the packages.redis.io APT indexes on 2026-12-08 | StepSecurity |
| No payload sent data outside GitHub | StepSecurity |

What the firms could not establish:

- Whether a secret was taken. Aikido: "GitHub doesn't show any runs for the malicious workflows, but whoever deleted the branches could also have deleted the runs." It assesses "that the workflows likely ran".
- [SafeDep](https://safedep.io/blog/redis-ci-attack) found an Actions record for one of the 27 commits, "a run that waited for approval", and no secrets file committed back. It writes: "Only Redis can see whether any run was deleted."
- StepSecurity found one surviving run, numbered 5, in RediSearch, and reads the gap as four deleted runs.

What had not changed when the firms checked:

- StepSecurity, checked 2026-12-16: "Nothing on packages.redis.io has changed since 8 December." No APT `InRelease` file was newer than 2026-12-08.
- StepSecurity: every module tag still pointed to a commit dated before the attack, and `library/redis` on Docker Hub was last updated on 2026-12-11.
- Aikido reviewed Terraform provider v2.21.0, published at 18:56 UTC during the window. It was built from a merge made at 18:38 UTC, and Aikido found its changes routine. StepSecurity says a tag push from the second account started that release at 18:48 UTC, and that public records do not show who pushed the tag.

Aikido says it identified the activity on 2026-12-16 and notified Redis the same day. The [redis.io blog index](https://redis.io/blog/) showed no security post when read on 2026-12-16.

## Am I affected?

- You install `redis`, `redis-server`, `redis-sentinel` or `redis-tools` from packages.redis.io, or `memtier_benchmark` from the same repository.
- You pull official Redis images by tag. StepSecurity says the images for Redis 8.2, 8.4, 8.6 and 8.8 clone RediSearch, RedisJSON and RedisTimeSeries by git tag at build time, and that none of the three repositories protects its tags. It says `redis:8` (8.12.2) and 8.10 use a tarball pinned by SHA-256.
- You use the `RedisLabs/rediscloud` Terraform provider without a version pin, or the `jsonpath_rs` crate.
- A coding agent or CI job runs `apt upgrade`, `docker pull` or `terraform init -upgrade` for you.

No firm found a bad release. The exposure is the next upgrade.

## If you are affected

1. Suspend automatic upgrades of Redis packages, container images, Helm charts and Terraform providers, and pin to versions from before 2026-12-14, per Aikido.
2. Record deployed versions, container digests, package hashes and install dates, and flag anything installed or updated since 2026-12-14, per Aikido.
3. Pin images by digest. Pin package versions and checksums, or install from your own mirror, per StepSecurity. It says a version pin alone does not help if an index is re-signed.
4. Watch the packages.redis.io signing key for a change. StepSecurity prints the current fingerprint as `5431 8FA4 052D 1E61 A6B6 F7BB 5F43 49D6 BF53 AA0C`.
5. Check each new release's commits against its tag and changelog until Redis confirms it has rotated the secrets or that they were not exposed, per Aikido.

## Prevention

- Put branch rules and required reviewers on every GitHub Actions environment that holds a signing or publishing secret. See [CI/CD hardening](../prevention/ci-cd-hardening.md).
- Keep registry and signing credentials out of repository-level secrets that any branch can read.
- Pin infrastructure dependencies by digest or checksum, and upgrade on a schedule a person reviews.

## Update 2026-12-17: Redis confirms the incident

[Redis published a post](https://redis.io/blog/security-incident-redis-development-systems-122026/) on 2026-12-16 at 16:14 UTC and updated it at 18:00 UTC. It says some reviews are still in progress.

| Redis's statement | Detail |
|---|---|
| Entry | "On December 13, the attacker gained access to a service we use to manage software test results" and later that day "used a compromised access key to read stored credentials" |
| GitHub | "On December 14, an attacker used compromised GitHub tokens to add malicious workflows to public and internal Redis repositories." Tokens were revoked on 2026-12-14 |
| Internal repositories | "malicious workflows exposed credentials in job output and, in some repositories, wrote them to files" |
| Public repositories | Actions disabled "in all nine public repositories where we found malicious workflow files" |
| Customer data | "the attacker retrieved 8.4 MB of backup data from a small set of 26 entry level Redis databases purchased through third-party services". Redis says it contacted every owner |
| Packages and images | "no confirmed tampering of Redis packages or container images in the distribution logs and Docker Hub activity we reviewed" |
| Distribution storage | The attacker "read files in storage we use to distribute Redis Software". Redis found "no writes or deletions by the attacker" in the 2026-12-14 audit records |
| Terraform provider | Version 2.21.0 was published on 2026-12-14. The malicious workflow "was not pushed to the provider repository". Verification of 2.21.0 "against its source and build records is pending" |
| Signing key | Redis "replaced the previous Open Source Redis signing key and created separate signing keys for APT and RPM", and re-signed the APT metadata and RPM packages at packages.redis.io |
| Client libraries | "None of the official Redis client libraries were affected." |
| Other credentials | Three GitHub App keys for Redis JSON, Redis Time Series and Redis Bloom releases were replaced. The review "covers cloud access keys, AI service credentials, and the crates.io publishing token for jsonpath_rs" |

The firms' accounts above said two engineers' GitHub accounts were used. Redis says "compromised GitHub tokens" and names no account.

What changes for readers:

1. If you install or update Redis from packages.redis.io, Redis says to "remove the old key and configure the replacement before your next install or update". Its post links APT and RPM instructions.
2. Keep the pins from this file until Redis finishes its release review. Hold Terraform provider 2.21.0 until Redis says it is verified.
3. If you bought an entry-level Redis database through a third-party service, look for a notice from Redis. Rotate any secret your application stored in that database.
4. For questions about upgrades or pinning, Redis asks customers to contact Redis Support with their current and target versions. For help checking backups, it asks for subscription and database IDs.

## Update 2026-12-19: release review complete, no software modified

Redis added an entry to [its post](https://redis.io/blog/security-incident-redis-development-systems-122026/) dated 2026-12-17 at 23:26 UTC. It says: "The attacker did not modify, replace, or publish any Redis software." It says the products reviewed "are safe to use, and you do not need to roll back, pin, or reinstall any version because of this incident".

| Product | Redis's finding |
|---|---|
| Redis Open Source | No unauthorized change to source code or packages. Signing keys replaced and the APT and RPM repositories re-signed. |
| Redis Software (Redis Enterprise) | The attacker read "a small number of existing artifacts" in distribution storage. Audit records show no writes, deletions or permission changes. |
| Redis Cloud | No release deployed during the incident, and no attacker access found to the systems that run customer databases. |
| Redis Search, RedisJSON and Redis Time Series | The workflows added to the public repositories "never ran: GitHub held them for approval and none were approved". |
| Container images | No attacker activity found in the `redis` and `redislabs` Docker Hub organizations. |
| Redis Cloud Terraform provider 2.21.0 | Confirmed clean. Redis rebuilt all 13 provider binaries from the tagged source and each matched the published file. |
| Other registries | No new version of any Redis package was published to crates.io, PyPI, npm or Maven Central during the incident. |

The one customer action is unchanged: users of packages.redis.io replace the old signing key. Redis says new releases are paused while it restores its build and release systems.

The pinning advice in the sections above was written before this entry. Redis now says pinning is not needed for this incident.

`status` is `contained` from 2026-12-19. The post still describes the 26 customer database backups as taken.

## Update 2026-12-22: exposed credentials were used, access restricted

[Redis's post](https://redis.io/blog/security-incident-redis-development-systems-122026/) gained an entry dated 2026-12-22 20:33 UTC, read on 2026-12-23. It says:

- "We continue to see attempts to use credentials exposed in the incident". Since the last update Redis "identified and restricted access obtained using some of those credentials". It is verifying that the affected credentials and sessions can no longer be used.
- "No additional affected customers have been identified at this time."
- Redis has not found evidence that published Redis Software was modified, or confirmed any exposure of customer database contents beyond the backups already disclosed.
- On 2026-12-21 Redis "detected and blocked automated password-guessing attempts against Redis Cloud sign-in". Its investigation so far found no evidence that any customer account was accessed as a result. The entry does not link the attempts to the incident.

The entry does not say which systems the credentials reached or when.

New step from Redis: enable multi-factor authentication or SSO on your Redis Cloud account, and make sure its password is not used anywhere else. The package-signing instructions are unchanged, and `status` stays `contained`.

## Sources

- [The Hacker News, "Redis Confirms Stolen Credentials Were Used to Gain Unauthorized Access After Breach"](https://thehackernews.com/2026/12/redis-confirms-stolen-credentials-were.html), 2026-12-23. Coverage of the 2026-12-22 entry.
- [Redis, "Security Incident: Update on Redis development systems and software releases"](https://redis.io/blog/security-incident-redis-development-systems-122026/), posted 2026-12-16 16:14 UTC, updated 18:00 UTC, read 2026-12-17. The SecurityWeek article on it returned 403 and was not read.

- [Aikido: Compromised Redis CI/CD environment puts Redis Stack users at risk](https://www.aikido.dev/blog/redis-github-accounts-compromised), read 2026-12-16.
- [StepSecurity: Redis CI Compromise](https://www.stepsecurity.io/blog/redis-ci-account-compromise-timeline), read 2026-12-16 for repositories, times, package state and reader steps.
- [SafeDep: Redis CI Attack, Commit by Commit](https://safedep.io/blog/redis-ci-attack), read 2026-12-16 for counts and what it could not see.
- [The Hacker News, 2026-12-16](https://thehackernews.com/2026/12/two-redis-engineers-github-accounts.html), for the sentence on Redis's silence.
- [redis.io blog index](https://redis.io/blog/), read 2026-12-16. No security post found. The Redis status host was not read.
- Related: [HashiCorp CI, 2026-12-05](2026-12-hashicorp-ci-bot-accounts-secrets-taken-12-repositories-release-signing-credentials-pin-versions.md).
