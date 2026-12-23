---
id: 2026-12-nocodb-cloud-breach-integration-url-internal-network-config-read-rotate-stored-credentials
title: "NocoDB Cloud breach of 2026-12-16: attacker reached the internal network through an integration URL and read configuration; rotate stored integration credentials"
date_disclosed: 2026-12-16
last_updated: 2026-12-23
severity: high
status: contained
ecosystems: [nocodb, saas, no-code, managed-database]
tools_affected: ["NocoDB Cloud workspaces", "external database and integration credentials stored in NocoDB Cloud", "some self-hosted NocoDB installations (license details only)"]
tags: [vendor-breach, saas-breach, ssrf, stored-credentials, ci-cd, source-code, credential-rotation, vendor-statement]
---

## TL;DR

[NocoDB's final report](https://nocodb.com/blog/incident-report-december-16-2026), dated 2026-12-18, says an attacker had access to NocoDB Cloud's internal systems for 3 hours and 8 minutes on 2026-12-16. The attacker read production configuration and obtained credentials that let them copy private source code. Configuration and account data of "a small number of customers" was exposed. NocoDB says records in active customer workspaces were not accessed and usable API tokens and passwords were not taken. Sign in again, and rotate the external database and third-party credentials you stored in NocoDB Cloud.

## What happened

Every fact here is from NocoDB's report, read on 2026-12-23. All times are UTC.

| When | What the report says |
|---|---|
| 2026-12-15, from 16:25 | The attacker began probing from an account they had created |
| 2026-12-16, from 03:48 | First confirmed unauthorized access to the internal network |
| 2026-12-16, 05:27 | The team noticed an error accessing internal APIs |
| 2026-12-16, 06:22 | NocoDB Cloud taken offline |
| 2026-12-16, 06:24 | The attacker's access to the cloud account revoked |
| 2026-12-16, 06:56 | Access to the source repository and build pipeline revoked |
| 2026-12-16, 16:46 | Affected customers told to rotate keys, exposed read-only logins replaced |
| 2026-12-16, 17:48 | Service restored |
| 2026-12-17 | The database provider's connection records confirmed no direct database connection by the attacker |

The report says the attacker "found a way to make our servers fetch an internal address through an integration URL". That gave access to the internal network and then to the cloud account. From there the attacker read production configuration and queried the internal metadata database through NocoDB's own application. The attacker also obtained credentials that let them copy private source code and "compromise parts of our build and CI/CD pipeline".

The report says the attacker had reverse-engineered the NocoDB Enterprise Docker image to map the APIs. NocoDB is withholding further technical detail.

What NocoDB says was exposed, for a small number of customers it has contacted:

- Connection settings for external databases and integrations. For 2 customers these included a password.
- Read-only logins that some workspaces use to let external tools read their data. NocoDB replaced these.
- License details for some self-hosted installations.
- Names and email addresses, workspace names, partial data source settings without passwords, and the opening lines of some automations.

What NocoDB says did not happen:

- Records in active customer workspaces "were not accessed or modified".
- "Usable API tokens and NocoDB account passwords were not taken." The first few characters of 16 API tokens were seen.
- "No published Docker image was altered."
- "We found no evidence of bulk data extraction."

The attacker also triggered the routine cleanup of deleted workspaces ahead of schedule. NocoDB says no active workspace was affected.

NocoDB says it replaced every credential that could have been exposed and restricted internal administrative endpoints to its private network. It says some earlier alerts were not reaching the team because of a misconfiguration.

The report page shows a first notice, "Security Disclosure: Wednesday December 16th", with this summary: "NocoDB detected an AI-driven attack attempting to access its internal systems. As a precaution, rotate the credentials of every external service connected through NocoDB integrations." The final report does not repeat the "AI-driven" description.

## Am I affected?

- You have a NocoDB Cloud account. All users were signed out.
- NocoDB emailed you about your account. The report says customers who have not heard from NocoDB were not identified as affected.
- You stored external database or third-party credentials in NocoDB Cloud integrations.

The report is about NocoDB Cloud. It says no published Docker image was altered. For self-hosted installs it lists only license details as exposed.

## If you are affected

NocoDB's steps:

1. Sign in again. The report says existing API tokens still work.
2. "Consider rotating stored credentials." NocoDB recommends rotating the passwords and credentials stored in NocoDB Cloud for external databases and third-party services.
3. Follow NocoDB's email if you received one.

This step goes beyond the report:

- Review the logs of each external database you connected to NocoDB Cloud for connections from 2026-12-15 onward that you do not recognize.

See [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md).

## Prevention

- Give each SaaS integration its own database user with the least access it needs, so one vendor's breach is one credential to rotate.
- See [credential hygiene](../prevention/credential-hygiene.md).

## Sources

- [NocoDB, "Incident Report: December 16th Security Incident"](https://nocodb.com/blog/incident-report-december-16-2026), dated 2026-12-18, read 2026-12-23. Single source: the vendor.
- [NocoDB, "Security Disclosure: Wednesday December 16th"](https://nocodb.com/blog/security-disclosure-december-16-2026), the first notice. Only its summary line on the report page was read.
- [Hacker News item 51014342](https://news.ycombinator.com/item?id=51014342), 2 points when read on 2026-12-23. Where the sweep found the report.
- X, Bluesky and Reddit were not covered.
