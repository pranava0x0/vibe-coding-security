---
id: 2026-12-pymilvus-3-0-6-pypi-malicious-release-remove-and-rotate
title: "Malicious `pymilvus` 3.0.6 on PyPI for about 30 minutes on 2026-12-22: remove it, pin 3.0.5 or 3.0.7, and rotate credentials"
kind: malicious-artifact
date_disclosed: 2026-12-22
last_updated: 2026-12-23
severity: high
status: contained
ecosystems: [pypi, testpypi, milvus, vector-database]
tools_affected: ["pymilvus 3.0.6 (PyPI)", "pymilvus 3.1.0rc122 (TestPyPI)", "CI jobs, containers and coding agents that installed pymilvus without a pin on 2026-12-22"]
tags: [supply-chain, malicious-package, pypi, compromised-release, ci-cd, credential-rotation, vector-database]
---

## TL;DR

Remove `pymilvus` 3.0.6, which [SafeDep](https://safedep.io/blog/pymilvus-pypi-compromise) and the registry record [MAL-2026-22228](https://api.osv.dev/v1/vulns/MAL-2026-22228) report as malicious. Rotate cloud, Git and AI tool credentials on any machine or CI job that imported it.

## Packages and versions

| Ecosystem | Name | Bad versions | Clean version or action | Registry state (2026-12-23) | Record |
|---|---|---|---|---|---|
| PyPI | `pymilvus` | 3.0.6 | 3.0.5, or 3.0.7 | 3.0.6 absent from the index. 3.0.5 uploaded 2026-12-15, 3.0.7 uploaded 2026-12-23 04:18 UTC | MAL-2026-22228, published 2026-12-22, credit Amazon Inspector |
| TestPyPI | `pymilvus` | 3.1.0rc122 | remove | still listed when SafeDep wrote, not checked by this sweep | none found |

SafeDep says 3.0.6 reached PyPI at 07:24:25 UTC on 2026-12-22, was flagged at 07:32:07, and stopped being listed at about 07:56. [The Hacker News](https://thehackernews.com/2026/12/hackers-abuse-pymilvus-release-pipeline.html) says the version was live "for about 30 minutes".

SafeDep's researcher says: "The published version should not leak any data." The post bases this on a bug in the release, and says a small change would fix the bug.

SafeDep calls 3.0.5 the last known clean release. No source read states that 3.0.7 is the clean replacement. The registry shows it was uploaded a day after the removal.

The Hacker News says the release came through the project's own release workflow after a commit by the project's automation account. It names Aikido, Endor Labs, JFrog, OX Security, SafeDep, Socket and StepSecurity as reporting firms. SafeDep's post contains no statement from the Milvus maintainers.

## Am I affected?

- `pip show pymilvus` prints 3.0.6, or a lockfile, container image, package cache or mirror holds 3.0.6 or 3.1.0rc122.
- A CI job or a coding agent ran `pip install pymilvus` without a pin between about 07:24 and 07:56 UTC on 2026-12-22.
- The code ran on import, per SafeDep. An install that never imported the package is a lower risk.

## If you are affected

SafeDep's steps:

1. Check the installed version with `pip show pymilvus`.
2. Pin `pymilvus==3.0.5`, or exclude the bad release with `pymilvus!=3.0.6`.
3. Check lockfiles, container images, package caches and mirrors.
4. Rebuild any environment that contained 3.0.6 or 3.1.0rc122.
5. Search network logs for the server in SafeDep's indicator list, and treat a match as a compromise.
6. Rotate credentials on affected systems: environment variables, cloud and infrastructure credentials (AWS, Azure, Kubernetes, Vault), Git credentials, and AI tool credentials (Claude, Codex, OpenAI, Gemini, OpenCode).

Start with machines and CI jobs that imported the version and hold production secrets. See [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md).

## Prevention

- Pin dependencies by version and hash, and install from a lockfile in CI.
- Delay new releases by a day or more before automated upgrades take them.
- See the [package vetting checklist](../prevention/package-vetting-checklist.md) and [CI/CD hardening](../prevention/ci-cd-hardening.md).

## Sources

- [SafeDep, pymilvus PyPI compromise](https://safedep.io/blog/pymilvus-pypi-compromise), 2026-12-22, read 2026-12-23 through a summarizing fetch limited to versions, times and remediation.
- [OSV MAL-2026-22228](https://api.osv.dev/v1/vulns/MAL-2026-22228), published 2026-12-22, read 2026-12-23. It lists version 3.0.6.
- [PyPI simple index for pymilvus](https://pypi.org/simple/pymilvus/), read 2026-12-23 for the version list and upload times.
- [The Hacker News, "Hackers Abuse PyMilvus Release Pipeline to Target Cloud and AI Developer Credentials"](https://thehackernews.com/2026/12/hackers-abuse-pymilvus-release-pipeline.html), read 2026-12-23. The other six firms' posts it names were not opened.
