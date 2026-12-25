---
id: 2026-12-zerotier-breach-hosted-controller-keys-possibly-accessed-recreate-networks-reset-mfa
title: "ZeroTier breach of 2026-12-18 to 2026-12-22: hosted controller keys could have been accessed; recreate networks and reset MFA"
date_disclosed: 2026-12-25
last_updated: 2026-12-25
severity: high
status: active
ecosystems: [zerotier, vpn, networking, saas]
tools_affected: ["ZeroTier networks on ZeroTier-hosted controllers created before the 2026-12-25 notice", "ZeroTier Central accounts and their MFA enrolment", "ZeroTier billing data (limited, per the vendor)"]
tags: [vendor-breach, saas-breach, vpn, mesh-network, controller-keys, network-membership, mfa-reset, status-page, single-source-vendor]
---

## TL;DR

[ZeroTier's status page](https://status.zerotier.com/posts/details/PEAUZTB) says an attacker had access to its internal network and databases between 2026-12-18 and 2026-12-22. ZeroTier says the attacker "could have accessed ZeroTier-hosted controller keys", which would let an adversary add unauthorized devices to a user's network. It says it cannot confirm the keys were accessed and has no evidence of such changes. ZeroTier recommends creating new networks, moving every device to them, and enrolling MFA again.

## What happened

Every fact here is from the status entry, read through the page's JSON on 2026-12-25. It has one update, posted on 2026-12-25 at 01:00 UTC. Its title is "Important information regarding December 21, 2026 data security incident".

| When | What ZeroTier says |
|---|---|
| 2026-12-18 to 2026-12-22 | "unauthorized access", per its preliminary findings |
| 2026-12-21 | ZeroTier detected the access |
| 2026-12-25 01:00 UTC | The notice was posted |

ZeroTier says the access "included our internal network, databases and limited billing data, and potentially code repositories."

On the controller keys it says: "Using these keys, a sophisticated adversary could modify user network configurations, including adding unauthorized devices to a user’s ZeroTier network. We cannot confirm if these keys were accessed and we have no evidence of this occurring."

It says traffic on ZeroTier networks "is end-to-end encrypted and cannot be read by ZeroTier or any device outside your ZeroTier network."

ZeroTier says it rotated all its credentials and security keys, patched vulnerabilities and deployed new servers. It does not describe the entry point. It says the investigation is ongoing, that it will engage independent forensics experts, and that it is contacting customers whose data may have been affected.

The notice does not say whether the client software or its downloads were changed. It says code repositories were "potentially" accessed.

## Am I affected?

- You have a network on a ZeroTier-hosted controller that was created before the notice. ZeroTier says networks created after the notice use new controller keys and "are unaffected by this incident."
- You have a ZeroTier account with MFA enrolled before the notice.
- A self-hosted controller is not named in the notice. The notice speaks only of "ZeroTier-hosted controller keys".

## If you are affected

ZeroTier's steps, "as a precaution":

1. Create new ZeroTier networks and migrate all devices to them.
2. Remove your current ZeroTier MFA setup and enroll again. Delete the old entry from your authenticator app and store the new recovery codes.
3. Turn MFA on if you were not using it.
4. Check your account for devices, administrators or network settings you do not recognise. If you find any, recreate your networks.

These steps go beyond the notice:

- Treat a host that trusts every device on the ZeroTier network as exposed to any device added to it. Check SSH, database and admin-panel logs for connections from ZeroTier addresses you do not recognise, from 2026-12-18.
- Do not rely on network membership as the only control for a development database, an agent's tool server or a home lab. Require a login on each service.

See [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md).

## Prevention

- Put authentication on every service that listens on a mesh or VPN interface.
- Review the member list of each network on a schedule, and alert on new members.
- See [credential hygiene](../prevention/credential-hygiene.md).

## Sources

- [ZeroTier status entry PEAUZTB](https://status.zerotier.com/posts/details/PEAUZTB), read as JSON (`/api/posts/PEAUZTB`) on 2026-12-25, one update. Single source: the vendor.
- [Hacker News item 51045551](https://news.ycombinator.com/item?id=51045551), 155 points when read on 2026-12-25. Where the sweep found the page.
- ZeroTier's blog index was read on 2026-12-25 and showed no incident post. Outlet coverage was not searched for. X, Bluesky and Reddit were not covered.
