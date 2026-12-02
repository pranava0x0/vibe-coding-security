---
id: 2026-12-airbyte-cloud-intrusion-customer-connector-credentials-read-rotate
title: "Airbyte Cloud: an intruder read stored connector credentials on 2026-11-16; rotate what you stored, and check Airbyte Core images from 2026-11-25"
date_disclosed: 2026-12-01
last_updated: 2026-12-02
severity: high
status: contained
ecosystems: [airbyte, docker, saas]
tools_affected: ["Airbyte Cloud", "Airbyte Core (open source) deployed or upgraded on 2026-11-25", "Airbyte MCP (offline)", "databases, warehouses, SaaS APIs and cloud accounts whose credentials were stored in Airbyte"]
tags: [airbyte, data-pipeline, breach, stored-credentials, oauth, ci-secrets, docker-hub, credential-rotation, vendor-incident]
---

## TL;DR
An intruder got into Airbyte Cloud on 2026-11-16 and read some of the credentials customers had stored for their connectors, per [Airbyte's incident post](https://airbyte.com/blog/what-happened-in-november). Airbyte says about 20% of Cloud customers had credentials read or not ruled out, and it contacted each one. Rotate every database, API, OAuth and cloud credential you gave Airbyte. Self-hosted users have a separate check for 2026-11-25.

## What happened

Airbyte published its account on 2026-12-01. Times are Pacific, as the post gives them.

| Date | Event, per Airbyte |
|---|---|
| 2026-11-16 | Probing of the MCP and Connector Builder endpoints, then access to CI and CI secrets at 11 AM. First credential access at 6:20 PM. Escalated as an incident at 10:36 PM |
| 2026-11-17 | Airbyte Cloud taken offline |
| 2026-11-19 | New access evidence. Affected customers contacted and all users advised to rotate |
| 2026-11-19 to 11-20 | Cloud web app, API and most replication jobs restored |
| 2026-11-25 | The intruder published tampered platform images and nine connector images on Docker Hub. Airbyte stopped pulls and replaced every image by 1:40 PM |
| 2026-12-01 | Post published. Some OAuth connectors are still being restored and Airbyte MCP "remains offline pending security testing" |

What the post says was and was not reached:

- "For about 20% of Airbyte Cloud customers, we either confirmed their credentials were read or could not rule it out, and contacted each one directly."
- "we found no evidence that customers' synced data was taken."
- Airbyte Flex data planes were not affected.
- Airbyte rotated all of its OAuth apps, which revoked existing OAuth connections in connectors.

The post says the intruder used "two main weaknesses related to public endpoints". It does not describe them further. Airbyte says an outside firm, IronGate Cybersecurity, supports its conclusion that the incident is contained, and that later attempts to return failed.

Airbyte's [advisory for open-source users](https://airbyte.com/blog/advisory-for-open-source), dated 2026-11-25 and updated 2026-11-26, lists the tampered images by tag and digest. It says the platform images affected were tagged 2.5.0, and that instances "deployed between 10:35AM to 1:40PM PT, November 25th" are affected. The image list is in [the tampered images file](2026-11-airbyte-docker-hub-tampered-images-replace-and-rotate.md).

## Am I affected?

- Airbyte Cloud customer: yes for rotation purposes. Airbyte told all users to rotate as a precaution on 2026-11-19, and told the affected customers directly.
- Airbyte Core, self-hosted: check whether you deployed or upgraded on 2026-11-25, or ran a connector version listed in the open-source advisory after its listed time.
- Airbyte Flex: the post says data planes were not affected.

The post gives one behaviour to look for in your own logs: use of a credential shared with Airbyte "from an IP outside Airbyte's published Cloud egress IPs, or bulk reads and listing calls that Airbyte syncs don't normally make". It also lists AWS role session names. Take those from the post.

## If you are affected

1. Rotate every credential stored in an Airbyte source or destination: database users, API keys, OAuth tokens and cloud service accounts.
2. Review each system's access log from 2026-11-16 until the time you rotated. The post asks for that window.
3. Reconnect OAuth connectors after rotation. Airbyte revoked the old connections.
4. Airbyte Core: upgrade to 2.6.0, the version the open-source advisory names, and rotate the environment variables available to the platform if you deployed or upgraded in the 2026-11-25 window. Upgrade any listed connector and rotate what it used.
5. For cloud accounts, follow [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md).

## Prevention

- Give a pipeline tool a dedicated, least-privilege account per source, so one stored credential cannot read everything. See [credential hygiene](../prevention/credential-hygiene.md).
- Pin container images by digest and mirror them, so a retagged image is not pulled on the next deploy. See [supply chain attack surface](../prevention/supply-chain-attack-surface.md).

## Sources

- [Airbyte, "What happened in November"](https://airbyte.com/blog/what-happened-in-november), 2026-12-01: timeline, scope, quoted sentences and steps. Single source: the vendor.
- [Airbyte, security advisory for open-source users](https://airbyte.com/blog/advisory-for-open-source), 2026-11-25, updated 2026-11-26: image tags, times and upgrade targets.
- Not opened: Airbyte's status page, the customer notifications and the IronGate report, which the post says is available on request.
