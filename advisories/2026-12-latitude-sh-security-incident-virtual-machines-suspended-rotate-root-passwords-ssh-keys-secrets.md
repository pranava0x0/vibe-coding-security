---
id: 2026-12-latitude-sh-security-incident-virtual-machines-suspended-rotate-root-passwords-ssh-keys-secrets
title: "Latitude.sh security incident: virtual machines suspended and API offline since 2026-12-07; change root passwords, review SSH keys, rotate secrets"
date_disclosed: 2026-12-07
last_updated: 2026-12-08
severity: high
status: active
ecosystems: [latitude-sh, cloud, bare-metal, hosting, terraform]
tools_affected: ["Latitude.sh virtual machines", "Latitude.sh bare metal servers", "Latitude.sh API, dashboard, CLI and Terraform provider", "platforms that rent servers from Latitude.sh"]
tags: [breach, hosting, cloud, credential-rotation, ssh-keys, vendor-incident, cause-not-stated]
---

## TL;DR

[Latitude.sh's status page](https://status.latitude.sh/) says virtual machine access is suspended and its API, dashboard, CLI and Terraform provider are offline while forensic investigations continue. On 2026-12-08 at 01:16 UTC it told all customers to change root passwords, review SSH keys, rotate secrets kept on servers and monitor for suspicious activity. Latitude.sh says running bare metal servers are not affected. It has not stated a cause or said whether customer systems were accessed.

## What happened

All times are UTC and come from the incident's updates in the status page JSON, read on 2026-12-08. The entry is titled "Service degradation identified" and its state is "identified".

| Time | Latitude.sh's update |
|---|---|
| 2026-12-07 15:16 | The API was taken offline. The dashboard, API, CLI and Terraform provider are unavailable. Deployments, reinstalls and power actions cannot be requested. |
| 2026-12-07 20:50 | "Virtual machines will be temporarily turned off." Running bare metal servers are not affected. |
| 2026-12-07 21:16 | "Virtual machine access is suspended until further notice." |
| 2026-12-08 01:16 | All customers are asked to take four precautionary measures. |
| 2026-12-08 10:17 | Forensic investigations continue with an external cybersecurity firm. Work continues to restore virtual machines, API and control plane access. |

None of the five updates calls the event a security incident. The 10:17 update names "forensic investigations" and an "external cybersecurity firm".

[The Hacker News](https://thehackernews.com/2026/12/cloud-infra-provider-latitude-shuts.html) reports that the parent company, Megaport, halted trading in its shares on 2026-12-08 "pending an announcement by Megaport in relation to a security incident". The outlet says the notice does not name Latitude.sh and that Reuters connected the two. The outlet also reports that Fly.io, which rents bare metal servers from Latitude.sh, is checking those machines and has "not confirmed any impact on Fly.io hosts or customer workloads".

No Latitude.sh text read for this file says what was accessed, how, or from when.

## Am I affected?

- You are in scope if you run virtual machines or bare metal servers at Latitude.sh, or manage them through its API or Terraform provider.
- The vendor's four measures are addressed to all customers, including bare metal customers whose servers stayed online.
- A service hosted on a platform that rents from Latitude.sh depends on that platform's own statement.

## If you are affected

Latitude.sh's measures, from the 2026-12-08 01:16 update:

1. Change the root password.
2. Review SSH keys for unexpected entries.
3. Rotate secrets kept on your servers.
4. Monitor for suspicious activity on your account and servers.

As this file's suggestions, beyond the vendor's list:

5. Replace Latitude.sh API tokens used by CI, Terraform and coding agents once the API is back.
6. Expect Terraform runs against the Latitude.sh provider to fail while the API is offline. Do not let an agent retry them in a loop or remove state to get past the error.

See [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md).

## Prevention

- Keep application secrets in a secret manager outside the host, so a host-level rotation is one change.
- Use SSH certificates or short-lived keys where the platform allows it.
- See [credential hygiene](../prevention/credential-hygiene.md).

## Sources

- [Latitude.sh status page](https://status.latitude.sh/), incident opened 2026-12-07, read as JSON on 2026-12-08. Five updates.
- [The Hacker News: Cloud Infra Provider Latitude Shuts Down VMs, Urges Credential Rotation After Security Incident](https://thehackernews.com/2026/12/cloud-infra-provider-latitude-shuts.html), 2026-12-08. The Megaport trading halt and the Fly.io statement.
- [Hacker News item 50803045](https://news.ycombinator.com/item?id=50803045), 2026-12-08, 8 points.
- Not opened: the Megaport ASX notice, the Reuters report and the Fly.io incident thread.
