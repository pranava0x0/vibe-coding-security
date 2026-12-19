---
id: 2026-12-pypi-pyxcp-0-31-1-0-31-2-compromised-releases-remove-and-rotate
title: "Compromised `pyxcp` 0.31.1 and 0.31.2 on PyPI: pin 0.31.0 and rotate credentials on hosts that imported them"
kind: malicious-artifact
date_disclosed: 2026-12-09
last_updated: 2026-12-19
severity: high
status: contained
ecosystems: [pypi, github-actions]
tools_affected: ["pyxcp 0.31.1", "pyxcp 0.31.2", "CI jobs and coding agents that install pyxcp without a pin"]
tags: [supply-chain, malicious-package, pypi, compromised-release, trusted-publishing, maintainer-account, credential-rotation]
---

## TL;DR

Remove `pyxcp` 0.31.1 and 0.31.2, which [Endor Labs](https://www.endorlabs.com/learn/pyxcp-0-31-1-a-hijacked-maintainer-account-turned-a-signed-pypi-release-into-an-import-time-dropper) and [Corgea](https://corgea.com/research/pyxcp-pypi-compromise-infostealer-december-2026) report as compromised releases published on 2026-12-09, and pin 0.31.0. If either version was imported on a Linux x86_64 host, rebuild the host and rotate every credential it held.

## Packages and versions

| Ecosystem | Name | Versions | Uploaded (UTC), per the firms | State on PyPI, read 2026-12-19 | Action |
|---|---|---|---|---|---|
| PyPI | `pyxcp` | 0.31.1 | 2026-12-09 about 00:39 | not listed | remove, pin 0.31.0 |
| PyPI | `pyxcp` | 0.31.2 | 2026-12-09 16:34, per Corgea | not listed | remove, pin 0.31.0 |
| PyPI | `pyxcp` | 0.31.0 | 2026-12-07 05:48 | newest version listed | clean per both firms |

Endor Labs says the releases were built by the project's own release workflow and published through PyPI trusted publishing, after commits were pushed with the maintainer's GitHub account. The releases carried a valid attestation.

Endor Labs says the Linux x86_64 wheels were affected, and that Windows x86-64 builds from the source archive would be too. It says the Windows x86-64, macOS and ARM wheels were not.

Endor Labs covers 0.31.1. Corgea adds 0.31.2 and says it reviewed the commits and relied on other firms for the rest. OSV returned no record for `pyxcp` on 2026-12-19.

## Am I affected?

Check metadata, not by importing the package:

```bash
pip show pyxcp 2>/dev/null | grep -i '^version'
grep -rnE 'pyxcp.*0\.31\.[12]' requirements*.txt pyproject.toml poetry.lock uv.lock Dockerfile 2>/dev/null
```

Files the firms list as left on an affected host:

```bash
ls -la /tmp/pyxcp-tcg.bin ~/.local/bin/pip-http-cache ~/.config/systemd/user/pip-cache-upd.* 2>/dev/null
```

Any output from the second command means the host is affected. Corgea says to treat a Linux x86_64 host that imported either version as compromised even when no file is found.

Check CI logs for installs of `pyxcp` on 2026-12-09, and internal mirrors or caches that may still hold the two versions.

## If you are affected

1. Uninstall the package and install `pyxcp==0.31.0`. Clear pip and uv caches and delete the two versions from internal mirrors.
2. Rebuild the host if you can. Corgea says to stop the user timer and remove the files above if you cannot.
3. Rotate, from a clean device, every credential the host held. The firms name SSH keys, cloud provider keys, source control and package registry tokens, container registry and Kubernetes credentials, CI runner secrets, database passwords and secrets in environment variables.
4. Check your own registries for releases you did not publish, and cloud audit logs for activity you do not recognise.

See [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md) and [if your GitHub PAT leaked](../playbooks/if-your-github-pat-leaked.md).

## Prevention

- Pin versions with hashes, and wait a few days before taking a new release of a dependency.
- A valid attestation shows which workflow built a release. It does not show the commit was the maintainer's.
- Maintainers: publish from tags through a protected environment with required reviewers. See [CI/CD hardening](../prevention/ci-cd-hardening.md) and the [package vetting checklist](../prevention/package-vetting-checklist.md).

## Sources

- [Endor Labs, "pyxcp 0.31.1: A Hijacked Maintainer Account Turned a Signed PyPI Release Into an Import-Time Dropper"](https://www.endorlabs.com/learn/pyxcp-0-31-1-a-hijacked-maintainer-account-turned-a-signed-pypi-release-into-an-import-time-dropper), 2026-12-09, updated 2026-12-11, read through a restricted fetch on 2026-12-19.
- [Corgea, pyxcp PyPI compromise report](https://corgea.com/research/pyxcp-pypi-compromise-infostealer-december-2026), 2026-12-11, read through a restricted fetch on 2026-12-19.
- [PyPI simple index for `pyxcp`](https://pypi.org/simple/pyxcp/), read 2026-12-19. 0.31.0, uploaded 2026-12-07 05:48 UTC, is the newest version listed.
- OSV package query for `pyxcp`, 2026-12-19: no record.
- Not opened: the maintainer's repository and any maintainer statement.
