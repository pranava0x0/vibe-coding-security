---
id: 2026-12-gvisor-four-bug-sandbox-escape-to-host-root-fixed-release-20261130-0-directfs-bypass-under-review
title: "gVisor: four chained bugs let a container image reach host root; fixed in release-20261130.0, a bypass of one fix is under review"
date_disclosed: 2026-12-08
last_updated: 2026-12-09
severity: high
status: mitigated
ecosystems: [gvisor, containers, kubernetes, sandbox]
tools_affected: ["gVisor release-20261019.0 through release-20261109.0 in the default configuration", "agent sandboxes and code-execution services that run untrusted images or code on self-managed gVisor"]
tags: [sandbox-escape, container-escape, gvisor, runsc, systrap, directfs, agent-sandbox, no-cve, incomplete-fix]
---

## TL;DR

[Theori's Xint team](https://xint.io/blog/4-vulnerabilities-that-enabled-a-gvisor-escape) chained four gVisor bugs so that a container image the attacker controls ran code as root on the host. The post says it worked in the default configuration, with "No special flags or additional configuration". The affected releases are release-20261019.0 through release-20261109.0, and release-20261130.0 blocks the chain. Xint says the fix for the fourth bug is incomplete and that its bypass report is under vendor review. Upgrade self-managed gVisor to the newest release, and do not rely on it as the only boundary around untrusted code.

## What happened

Xint's post is dated 2026-12-08. It credits researcher Taisic Yun. No CVE id appears in the post.

| Bug | Component | Fix, per Xint | Release |
|---|---|---|---|
| 1 | systrap | pull request 18072 | release-20261130.0 |
| 2 | systrap | pull request 18073 | release-20261130.0 |
| 3 | systrap | pull request 18074 | release-20261130.0 |
| 4 | DirectFS | pull request 15597 | release-20261116.0 |

The [release-20261130.0 notes](https://github.com/google/gvisor/releases/tag/release-20261130.0) list the three systrap pull requests by number. The release page gives its date as 2 December.

Xint's timeline:

| Date | Event |
|---|---|
| 2026-10-24 | Xint found the four bugs and the chain. |
| 2026-11-03 | Reported to the gVisor team. |
| 2026-11-17 | release-20261116.0, with pull request 15597. |
| 2026-12-02 | release-20261130.0, with pull requests 18072, 18073 and 18074. |
| 2026-12-02 | Xint reported a bypass of pull request 15597. "It's currently under vendor review." |

Xint says bug 4 was treated as a duplicate of an issue reported earlier by Mohammed Hanan M T P and Parsa Babadi. It also says "the same release included #16485", which added device cgroup restrictions as another layer against the last stage of the chain. The release notes read for this file do not list that number.

The outcome Xint reports is read and write access to the host's root block device, then code execution as UID 0 on the host. The result is from Xint's own tests. No source read reports use in an attack.

[The Hacker News](https://thehackernews.com/2026/12/researchers-chain-four-gvisor-flaws-to.html) reports that no Google Cloud security bulletin had referenced the research, and that whether GKE Sandbox or Cloud Run ran affected builds "is not established". The gVisor releases page showed three newer releases on 2026-12-09: 20261207.0, 20261207.1 and 20261207.2. No source read says any of them fixes the bypass.

## Am I affected?

- You are in scope if you run gVisor yourself and let it execute images or code you do not control. Agent sandboxes and code-interpreter services are the common case.
- Check the release your hosts run. Xint lists release-20261019.0 through release-20261109.0 as affected by the chain. The three systrap fixes first appear in release-20261130.0.
- A managed service that uses gVisor depends on that provider's statement. None was found.

## If you are affected

- Upgrade to release-20261130.0 or later. The Hacker News notes the update must cover the `runsc` binary, the containerd shim and the binaries shipped with them.
- Xint gives no workaround and no detection guidance.
- Until the bypass report is resolved, treat DirectFS as a boundary with an open report against it.

## Prevention

- Layer controls under the sandbox: no host credentials in the workload, a separate node or VM per tenant, and network egress limits. Xint's post makes the same point about a second layer.
- Follow a release channel, not one pinned build. See [agent sandboxing](../prevention/agent-sandboxing.md).

## Sources

- [Xint: 4 Vulnerabilities That Enabled a gVisor Escape](https://xint.io/blog/4-vulnerabilities-that-enabled-a-gvisor-escape), 2026-12-08. Versions, pull request numbers, timeline, the bypass report.
- [gVisor release-20261130.0](https://github.com/google/gvisor/releases/tag/release-20261130.0) and the [releases page](https://github.com/google/gvisor/releases), read through a summarizing fetch on 2026-12-09. The three pull request lines and the release list. The page prints dates without a year.
- [The Hacker News: Researchers Chain Four gVisor Flaws to Escape Container Sandbox and Gain Host Root](https://thehackernews.com/2026/12/researchers-chain-four-gvisor-flaws-to.html), read 2026-12-09. Outlet account of Xint's post, and the statements on Google Cloud.
- One research team found the bugs. The vendor's release notes confirm the three fixes by number. No vendor advisory was found.
- Not opened: the four pull requests and gVisor's security advisories page.
