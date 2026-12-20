---
id: 2026-12-pypi-asyn-scan-port-thread-remove-and-rotate
title: "Malicious `asyn-scan` and `port-thread` PyPI packages: remove them and rotate cloud, SSH, git and registry credentials on Linux"
kind: malicious-artifact
date_disclosed: 2026-12-16
last_updated: 2026-12-20
severity: high
status: contained
ecosystems: [pypi]
tools_affected: ["Python environments, containers and CI runners that installed asyn-scan or port-thread", "Linux hosts"]
tags: [supply-chain, malicious-package, pypi, linux, credential-rotation]
---

## TL;DR

Remove the PyPI packages `asyn-scan` (1.4.0 to 1.4.3) and `port-thread` (1.0, 1.1), which [Corgea](https://corgea.com/research/asyn-scan-port-thread-pypi-remote-pickle-telegram-backdoor-december-2026) reported as malicious on 2026-12-16. If either ran on a Linux host, rebuild it and rotate cloud keys, SSH keys, git tokens and registry publish tokens from a clean machine.

## Packages and versions

| Ecosystem | Name | Bad versions | Clean version or action | Registry state (2026-12-20) | Record |
|---|---|---|---|---|---|
| PyPI | `asyn-scan` | 1.4.0, 1.4.1, 1.4.2, 1.4.3 | remove, no clean release | not served (HTTP 404) | MAL-2026-21911 |
| PyPI | `port-thread` | 1.0, 1.1 | remove, no clean release | not served (HTTP 404) | MAL-2026-21929 |

Corgea dates the uploads 2026-12-15 and 2026-12-16. It says PyPI removed `asyn-scan` and quarantined `port-thread`. The OSV records credit Amazon Inspector and Kamil Mańkowski on both, and SafeDep, OpenSSF Package Analysis and Ciphero on one each.

## Am I affected?

Corgea's checks, in every Python environment, container and CI runner:

```bash
pip show asyn-scan port-thread
grep -rnE 'asyn-scan|port-thread' requirements*.txt pyproject.toml poetry.lock uv.lock 2>/dev/null
crontab -l
```

- Look in the crontab for a job you did not add.
- Look under `/tmp` for files named `atila` or `install.sh`, and for a running process named `atila`.

Corgea says the affected systems are Linux machines where the tool ran, and that runs under `sudo` make the impact worse.

## If you are affected

Corgea's steps:

1. Isolate the host and save evidence before removing anything.
2. Stop the process, delete the files above, and restore the crontab from backup or configuration management.
3. Uninstall both packages and remove them from lockfiles, mirrors and caches.
4. Rebuild affected CI runners and containers from clean images.
5. From a clean machine, rotate cloud keys, Vault tokens, SSH keys, git and GitHub CLI tokens, and npm, PyPI and Cargo publish tokens. Rotate everything in `.env` files and the shell environment, secrets typed on the command line, and browser-saved passwords and sessions.

Remove the old SSH public keys from servers and code hosts. See [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md) and [if your GitHub PAT leaked](../playbooks/if-your-github-pat-leaked.md).

## Prevention

- See [package vetting checklist](../prevention/package-vetting-checklist.md) and [credential hygiene](../prevention/credential-hygiene.md).

## Sources

- [Corgea, `asyn-scan` and `port-thread` research post](https://corgea.com/research/asyn-scan-port-thread-pypi-remote-pickle-telegram-backdoor-december-2026), 2026-12-16, read through a summarizing fetch on 2026-12-20. It also lists GHSA-rrgq-5gfr-vf76 and GHSA-9j4g-wmv6-8xq8, which were not opened.
- OSV records MAL-2026-21911 (published 2026-12-15) and MAL-2026-21929 (published 2026-12-16), both modified 2026-12-18, read through `api.osv.dev/v1/query` on 2026-12-20. Second source, with the credits named above.
- `pypi.org/simple/asyn-scan/` and `pypi.org/simple/port-thread/`, read 2026-12-20: HTTP 404 for both.
