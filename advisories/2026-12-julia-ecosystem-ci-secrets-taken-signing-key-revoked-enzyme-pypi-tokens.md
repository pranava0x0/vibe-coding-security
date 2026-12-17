---
id: 2026-12-julia-ecosystem-ci-secrets-taken-signing-key-revoked-enzyme-pypi-tokens
title: "Julia ecosystem CI: an attacker took AWS keys, two PyPI tokens and a deploy key; old Julia binaries may fail signature checks after revocations"
date_disclosed: 2026-12-16
last_updated: 2026-12-17
severity: medium
status: contained
ecosystems: [julia, pypi, github-actions, aws, ci-cd]
tools_affected: ["Julia binaries signed with the revoked GPG key or Apple certificate", "PyPI packages `enzyme-ad` and `enzyme-jax`", "`SciML/SciMLBenchmarksOutput` repository", "Julia package server access logs"]
tags: [supply-chain, ci-cd, secrets, signing-keys, pypi-token, scientific-computing, vendor-incident, no-user-action]
---

## TL;DR

The [Julia security team](https://discourse.julialang.org/t/security-advisory-no-user-action-required-wide-scale-compromise-of-ci-secrets/143871) said on 2026-12-16 that an attacker obtained CI secrets of Julia ecosystem projects: four AWS keys, two PyPI publishing tokens, an SSH deploy key and a Cloudflare R2 key. It says all are revoked, the PyPI tokens were not used, and "we do not believe user action is required". It also revoked a GPG key and asked Apple to revoke a code signing certificate, so older Julia versions may fail signature checks. Update Julia to the latest supported point release.

## What happened

The post says the turbopuffer security team reported an access attempt by an IAM user of the Julia account. The team then found a CI key checked in to a repository by mistake, and a second key, reused from a CI compromise in May, that had leaked "in output of the SciML benchmarks repository".

Secrets the post lists as obtained and now revoked:

| Secret | What the post says about use |
|---|---|
| 4 AWS IAM access keys | "154-205 attempted API calls for each AWS key", and apart from calls about the key itself "these API calls all failed" |
| 2 PyPI publishing tokens, for `enzyme-ad` and `enzyme-jax` | "Logs show that these tokens were not used" |
| 1 SSH deploy key, for `SciML/SciMLBenchmarksOutput` | used to create branches with GitHub Actions scripts. One Codecov upload token was taken |
| 1 Cloudflare R2 access key | "Our logs cannot establish whether access was attempted". The team compared R2 objects with the S3 upstream "and found no difference" |
| 1 JuliaHub token, among secrets the post does not itemise | "Access was attempted with the leaked JuliaHub token, however the token had already expired." |
| Package server HLL key | hashes IP addresses. "We are still assessing what to do about this key." |

Two open points in the post:

- One S3 key could read raw package server logs, which hold request IP addresses from the past 30 days. The team has "no evidence that these logs were accessed" and says its logging cannot settle it.
- One S3 key "provided access to the docs.sciml.ai website". The team has "no evidence that this access was used".

The post says the secrets were taken "by what appears to be an AI-assisted malicious threat actor" whose apparent goal was "to perform AI inference using AWS bedrock".

A follow-up by the same author on 2026-12-17 says this "was not a problem with Julia base CI" and that the secrets belonged to CI for ecosystem packages that had copied the old design.

PyPI on 2026-12-17 listed `enzyme-ad` 0.0.16, uploaded 2026-10-22, as its newest version, and `enzyme-jax` 0.0.5, uploaded 2023-07-12. Both predate the incident.

## Am I affected?

- You run an older Julia release on a system that checks signatures at launch. The post says users "may see failing signature checks for older versions of Julia".
- You install `enzyme-ad` or `enzyme-jax` from PyPI. No release newer than the dates above existed when read.
- You fetched packages from the Julia package servers recently. The logs the team cannot rule out as read hold request IP addresses.

## If you are affected

1. Update to the latest supported Julia point release. The post says those "are all signed with unaffected keys".
2. If you pin `enzyme-ad` or `enzyme-jax`, keep the pin and check the upload date of any newer release before taking it.
3. No credential of yours is involved. The post asks nothing else of users.

## Prevention

- Use short-lived, federated credentials in CI instead of stored keys, and never share one sealing key across projects. See [CI/CD hardening](../prevention/ci-cd-hardening.md).
- Pin dependencies by version and hash in build jobs.

## Sources

- [Julia Discourse, "Security Advisory [No user action required]: Wide-scale compromise of CI secrets"](https://discourse.julialang.org/t/security-advisory-no-user-action-required-wide-scale-compromise-of-ci-secrets/143871), posted 2026-12-16 02:15 UTC, with replies of 2026-12-16 and 2026-12-17, read through the topic's JSON on 2026-12-17.
- PyPI simple index for `enzyme-ad` and `enzyme-jax`, read 2026-12-17.
- Single source: the vendor.
