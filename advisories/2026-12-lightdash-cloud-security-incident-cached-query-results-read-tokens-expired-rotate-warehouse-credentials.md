---
id: 2026-12-lightdash-cloud-security-incident-cached-query-results-read-tokens-expired-rotate-warehouse-credentials
title: "Lightdash Cloud breach identified on 2026-12-06: cached query results of some customers read; tokens expired, rotate warehouse credentials"
date_disclosed: 2026-12-07
last_updated: 2026-12-08
severity: high
status: active
ecosystems: [lightdash, bi, saas, dbt, docker]
tools_affected: ["Lightdash Cloud, EU and US regions", "self-hosted Lightdash below 3.547.5", "data warehouses, GitHub, GitLab and dbt Cloud accounts connected to Lightdash", "AI provider keys and MCP clients connected to Lightdash", "CI jobs and scripts that use Lightdash service account tokens or personal access tokens"]
tags: [breach, bi, saas, warehouse-credentials, credential-rotation, mcp, vendor-incident]
---

## TL;DR

[Lightdash's status page](https://status.lightdash.com/incidents/mc8958y1wjmm) says it identified unauthorised access to parts of Lightdash Cloud at 22:00 UTC on 2026-12-06. Lightdash confirmed the attacker read cached query results from some customers. It found no evidence of access to its secret storage or application database, where warehouse credentials are stored encrypted. It expired every session, service account token and personal access token, and advises all customers to rotate warehouse credentials. Self-hosted users are told to upgrade to 3.547.5 or later.

## What happened

All times are UTC and come from the updates in the status entry's JSON, read on 2026-12-08.

| Time | Lightdash's update |
|---|---|
| 2026-12-06 22:00 | Lightdash identified unauthorised access to parts of Lightdash Cloud. |
| 2026-12-07 02:28 | Status entry opened. |
| 2026-12-07 09:59 | Lightdash says it took Lightdash Cloud offline in the EU and US regions as a precaution. "We have confirmed that some customer files stored by Lightdash Cloud were accessed." Affected customers are contacted directly. |
| 2026-12-07 11:32 | Customers are told to rotate credentials stored in Lightdash and to check audit logs "from 09:00 UTC on 6 December onwards". Self-hosted users are told to upgrade to 3.547.5 or later. |
| 2026-12-07 13:16 | An attacker used "two different attacks on lightdash (both now fixed)" to reach privileged actions in Lightdash's infrastructure, and read cached query results from some customers. |
| 2026-12-08 00:06 | Both regions are back online. The entry's state is "monitoring". |

The 13:16 update says Lightdash "found no evidence that the attacker was able to access our secret storage or application database, where your warehouse credentials and other secrets are stored and encrypted". The same update says: "We continue to advise all customers to rotate their credentials out of caution."

The 00:06 update says customers who have not heard from the team directly have "no evidence that any of your secrets or data was accessed". It promises a full incident report on 2026-12-08. The status entry held no report when read on 2026-12-08.

Lightdash does not name the two attacks, give a customer count, or say when the access began. The 09:00 UTC time on 2026-12-06 appears only as the start of the audit-log review window.

### Self-hosted Lightdash

The 09:59 and 11:32 updates say a security advisory with the required upgrades will be published. Page 1 of the [Lightdash advisory tab](https://github.com/lightdash/lightdash/security/advisories) showed no advisory dated after 2026-11-30 when read on 2026-12-08. Docker Hub shows the `lightdash/lightdash:3.547.5` tag updated on 2026-12-07 at 10:02 UTC, and 3.550.10 as the newest tag on 2026-12-08.

The tab's newest Critical advisory, an unauthenticated code execution fixed in 3.327.2, is in [a separate file](2026-11-lightdash-unauthenticated-rce-request-logging-ghsa-x9v4-5wxh-c3w7-exploited-fixed-3-327-2.md). No source read links that advisory to this incident.

## Am I affected?

- You are in scope if your organisation uses Lightdash Cloud in either region.
- Lightdash says it is contacting customers whose cached query results or files were read, by Slack or email.
- Every Cloud customer has tokens to recreate: sessions, service account tokens, SCIM tokens and personal access tokens were all expired.
- A self-hosted instance below 3.547.5 lacks the fixes Lightdash refers to. Check the image tag you deploy.

## If you are affected

Lightdash's action list, from the 2026-12-08 00:06 update:

1. Sign in again. All sessions were ended.
2. Recreate service account tokens and SCIM tokens under Organization settings, with the narrowest scope needed. Update CI and scripts, and delete the expired tokens.
3. Recreate personal access tokens under User settings with an expiry date. Update the CLI, CI and scripts.

Its recommended security steps:

4. Rotate warehouse credentials, if not already done. Create a new password, key or service-account key in the warehouse, update it in each project's connection settings, and revoke the old one in the warehouse. Update personal warehouse credentials too.
5. Check each provider's audit logs for Lightdash activity from 2026-12-06 onwards.
6. Reconnect or rotate third-party integrations and revoke old grants on the provider side. Lightdash lists GitHub and GitLab app installs and dbt project tokens, Slack, Live Sources, External Connections, dbt Cloud, Google, Microsoft Teams, Jira, Linear, AI provider keys and MCP clients.

Self-hosted: upgrade to 3.547.5 or later, per the 11:32 update.

See [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md).

## Prevention

- Give a BI tool a warehouse role that can read only the schemas it serves, so a rotation covers one narrow credential.
- Set an expiry on every personal access token and service account token a CI job or agent uses.
- See [credential hygiene](../prevention/credential-hygiene.md).

## Sources

- [Lightdash status: Lightdash Cloud Security Incident](https://status.lightdash.com/incidents/mc8958y1wjmm), opened 2026-12-07, read as JSON on 2026-12-08. Eleven updates. Single source: the vendor.
- [Lightdash advisory tab](https://github.com/lightdash/lightdash/security/advisories), page 1, read 2026-12-08.
- Docker Hub tag API for `lightdash/lightdash`, read 2026-12-08.
- [Hacker News item 50800115](https://news.ycombinator.com/item?id=50800115), 2026-12-07, 1 point.
- Not opened: the Lightdash blog and the emails sent to affected customers.
