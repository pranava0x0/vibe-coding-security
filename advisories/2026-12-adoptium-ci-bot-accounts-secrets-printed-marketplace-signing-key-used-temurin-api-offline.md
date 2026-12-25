---
id: 2026-12-adoptium-ci-bot-accounts-secrets-printed-marketplace-signing-key-used-temurin-api-offline
title: "Eclipse Adoptium CI incident of 2026-12-24: two bot accounts printed CI secrets, marketplace signing key used; no Temurin release file seen changed"
date_disclosed: 2026-12-24
last_updated: 2026-12-25
severity: high
status: active
ecosystems: [java, temurin, adoptium, github-actions, apt, docker]
tools_affected: ["Eclipse Temurin downloads through the adoptium.net marketplace page or Marketplace API on 2026-12-24 (JDK 17.0.21.1+2, Linux x64)", "apt installs and upgrades from packages.adoptium.net", "CI jobs that fetch Temurin through api.adoptium.net, including actions/setup-java", "legacy adoptopenjdk Docker Hub images"]
tags: [ci-cd, github-actions, bot-account, secrets-in-logs, signing-key, vendor-ci-compromise, java, package-repository, api-outage]
---

## TL;DR

On 2026-12-24 two Eclipse Adoptium bot accounts pushed workflows that printed CI secrets into public GitHub Actions logs, per [SafeDep](https://safedep.io/blog/adoptium-ci-secrets) and [StepSecurity](https://www.stepsecurity.io/blog/adoptium-ci-compromise-bot-accounts-release-secrets-azure-temurin). One secret was the key that signs Temurin marketplace listings, and it was used to sign a changed download link that stayed in place for about four minutes. Both firms saw no Temurin release file changed. Adoptium said it rotated all affected secrets and took its API offline. Verify any Temurin 17 Linux x64 archive fetched through the marketplace that day, and pause apt installs from `packages.adoptium.net` until Adoptium reports its review.

## What happened

All times are UTC on 2026-12-24.

| Time | Event | Source |
|---|---|---|
| 12:49 to 16:03 | `eclipse-temurin-bot` and `adoptium-bot` push 61 commits, reverts included, to 11 Adoptium repositories | StepSecurity |
| 12:51 to 16:02 | Activity window for the two accounts across the repositories SafeDep lists | SafeDep |
| 14:40 | SafeDep opens a public issue on `adoptium/infrastructure` | The Hacker News |
| 15:08 | A probe tag is added to `adoptopenjdk/centos7_build_image` on Docker Hub. It points to the same image as `latest`. SafeDep says Temurin build configurations list this image for Linux builds of JDK 17 and JDK 21 | SafeDep |
| 15:26 to 15:31 | `adoptium-bot` changes the download link for Temurin JDK 17.0.21.1+2 Linux x64 in `marketplace-data`, with valid signatures, then reverts it | SafeDep, StepSecurity |
| 19:10 | Adoptium posts its statement | Adoptium on X |

Adoptium's statement:

> We’re responding to a security incident involving Eclipse Adoptium’s build and release infrastructure. We’ve rotated all affected secrets and taken the Adoptium API offline as a precaution while we investigate.
>
> [@adoptium on X, 2026-12-24](https://x.com/adoptium/status/2136177602809225510)

The same post says Adoptium will "verify the integrity of our build systems and Temurin releases before bringing the API back online", and that it has no restoration timeline.

What the two firms report:

- SafeDep lists secrets printed in public logs for seven repositories. They include the Artifactory upload login, a Docker Hub login, the marketplace signing key, three bot tokens, a Codecov token, Slack tokens and Jenkins tokens.
- SafeDep says both accounts "appear to be compromised". Neither firm says how the first account was taken. StepSecurity says the timing suggests the second was taken with a token from the first.
- Both firms checked the changed listing's signatures against Adoptium's public key and found them valid. Both say this key does not sign JDK files, which carry a separate GPG signature.
- The changed listing kept the original archive name and checksum. StepSecurity says it does not know whether, or for how long, the Marketplace API served it.
- StepSecurity says one workflow logged in to Adoptium's Azure subscription and printed access tokens, and that reads of two key vaults were denied.
- Commits to `ci-jenkins-pipelines` tried to read Jenkins credentials and the GPG signing files. Both firms say they cannot see Jenkins logs and do not know whether that code ran. StepSecurity writes of the release GPG key: "We do not know whether they got it, so we are not calling it safe."
- StepSecurity says probe files were uploaded to the `deb`, `rpm` and `apk` repositories on `packages.adoptium.net`, and that none appeared in the package indexes it checked at 16:15.

What was seen unchanged:

- StepSecurity, at 16:15: the latest JDK 8, 11, 17, 21, 25 and 27 releases on GitHub had no asset changes after 2026-12-08.
- SafeDep, at about 18:20: the Temurin releases, the package repositories and the official Docker image showed no change.

One commit message called the activity an "authorized pentest". [The Hacker News](https://thehackernews.com/2026/12/leaked-adoptium-key-used-to-sign.html) reports that no confirmation of an authorized test has appeared.

`api.adoptium.net/v3/info/available_releases` returned HTTP 200 with a release list when read on 2026-12-25 at about 15:10 UTC. No source read says the API is restored or that the integrity checks are complete. Adoptium's news page showed no incident post when read.

## Am I affected?

- You downloaded `OpenJDK17U-jdk_x64_linux_hotspot_17.0.21.1_2.tar.gz` through the adoptium.net marketplace page or the Marketplace API on 2026-12-24.
- You install Temurin with apt from `packages.adoptium.net`. StepSecurity says Debian packages there are not individually signed and the upload login was among the targeted secrets.
- Your CI fetches Temurin through `api.adoptium.net`. Jobs may fail while the API is offline.
- You pull legacy `adoptopenjdk/*` images from Docker Hub.
- An installed JDK does not change when a listing changes.

## If you are affected

The steps are StepSecurity's, as relayed with updates by The Hacker News.

1. For an archive fetched on 2026-12-24, check its SHA-256 and GPG signature against the official GitHub release, following Adoptium's [verification guide](https://adoptium.net/installation/gpg-verification/).
2. apt: pause new installs and upgrades from `packages.adoptium.net`, including `adoptium-ca-certificates`, until Adoptium confirms a review of the repository contents.
3. dnf and yum: keep `gpgcheck=1`. zypper: also set `pkg_gpgcheck=1` for the Adoptium repository.
4. GitHub Actions: with `actions/setup-java` v6, set `verify-signature: true`. StepSecurity says a failed check is otherwise only a warning.
5. StepSecurity also lists a domain and a path to search for in DNS, proxy and CI logs. They are in its post and are not repeated here.
6. Pin legacy `adoptopenjdk/*` images to a digest from before 2026-12-24 and plan a move to `eclipse-temurin`. StepSecurity says the official image is built by Docker and was not writable with Adoptium's Docker Hub login.

See [CI/CD hardening](../prevention/ci-cd-hardening.md).

## Prevention

- Do not make release secrets readable from every branch. StepSecurity says several of the repositories did, so a branch push was enough to read them.
- Scope cloud login trust rules to protected branches that need review.
- Verify signatures and checksums on every JDK download in CI.

## Sources

- [SafeDep, "Eclipse Temurin JDK Metadata Signing Key and Infrastructure Secrets Leaked"](https://safedep.io/blog/adoptium-ci-secrets), 2026-12-24, read 2026-12-25.
- [StepSecurity, "Adoptium CI Incident: Two Bot Accounts Exposed Release Secrets, Reached Azure, and Re-Signed a Temurin Marketplace Listing"](https://www.stepsecurity.io/blog/adoptium-ci-compromise-bot-accounts-release-secrets-azure-temurin), 2026-12-24, evidence to about 16:30 UTC, read 2026-12-25.
- [The Hacker News, "Leaked Adoptium Key Used to Sign Temurin 17 Marketplace Listing with Altered Download URL"](https://thehackernews.com/2026/12/leaked-adoptium-key-used-to-sign.html), 2026-12-25.
- [Adoptium on X](https://x.com/adoptium/status/2136177602809225510), 2026-12-24 19:10 UTC, read through `api.fxtwitter.com`.
- [Hacker News item 51039263](https://news.ycombinator.com/item?id=51039263), 7 points. Where the sweep found the SafeDep post.
- Not opened: the `adoptium/infrastructure` issue, the pull request and the commits. Bluesky and Reddit were not covered.
