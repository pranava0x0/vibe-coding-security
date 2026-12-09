---
id: 2026-12-latitude-sh-security-incident-virtual-machines-suspended-rotate-root-passwords-ssh-keys-secrets
title: "Latitude.sh incident: 20 customer servers accessed, five of them compromised, in logs analysed so far; change root passwords, review SSH keys, rotate secrets"
date_disclosed: 2026-12-07
last_updated: 2026-12-09
severity: high
status: active
ecosystems: [latitude-sh, cloud, bare-metal, hosting, terraform]
tools_affected: ["Latitude.sh virtual machines", "Latitude.sh bare metal servers", "Latitude.sh API, dashboard, CLI and Terraform provider", "platforms that rent servers from Latitude.sh"]
tags: [breach, hosting, cloud, credential-rotation, ssh-keys, vendor-incident, cause-not-stated, customer-servers-accessed]
---

## TL;DR

[Latitude.sh's status page](https://status.latitude.sh/) said on 2026-12-09 that log analysis "identified 20 physical servers that had been accessed, of which five servers had been compromised". It had analysed logs for about 13,000 of more than 16,000 active customer servers. A back-office database with "limited customer information" also "appears to have been accessed". The API and portal are back with limits, and Latitude.sh has not stated a cause. Its request to all customers stands: change root passwords, review SSH keys, rotate secrets kept on servers and monitor for suspicious activity.

## What happened

All times are UTC and come from the incident's updates in the status page JSON, read on 2026-12-08. The entry is titled "Service degradation identified" and its state is "identified".

| Time | Latitude.sh's update |
|---|---|
| 2026-12-07 15:16 | The API was taken offline. The dashboard, API, CLI and Terraform provider are unavailable. Deployments, reinstalls and power actions cannot be requested. |
| 2026-12-07 20:50 | "Virtual machines will be temporarily turned off." Running bare metal servers are not affected. |
| 2026-12-07 21:16 | "Virtual machine access is suspended until further notice." |
| 2026-12-08 01:16 | All customers are asked to take four precautionary measures. |
| 2026-12-08 10:17 | Forensic investigations continue with an external cybersecurity firm. Work continues to restore virtual machines, API and control plane access. |

None of the five updates read on 2026-12-08 calls the event a security incident. The 10:17 update names "forensic investigations" and an "external cybersecurity firm".

[The Hacker News](https://thehackernews.com/2026/12/cloud-infra-provider-latitude-shuts.html) reports that the parent company, Megaport, halted trading in its shares on 2026-12-08 "pending an announcement by Megaport in relation to a security incident". The outlet says the notice does not name Latitude.sh and that Reuters connected the two. The outlet also reports that Fly.io, which rents bare metal servers from Latitude.sh, is checking those machines and has "not confirmed any impact on Fly.io hosts or customer workloads".

As of 2026-12-08, no Latitude.sh text said what was accessed. The 2026-12-09 update below gives counts. No Latitude.sh text read says how the access happened or from when.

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

5. Replace Latitude.sh API tokens used by CI, Terraform and coding agents. The API was back with limits on 2026-12-09.
6. Terraform runs against the Latitude.sh provider may fail while functionality is limited. Do not let an agent retry them in a loop or remove state to get past the error.

See [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md).

## Prevention

- Keep application secrets in a secret manager outside the host, so a host-level rotation is one change.
- Use SSH certificates or short-lived keys where the platform allows it.
- See [credential hygiene](../prevention/credential-hygiene.md).

## Update 2026-12-09: servers accessed, back-office database, partial restoration

The status entry held ten updates when read as JSON on 2026-12-09. Its title is still "Service degradation identified" and its state "identified". The 00:35 UTC update is headed "Status update: 9 Dec / 00:30 UTC" and says, "Based on investigations current at this point in time":

| Point | Latitude.sh's words |
|---|---|
| Customer servers | "We have analysed logs for approximately 13,000 of our more than 16,000 active customer servers. Analysis identified 20 physical servers that had been accessed, of which five servers had been compromised." |
| Customer data | "A back-office database containing limited customer information appears to have been accessed." |
| Notification | "Customers known to be impacted have been notified of the incident". |
| Bare metal | "All active bare metal servers remain operational." |
| What was isolated | The company "isolated elements of the Latitude.sh platform, temporarily restricting customer access to the API and control plane and suspending access to virtual machines". |

The 05:47 and 11:33 UTC updates say the APIs and the portal are back online "with some functionality limitations" while investigations continue.

The update does not say what "accessed" and "compromised" mean, which customers own the servers, what the database held, or how the access happened. The log analysis did not cover every server when the counts were given.

A customer who has not been notified is not cleared by that: the vendor's four measures are still addressed to all customers.

## Sources

- [Latitude.sh status page](https://status.latitude.sh/), incident feed re-read as JSON on 2026-12-09: ten updates, the newest at 2026-12-09 11:33 UTC.
- [Latitude.sh status page](https://status.latitude.sh/), incident opened 2026-12-07, read as JSON on 2026-12-08. Five updates.
- [The Hacker News: Cloud Infra Provider Latitude Shuts Down VMs, Urges Credential Rotation After Security Incident](https://thehackernews.com/2026/12/cloud-infra-provider-latitude-shuts.html), 2026-12-08. The Megaport trading halt and the Fly.io statement.
- [Hacker News item 50803045](https://news.ycombinator.com/item?id=50803045), 2026-12-08, 8 points.
- Not opened: the Megaport ASX notice, the Reuters report and the Fly.io incident thread.
