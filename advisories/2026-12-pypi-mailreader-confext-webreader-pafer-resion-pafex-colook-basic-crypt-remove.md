---
id: 2026-12-pypi-mailreader-confext-webreader-pafer-resion-pafex-colook-basic-crypt-remove
title: "Malicious PyPI packages mailreader, confext, webreader, pafer, resion, pafex, colook and basic-crypt: remove and rotate developer and CI credentials"
kind: malicious-artifact
date_disclosed: 2026-12-02
last_updated: 2026-12-04
severity: high
status: active
ecosystems: [pypi]
tools_affected: ["any Python environment, developer machine or CI job that installed one of the eight packages", "coding agents that run `pip install` on a package name they chose"]
tags: [supply-chain, malicious-package, pypi, developer-machines, ci-cd]
---

## TL;DR
Remove the eight PyPI packages in the table and the files they leave in `site-packages`, per [Island](https://www.island.io/blog/devgating-the-pypi-malware-that-stays-silent-until-it-finds-a-developer). Then rotate the cloud, API and CI/CD credentials that the machine or job could reach.

## Packages and versions

| Ecosystem | Name | Bad versions | Clean version or action | Registry state (2026-12-04) | Record |
|---|---|---|---|---|---|
| PyPI | `mailreader` | 2.7.1, 2.7.2 | remove; no clean release | live, 2.7.1 and 2.7.2 | none on OSV |
| PyPI | `confext` | 0.7.2 | remove; no clean release | live, 0.7.2 | none on OSV |
| PyPI | `webreader` | 2.3.8 | remove; no clean release | no files | MAL-2026-17757 |
| PyPI | `pafer` | 0.9.7, 0.9.8 | remove; no clean release | removed | MAL-2026-17756 |
| PyPI | `resion` | 22.0.1 | remove; no clean release | no files | MAL-2026-18095 |
| PyPI | `pafex` | 2.3 | remove; no clean release | no files | MAL-2026-18094 |
| PyPI | `colook` | 1.1.3 | remove; no clean release | live, 1.1.3 | none on OSV |
| PyPI | `basic-crypt` | 1.5.2, 1.5.3 | remove; no clean release | live, 1.5.2, 1.5.3 and 1.5.4 | none on OSV |

Island's list does not include `basic-crypt` 1.5.4, which PyPI shows. No source read analyses it. Treat it as bad.

Island says each package came from a different publisher account that published only that project. It dates the first upload to 2026-09-25 and the newest, `mailreader` 2.7.2, to 2026-12-01. Its per-package download counts, as of 2026-11-16, run from 106 to 406.

The four OSV records are dated 2026-10-10 and 2026-10-20. They credit Kamil Mańkowski, and two also credit Amazon Inspector.

## Am I affected?

- Run `pip list` or `pip freeze` in every environment and look for the eight names. Search lockfiles and `requirements*.txt` too.
- Island confirmed the Linux path by running `mailreader` 2.7.1. It says macOS and Windows are indicated by code review only.
- Island lists these files. In `site-packages`: `py_abi2-log.pth` and a `py_log2/` directory. For `colook` and `basic-crypt`: `_distutils_hack/__base__.py` and a modified `_distutils_hack/__init__.py`.
- Outside `site-packages`: `/tmp/pylog.txt` on Linux, `%TEMP%\pylog.txt` on Windows, and `~/pip3-update.py` on macOS.

## If you are affected

1. Uninstall the package and delete the files above. Island says the `.pth` file runs in later Python processes, so removing the package alone is not enough.
2. Rebuild the virtual environment or container image from a clean base where you can.
3. Rotate what the machine or job could reach. Island names cloud credentials, API tokens and CI/CD credentials.
4. Follow [if you ran a malicious install script](../playbooks/if-you-ran-malicious-postinstall.md) and [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md).

## Prevention

- Do not let a coding agent install a package it picked by name without review. See the [package vetting checklist](../prevention/package-vetting-checklist.md).
- Island advises re-checking installed packages as new reports appear, and limiting outbound access from CI and production. See [CI/CD hardening](../prevention/ci-cd-hardening.md).

## Sources

- [Island: DevGating](https://www.island.io/blog/devgating-the-pypi-malware-that-stays-silent-until-it-finds-a-developer), Idan Revivo and Ofek Ronen, 2026-12-02. Package list, accounts, dates, download counts and file names.
- [The Hacker News](https://thehackernews.com/2026/12/8-malicious-pypi-packages-use-python.html), 2026-12-03. Coverage of the Island post.
- OSV records [MAL-2026-17757](https://osv.dev/vulnerability/MAL-2026-17757), [MAL-2026-17756](https://osv.dev/vulnerability/MAL-2026-17756), [MAL-2026-18095](https://osv.dev/vulnerability/MAL-2026-18095) and [MAL-2026-18094](https://osv.dev/vulnerability/MAL-2026-18094), read through the OSV API on 2026-12-04.
- PyPI simple index for each name, read 2026-12-04.
