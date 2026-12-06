---
id: 2026-12-holistics-security-incident-data-source-credentials-embed-secret-keys-rotate
title: "Holistics breach: stored data source credentials and their encryption key taken from an internal warehouse; rotate database credentials"
date_disclosed: 2026-12-05
last_updated: 2026-12-06
severity: critical
status: active
ecosystems: [holistics, business-intelligence, database, saas]
tools_affected: ["Holistics workspaces with connected data sources", "applications that sign Holistics Embedded Analytics links with a secret key", "databases and warehouses whose credentials are stored in Holistics"]
tags: [breach, database-credentials, embedded-analytics, credential-rotation, saas, status-page]
---

## TL;DR

[Holistics](https://status.holistics.io/cmxarbzq1004r1mnrmjfemtlb) confirms unauthorized access to an internal data warehouse that held copies of customer data source credentials. It says the party obtained the encrypted credentials and the encryption key, and that Embedded Analytics secret keys were exposed. All customers should rotate the database credentials and cloud access keys connected to Holistics, review IP allowlisting and review access logs. The investigation is open.

## What happened

Holistics is a hosted business intelligence product. A workspace stores the credentials it uses to query a customer's databases and warehouses. All times below are UTC, from the [status page](https://status.holistics.io/cmxarbzq1004r1mnrmjfemtlb) as read on 2026-12-06.

| Time | Status page state | What Holistics says |
|---|---|---|
| 2026-12-05 19:00 | Investigating | Customers reported "suspicious activity involving data source credentials". The investigation "confirmed unauthorized access to certain Holistics internal systems, including an internal data warehouse containing copies of customer data source credentials". |
| 2026-12-05 19:19 | Update | The investigation "identified exposure of secret keys used for Holistics Embedded Analytics". Customers should treat those keys as compromised. |
| 2026-12-05 20:33 | Update | Holistics "completed the rotation of all embed link secret keys" on customers' behalf. Existing embed links stay. |
| 2026-12-06 12:21 | Identified | A preliminary incident report went to customers and affected companies. The investigation "remains ongoing". |

The 19:00 entry also says:

- The unauthorized party "obtained access to both encrypted data source credentials and the associated encryption key". Holistics advises "all customers across our hosting regions" to treat existing data source credentials as compromised.
- "At this stage, we have not identified evidence of direct compromise of our production application servers."
- Holistics disabled access to the affected internal data warehouse and a staging environment. It is investigating "whether data within customer databases has been accessed or modified".
- Connections protected by IP allowlisting or reverse SSH tunneling "are at significantly lower risk of unauthorized direct access".
- Holistics "will temporarily disable access to selected customer accounts" where it sees elevated risk and cannot reach an administrator.

The entry gives no cause, start date or customer count. The preliminary report was not opened. The incident reached this corpus through [Hacker News item 50776717](https://news.ycombinator.com/item?id=50776717), which had no comments when read.

## Am I affected?

- Every customer with a connected data source is in scope. Holistics addresses the advice to all customers in all hosting regions.
- Holistics says the risk of direct database access is lower with IP allowlisting or a reverse SSH tunnel. It says those customers should still rotate.
- If you did not receive the preliminary report, Holistics says to contact its support team.

## If you are affected

Holistics lists three actions:

1. Revoke and rotate the database credentials and cloud access keys used to connect to Holistics. It says a rotation made after its earlier advisory may need repeating.
2. Review database IP allowlisting. Restrict access to authorized addresses, or enable allowlisting if it is off.
3. Review database and cloud access logs for suspicious or unauthorized activity.

For Embedded Analytics, Holistics rotated the keys itself. Open your existing embed links to get the new secret keys, update your application backend and verify that the embeds work.

As this file's suggestion, give the Holistics database user read-only access to only the schemas it reports on. Follow [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md) for a cloud warehouse key.

## Prevention

- Give each SaaS tool its own database user with the narrowest grant that works. See [credential hygiene](../prevention/credential-hygiene.md).
- Turn on IP allowlisting for every database a SaaS tool connects to. Holistics says it lowers the risk here.

## Sources

- [Holistics status: Security Incident – Data Source Credential Rotation Required](https://status.holistics.io/cmxarbzq1004r1mnrmjfemtlb), read 2026-12-06. Four entries from 2026-12-05 19:00 UTC to 2026-12-06 12:21 UTC. The page was read twice. The first print stopped before the 19:00 entry's full text.
- [Hacker News item 50776717](https://news.ycombinator.com/item?id=50776717), 2026-12-05, 4 points, no comments when read.
- Single source: the vendor. The preliminary report was not opened. No outlet coverage was found on 2026-12-06.
