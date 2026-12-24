---
id: 2026-12-pypi-fourteen-packages-piwheels-builders-quarantined-do-not-install
title: "Fourteen malicious PyPI packages of 2026-12-19 and 2026-12-21 ran on piwheels builders: quarantined, do not install, rotate if you built them"
kind: malicious-artifact
date_disclosed: 2026-12-22
last_updated: 2026-12-24
severity: medium
status: contained
ecosystems: [pypi, piwheels, python, raspberry-pi]
tools_affected: ["qorin-ui, qorin-widgets, quartz-tools, orbit-sync, cobalt-sync, driftlink, hexrelay, nexo-utils, nimbus-link, pexalink (PyPI, 2026-12-19)", "ci-warden, buildforge-cli, deploykite, stagecraft-ci (PyPI, 2026-12-21)", "build farms, mirrors and CI jobs that build every new PyPI release from source"]
tags: [supply-chain, malicious-package, pypi, piwheels, build-infrastructure, quarantined, credential-rotation]
---

## TL;DR

Do not install or build the fourteen PyPI packages in the table. [piwheels](https://blog.piwheels.org/2026/12/malicious-pypi-packages-targeting-piwheels-builders/) says they ran on its builders, that the wheels it served held no malicious code, and that its users were not affected. If your own machine or build job built one from source, rotate the tokens, SSH keys and cloud credentials on it.

## Packages and versions

OSV lists each package as malicious. PyPI's index showed every one as quarantined with no files on 2026-12-24.

| Ecosystem | Name | Versions in the OSV record | OSV record, published | Action |
|---|---|---|---|---|
| PyPI | `qorin-ui` | 1.0.0, 1.2.3 | MAL-2026-22081, 2026-12-19 | do not install, no clean version |
| PyPI | `qorin-widgets` | 1.0.0 | MAL-2026-22082, 2026-12-19 | do not install, no clean version |
| PyPI | `quartz-tools` | 1.0.0 | MAL-2026-22083, 2026-12-19 | do not install, no clean version |
| PyPI | `orbit-sync` | 1.0.0 | MAL-2026-22080, 2026-12-19 | do not install, no clean version |
| PyPI | `cobalt-sync` | 1.0.0 | MAL-2026-22090, 2026-12-19 | do not install, no clean version |
| PyPI | `driftlink` | 1.0.0 | MAL-2026-22091, 2026-12-19 | do not install, no clean version |
| PyPI | `hexrelay` | 1.0.0 | MAL-2026-22092, 2026-12-19 | do not install, no clean version |
| PyPI | `nexo-utils` | 0.0.1, 0.0.2, 0.0.4, 0.0.5, 0.0.10, 0.0.30, 0.0.40, 0.0.50, 1.0.0 | MAL-2026-22093, 2026-12-19 | do not install, no clean version |
| PyPI | `nimbus-link` | 1.0.0 | MAL-2026-22096, 2026-12-19 | do not install, no clean version |
| PyPI | `pexalink` | 1.0.0 | MAL-2026-22094, 2026-12-19 | do not install, no clean version |
| PyPI | `ci-warden` | 0.1.0 to 0.1.5 | MAL-2026-22182, 2026-12-21 | do not install, no clean version |
| PyPI | `buildforge-cli` | 0.1.0 to 0.1.3, 0.1.5 | MAL-2026-22181, 2026-12-21 | do not install, no clean version |
| PyPI | `deploykite` | 0.1.0 to 0.1.3, 0.1.5 | MAL-2026-22183, 2026-12-21 | do not install, no clean version |
| PyPI | `stagecraft-ci` | 0.1.0 to 0.1.3, 0.1.5 | MAL-2026-22184, 2026-12-21 | do not install, no clean version |

The piwheels post is dated 2026-12-22 and was modified on 2026-12-23. It says PyPI quarantined the 2026-12-21 group between 17:03 and 17:06 UTC that day. piwheels treated four builders as compromised, reprovisioned all of them, and deleted and rebuilt about 600 builds. It counts 33 downloads of the built files, none from pip.

## Am I affected?

- `pip list` or a lock file names one of the fourteen packages.
- You run a mirror, a wheel builder or a CI job that builds new PyPI releases from source, and it built one of them on or after 2026-12-19.
- You install from piwheels. The post says the attack was on piwheels and not on its users, and that the wheels held no malicious code.

## If you are affected

1. Remove the package and delete any wheel you built from it.
2. On a machine that built one from source, rotate tokens, SSH keys and cloud credentials. The post names those as what the 2026-12-19 group looked for on builders.
3. Rebuild that machine or container from a clean image if you cannot rule out further commands. piwheels reprovisioned its builders for that reason.

The post lists no steps for piwheels users.

See [if you ran a malicious postinstall](../playbooks/if-you-ran-malicious-postinstall.md).

## Prevention

- Build untrusted source distributions in a throwaway environment that holds no credentials.
- Install only packages you name in a lock file. Do not build every new release of an index.
- See the [package vetting checklist](../prevention/package-vetting-checklist.md).

## Sources

- [piwheels, "Malicious PyPI packages targeting piwheels builders"](https://blog.piwheels.org/2026/12/malicious-pypi-packages-targeting-piwheels-builders/), 2026-12-22, read 2026-12-24 through a fetch limited to packages, dates and remediation.
- OSV package queries (`api.osv.dev/v1/query`) for the fourteen names, read 2026-12-24, starting at [MAL-2026-22081](https://osv.dev/vulnerability/MAL-2026-22081).
- [PyPI simple index for qorin-ui](https://pypi.org/simple/qorin-ui/), status "quarantined" on 2026-12-24. The same was read for `ci-warden` and `nexo-utils`, and the other eleven returned HTTP 200 without their status being printed.
- X, Bluesky and Reddit were not covered.
