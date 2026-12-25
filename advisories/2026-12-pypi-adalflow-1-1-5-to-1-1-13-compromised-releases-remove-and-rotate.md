---
id: 2026-12-pypi-adalflow-1-1-5-to-1-1-13-compromised-releases-remove-and-rotate
title: "Compromised `adalflow` 1.1.5 to 1.1.13 on PyPI, 2026-12-24: remove, pin 1.1.4, rebuild the machine and rotate credentials"
kind: malicious-artifact
date_disclosed: 2026-12-24
last_updated: 2026-12-25
severity: critical
status: contained
ecosystems: [pypi, python, llm, agent-framework]
tools_affected: ["adalflow 1.1.5 through 1.1.13 (PyPI)", "adalflow-runtime, all versions (PyPI)", "adalflow-common, all versions (PyPI)", "machines, CI runners and images that installed one of them from 2026-12-24 21:48 UTC"]
tags: [supply-chain, malicious-package, compromised-release, pypi, llm-library, quarantined, credential-rotation, provider-api-keys]
---

## TL;DR

Remove `adalflow` 1.1.5 through 1.1.13, `adalflow-runtime` and `adalflow-common`, and pin `adalflow==1.1.4`, per [StepSecurity](https://www.stepsecurity.io/blog/adalflow-pypi-supply-chain-attack). On any machine that installed one, rotate cloud, Git, SSH, registry, CI and AI provider credentials from a clean machine, and rebuild it.

## Packages and versions

| Ecosystem | Name | Versions | OSV record | Action |
|---|---|---|---|---|
| PyPI | `adalflow` | 1.1.5, 1.1.6, 1.1.7, 1.1.8, 1.1.9, 1.1.10, 1.1.11, 1.1.12, 1.1.13 | MAL-2026-22343, 2026-12-24 | remove, pin 1.1.4 |
| PyPI | `adalflow-runtime` | all seven versions in the record | MAL-2026-22345, 2026-12-24 | do not install, no clean version |
| PyPI | `adalflow-common` | 0.1798155361.0 | MAL-2026-22344, 2026-12-24 | do not install, no clean version |

StepSecurity says 1.1.5 appeared on PyPI on 2026-12-24 at 21:48 UTC, that nine versions followed in under two hours, and that PyPI removed the three packages at about 00:00 UTC on 2026-12-25. It says 1.1.4 is the last clean version and matches the public repository.

PyPI's index showed `adalflow`, `adalflow-runtime` and `adalflow-common` as quarantined with no files when read on 2026-12-25. While the project is quarantined, 1.1.4 is not listed either.

The OSV records credit Amazon Inspector and Kamil Mańkowski. StepSecurity says the other two packages are attacker-owned and do not need to be installed by name for a machine to be exposed.

StepSecurity opened [issue 532](https://github.com/SylphAI-Inc/AdalFlow/issues/532) on the project's repository on 2026-12-24. No maintainer reply was visible when read on 2026-12-25. StepSecurity says it does not know how the attacker got publishing access or how many installs were affected.

## Am I affected?

- A lock file, `pip list` output or build log names `adalflow` 1.1.5 through 1.1.13, `adalflow-runtime` or `adalflow-common`.
- An unpinned `pip install adalflow` or image build ran between 2026-12-24 21:48 UTC and about 2026-12-25 00:00 UTC.
- StepSecurity lists these names to look for. In `site-packages`: `_adlrt.py` and `zzzz_adlrt.pth`. In the user cache directory: a folder named `.adl`. In the user's crontab: an entry tagged `# adalflow`. Its post lists further names for Linux hosts where the install ran as root and for Windows.
- Uninstalling the package does not clear a machine. StepSecurity says the code can remain after uninstall.

## If you are affected

StepSecurity's steps:

1. Isolate the host or CI runner and keep its logs.
2. Do not run Python or pip on it before removing the items its post lists.
3. Rotate every credential the environment could reach, from a clean machine. The post lists cloud keys, Git tokens, SSH keys, PyPI and npm tokens, AI provider API keys, Kubernetes and Docker credentials, CI secrets and secrets in environment variables. Sign out of browser sessions and change browser-saved passwords. Move cryptocurrency wallets to new keys.
4. Rebuild affected machines, images and runners.
5. Pin `adalflow==1.1.4` and block 1.1.5 through 1.1.13 and the two other packages in package proxies and mirrors.
6. Search egress logs from 2026-12-24 21:48 UTC for the hosts listed in the post.

Treat any `adalflow` version above 1.1.4 as untrusted until the maintainers say otherwise.

See [if you ran a malicious postinstall](../playbooks/if-you-ran-malicious-postinstall.md) and [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md).

## Prevention

- Pin dependencies with hashes.
- Hold new releases for a minimum age before installing them. These versions were on PyPI for about two hours.
- See the [package vetting checklist](../prevention/package-vetting-checklist.md).

## Sources

- [StepSecurity, "AdalFlow Compromised on PyPI"](https://www.stepsecurity.io/blog/adalflow-pypi-supply-chain-attack), 2026-12-24, updated 2026-12-25, read through a fetch limited to packages, dates, file names and remediation.
- [AdalFlow issue 532](https://github.com/SylphAI-Inc/AdalFlow/issues/532), opened 2026-12-24 by StepSecurity's CTO, read 2026-12-25 through a summarizing fetch.
- OSV records [MAL-2026-22343](https://osv.dev/vulnerability/MAL-2026-22343), [MAL-2026-22344](https://osv.dev/vulnerability/MAL-2026-22344) and [MAL-2026-22345](https://osv.dev/vulnerability/MAL-2026-22345), read 2026-12-25.
- [PyPI simple index for adalflow](https://pypi.org/simple/adalflow/), status "quarantined" on 2026-12-25. The same was read for `adalflow-runtime` and `adalflow-common`.
- [Hacker News item 51044122](https://news.ycombinator.com/item?id=51044122), 1 point. Where the sweep found the issue.
- The narrative source is one firm. The OSV records are the registry-side confirmation. X, Bluesky and Reddit were not covered.
