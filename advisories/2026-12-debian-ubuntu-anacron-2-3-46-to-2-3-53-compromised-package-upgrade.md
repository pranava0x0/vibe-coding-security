---
id: 2026-12-debian-ubuntu-anacron-2-3-46-to-2-3-53-compromised-package-upgrade
title: "Compromised `anacron` package in Debian testing and unstable and Ubuntu 26.10 (CVE-2026-159651): upgrade to 2.3-53.1 or 2.3-50ubuntu1.1"
kind: malicious-artifact
date_disclosed: 2026-12-24
last_updated: 2026-12-25
severity: high
status: patched
ecosystems: [debian, ubuntu, linux, apt, docker]
tools_affected: ["Debian `anacron` 2.3-46 through 2.3-53 (forky and sid)", "Ubuntu 26.10 `anacron` 2.3-50ubuntu1", "container images, CI runners and development machines built from those releases with `anacron` installed"]
tags: [supply-chain, compromised-package, debian, ubuntu, linux-distribution, backdoor, local-privilege, cve, patched]
---

## TL;DR

Upgrade Debian's `anacron` 2.3-46 through 2.3-53 to 2.3-53.1, and Ubuntu 26.10's 2.3-50ubuntu1 to 2.3-50ubuntu1.1, per the [Debian security tracker](https://security-tracker.debian.org/tracker/CVE-2026-159651) and [Ubuntu](https://ubuntu.com/security/CVE-2026-159651). No source read names credentials to rotate, and the CVE record says use of the flaw needs local access.

## Packages and versions

| Ecosystem | Name | Release | Versions | Status | Action |
|---|---|---|---|---|---|
| Debian | `anacron` | forky (testing), sid (unstable) | 2.3-46 through 2.3-53 | affected | upgrade to 2.3-53.1 |
| Debian | `anacron` | trixie | 2.3-43 | not affected | none |
| Debian | `anacron` | bookworm | 2.3-36 | not affected | none |
| Ubuntu | `anacron` | 26.10 (stonking) | 2.3-50ubuntu1 | affected | upgrade to 2.3-50ubuntu1.1 |
| Ubuntu | `anacron` | resolute, noble, jammy | as shipped | not affected | none |

Google Security reported the change to the oss-security list in a message dated 2026-12-23 23:59 -0800, after an audit of Debian packages. It says the change entered Debian's packaging in December 2025 and that it told Debian's security team on 2026-12-23. The Debian tracker says the code was introduced with version 2.3-46 and that trixie and bookworm are not affected because it was "introduced later".

[CVE-2026-159651](https://cveawg.mitre.org/api/cve/CVE-2026-159651) was published by MITRE on 2026-12-24 with a score of 7.0 and a local vector. Its description says the package "executes by default, as root, in a current production non-LTS Linux desktop distribution". It also says that use "generally requires local access" and that the content needed "may realistically only be known by the backdoor's author". Ubuntu's page, published 2026-12-25, gives the priority High.

[The Hacker News](https://thehackernews.com/2026/12/google-uncovers-linux-backdoor-hidden.html) quotes a Debian maintainer: "While still not known what the specific payload would be, we have reverted the introduced code." No source read reports the flaw being used.

Derivatives of Debian testing or unstable were not checked. No source read lists them.

## Am I affected?

- `dpkg -s anacron | grep Version` prints 2.3-46 through 2.3-53, or 2.3-50ubuntu1.
- You build container images or CI runners from `debian:testing`, `debian:sid` or Ubuntu 26.10 and the image installs `anacron`. Run the same command inside the image.
- Debian stable and Ubuntu LTS releases are listed as not affected.

## If you are affected

1. Run `apt update` and upgrade `anacron` to 2.3-53.1 on Debian or 2.3-50ubuntu1.1 on Ubuntu 26.10. Rebuild images that carry the old version.
2. On a machine where other local users or untrusted workloads had access while the old version was installed, review root-owned changes since the package was installed. Rebuild the machine if you cannot account for them.
3. No source read names files left behind or credentials taken. If step 2 finds changes you cannot explain, rotate the credentials stored on that machine.

See [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md).

## Prevention

- Build production images from stable releases, and pin base images by digest.
- Do not give untrusted workloads a local account on a machine that holds credentials.
- See [supply-chain attack surface](../prevention/supply-chain-attack-surface.md).

## Sources

- [Debian security tracker, CVE-2026-159651](https://security-tracker.debian.org/tracker/CVE-2026-159651), read 2026-12-25.
- [Ubuntu, CVE-2026-159651](https://ubuntu.com/security/CVE-2026-159651), published 2026-12-25, read 2026-12-25.
- [CVE-2026-159651](https://cveawg.mitre.org/api/cve/CVE-2026-159651), MITRE, 2026-12-24.
- [oss-security, "backdoor in upstream anacron since Dec 2025"](https://www.openwall.com/lists/oss-security/2026/12/24/12), Google Security. Used here for the versions, the dates and the report to Debian.
- [The Hacker News, "Google Uncovers Linux Backdoor Hidden in Anacron Package Shipped with Ubuntu and Debian"](https://thehackernews.com/2026/12/google-uncovers-linux-backdoor-hidden.html), 2026-12-25.
- [Hacker News item 51041924](https://news.ycombinator.com/item?id=51041924), 640 points when read on 2026-12-25.
- Not opened: the Debian bug report and the packaging commits. X, Bluesky and Reddit were not covered.
