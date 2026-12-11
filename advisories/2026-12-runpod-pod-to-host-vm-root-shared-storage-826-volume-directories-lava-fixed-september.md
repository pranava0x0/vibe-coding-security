---
id: 2026-12-runpod-pod-to-host-vm-root-shared-storage-826-volume-directories-lava-fixed-september
title: "RunPod: a rented Pod could reach root on its host VM and other tenants' network volumes, per Lava; fixed in September 2026"
date_disclosed: 2026-12-10
date_fixed: 2026-09-28
last_updated: 2026-12-11
severity: high
status: unconfirmed
ecosystems: [runpod, gpu-cloud, cloud]
tools_affected: ["RunPod Pods on one infrastructure provider's servers", "RunPod network volumes on the shared filesystem Lava tested"]
tags: [cross-tenant, gpu-cloud, tenant-isolation, metadata-service, shared-storage, single-source, no-cve, service-side-fix]
---

## TL;DR

[Lava reported on 2026-12-10](https://lava.security/blog/runpod-security-vulnerability) that a rented RunPod Pod could get root on its host virtual machine, and from there read or change files on a shared filesystem holding 826 volume directories. Lava says RunPod acted on the day of the report, 2026-09-19, and confirmed remediation on 2026-09-28. Lava relays that RunPod's log analysis found no evidence the account was used beyond Lava's research. RunPod's blog has no post about it. If a network volume held secrets before 2026-09-28, consider rotating them.

## What happened

Lava rented H100 GPUs. Its Pod ran as a container inside a virtual machine. Lava says the Pod could reach the host VM's metadata service without authentication, and the response held a password for an account on the VM with passwordless `sudo`. The VM accepted password logins over SSH from the internet.

From the VM, Lava says it could see the root of the shared filesystem behind RunPod's persistent network storage.

| Lava's finding | Figure in the post |
|---|---|
| Shared filesystem capacity | 378 TB total, 164 TB in use |
| Volume directories visible from the VM | 826 |
| Permissions on other users' volumes | read and modify |
| What Lava did | listed directory entries in "a small sample of volumes". It saw file names such as `.env` and did not open them |
| Cached container images on the VM | 86, the oldest from 2023-11-08, with earlier tenants' user and project names in the listing |

Lava also found operational credentials on the VM and what looked like provisioning packages on the shared storage that could be replaced. It did not test whether new machines install those packages. It says RunPod described the AWS, Datadog and VictoriaMetrics credentials as limited, "primarily for writing data and metrics".

RunPod's response exists only as Lava's account:

- 2026-09-19: Lava reported. RunPod "took immediate action" and confirmed the findings.
- 2026-09-28: RunPod "confirmed remediation and the implementation of additional security controls".
- RunPod blocked metadata access, locked the host account and blocked SSH to the affected infrastructure from the internet.
- RunPod said the issue "was limited to one underlying infrastructure provider, with less than 1% of its total servers affected".
- "Its log analysis found no evidence of the default account being used beyond our research activity."

[RunPod's blog](https://www.runpod.io/blog), read on 2026-12-11, has no post about it. No CVE exists. The status is `unconfirmed` because one firm is the only source, including for the fix.

## Am I affected?

- The post does not name the provider, the data centres or the dates the configuration existed. A RunPod user cannot tell from it whether a volume was on the affected storage.
- The exposure Lava describes is to another RunPod customer who took the same path before 2026-09-28. Lava relays that RunPod's log analysis found no evidence that anyone else did.
- Files on a network volume are the exposed data: model weights, datasets, `.env` files, notebooks with tokens.

## If you are affected

No source asks RunPod users to do anything. These are cautious steps.

1. List secrets that sat in files on a RunPod network volume before 2026-09-28. Rotate the ones that would be costly to lose. See [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md).
2. If you load model weights or code from a network volume into production, compare them against a copy you trust.
3. Ask RunPod support whether your volumes were on the affected provider.

## Prevention

- Keep secrets out of files on shared GPU-cloud storage. Pass them at run time from a secret store.
- Verify checksums of model artifacts loaded from rented storage.
- An earlier host-level finding on another GPU marketplace is in the [Vast.ai file](2026-11-vast-ai-cloud-sync-renter-to-host-root-write-patched-2026-11-04-eighth-rank.md).

## Sources

- [Lava, "Cross-Tenant Escape in Neoclouds: From One GPU to 164 TB of Data in Runpod"](https://lava.security/blog/runpod-security-vulnerability), Michael Katchinskiy, 2026-12-10, read 2026-12-11. Single source, including for RunPod's statements.
- [RunPod blog index](https://www.runpod.io/blog), read 2026-12-11. No post on this.
- [Hacker News item 50840509](https://news.ycombinator.com/item?id=50840509), 2 points, no comments when read.
