---
id: 2026-12-holistics-security-incident-data-source-credentials-embed-secret-keys-rotate
title: "Holistics security incident: data source credentials and Embedded Analytics secret keys exposed; rotate database credentials"
date_disclosed: 2026-12-05
last_updated: 2026-12-06
severity: high
status: active
ecosystems: [holistics, business-intelligence, database, saas]
tools_affected: ["Holistics workspaces with connected data sources", "applications that sign Holistics Embedded Analytics links with a secret key", "databases and warehouses whose credentials are stored in Holistics"]
tags: [breach, database-credentials, embedded-analytics, credential-rotation, saas, status-page]
---

## TL;DR

[Holistics](https://status.holistics.io/cmxarbzq1004r1mnrmjfemtlb) opened a security incident on 2026-12-05 titled "Data Source Credential Rotation Required". It says customers reported suspicious activity involving data source credentials and that Embedded Analytics secret keys were exposed. Rotate the database credentials stored in Holistics. Holistics rotated the embed keys itself, so update your backend with the new ones. The investigation is open.

## What happened

Holistics is a hosted business intelligence product. A workspace stores the credentials it uses to query a customer's databases and warehouses. All times below are UTC, from the [status page](https://status.holistics.io/cmxarbzq1004r1mnrmjfemtlb) as read on 2026-12-06.

| Time | Status page state | What Holistics says |
|---|---|---|
| 2026-12-05 19:00 | Investigating | Customers reported "suspicious activity involving data source credentials". An initial advisory went to all customer administrators. |
| 2026-12-05 19:19 | Update | The investigation "identified exposure of secret keys used for Holistics Embedded Analytics". Customers should treat those keys as compromised. |
| 2026-12-05 20:33 | Update | Holistics "completed the rotation of all embed link secret keys" on customers' behalf. Existing embed links stay. |
| 2026-12-06 12:21 | Identified | A preliminary incident report went to customers and affected companies. The investigation "remains ongoing". |

The status page does not print the initial advisory or the preliminary report. No text read for this file gives a cause, a start date, a customer count or the kinds of data source affected. The incident reached this corpus through [Hacker News item 50776717](https://news.ycombinator.com/item?id=50776717), which had no comments when read.

## Am I affected?

- You are in scope if your organisation has a Holistics workspace with a connected data source, or signs Embedded Analytics links.
- Holistics says the initial advisory went to all customer administrators. If you did not receive the preliminary report, it says to contact its support team.
- Check each database and warehouse for logins by the Holistics user from addresses that are not Holistics. This check is this file's suggestion. The status page gives no addresses or dates.

## If you are affected

1. Rotate the credential of every data source connected to Holistics, as the incident title asks. Rotate it in the database first, then update Holistics.
2. For Embedded Analytics, Holistics gives three steps: open your existing embed links to get the new secret keys, update your application backend, and verify that the embeds work.
3. Holistics also says to review embedded analytics access activity for suspicious or unauthorized activity.
4. As this file's suggestion, give the Holistics database user read-only access to only the schemas it reports on, and review that database's audit log for queries you do not recognise.
5. Follow [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md) if the stored credential was a cloud warehouse key.

## Prevention

- Give each SaaS tool its own database user with the narrowest grant that works. See [credential hygiene](../prevention/credential-hygiene.md).
- Restrict database logins for that user to the vendor's published address ranges where the database supports it.

## Sources

- [Holistics status: Security Incident – Data Source Credential Rotation Required](https://status.holistics.io/cmxarbzq1004r1mnrmjfemtlb), read 2026-12-06. Four entries from 2026-12-05 19:00 UTC to 2026-12-06 12:21 UTC.
- [Hacker News item 50776717](https://news.ycombinator.com/item?id=50776717), 2026-12-05, 4 points, no comments when read.
- Single source: the vendor. The customer advisory and the preliminary report were not opened. No outlet coverage was found on 2026-12-06.
