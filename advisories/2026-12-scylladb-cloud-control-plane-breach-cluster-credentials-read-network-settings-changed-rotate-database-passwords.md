---
id: 2026-12-scylladb-cloud-control-plane-breach-cluster-credentials-read-network-settings-changed-rotate-database-passwords
title: "ScyllaDB Cloud breach: stored cluster credentials read, data read on clusters of 11 customers, incident closed 2026-12-21; rotate every database password"
date_disclosed: 2026-12-18
last_updated: 2026-12-23
severity: critical
status: contained
ecosystems: [scylladb, managed-database, aws, gcp]
tools_affected: ["ScyllaDB Cloud clusters", "ScyllaDB Cloud Bring Your Own Account deployments on AWS and GCP", "ScyllaDB Cloud personal API access tokens", "ScyllaDB Cloud portal and ScyllaDB University accounts"]
tags: [vendor-breach, managed-database, control-plane, stored-credentials, database-passwords, network-allowlist, credential-rotation, status-page]
---

## TL;DR

[ScyllaDB says](https://www.scylladb.com/2026/12/19/scylla-cloud-security-incident/) an attacker used stolen ScyllaDB credentials between 2026-12-16 and 2026-12-18 to read secrets in its cloud accounts and open network access to some customer clusters. It read data on some of them, and ScyllaDB notified "all 11 of those customers". [NebuSec's report](https://nebusec.ai/research/scylladb-security-incident/) says the attacker returned on 2026-12-19 with credentials that had been deleted from Jenkins but not revoked. ScyllaDB closed [the status incident](https://status.cloud.scylladb.com/incidents/8fs1nfq141x0) on 2026-12-21. Every Cloud customer should still change every database user password and remove users, permissions and allowed addresses they do not recognise.

## What happened

Every fact here is from the incident's JSON copy, read on 2026-12-19. It held seven updates. Times are UTC.

| Update | What it says |
|---|---|
| 2026-12-18 10:51 | An unauthorized party "gained access to part of the ScyllaDB Cloud control plane and read credentials that we store to operate customer clusters". |
| 2026-12-18 14:15 | The party "used credentials they should not have had to access part of ScyllaDB's internal development and test environment and, from there, the ScyllaDB Cloud control plane". ScyllaDB detected the activity on 2026-12-18. |
| 2026-12-18 17:18 | Eight customer steps. The control plane was taken offline to rotate all secrets. |
| 2026-12-18 20:15 | "Our initial investigation shows that a small number of customers were affected, and we have contacted each of them directly." |
| 2026-12-19 00:44 | The backend control plane is back online. The portal stays offline. |
| 2026-12-19 03:39 | NebuSec, the outside firm ScyllaDB engaged, "found no evidence of active persistence that could compromise newly rotated credentials. Host-level analysis is ongoing." |
| 2026-12-19 10:56 | ScyllaDB revoked all personal API access tokens and reset all portal and ScyllaDB University passwords. The portal and public API are still offline. |

The 14:15 update says of the customers it is contacting: "For some of them we cannot currently rule out access to data, and we will say so specifically."

ScyllaDB says it notified the Israeli National Cyber Directorate and the FBI. It says how the attacker first obtained access is still under investigation.

The status page does not give a count of affected customers or clusters. It does not say whether any customer data was read.

## Update 2026-12-20

The JSON copy held 11 updates when read on 2026-12-20. The four new ones, in UTC:

| Update | What it says |
|---|---|
| 2026-12-19 15:55 | ScyllaDB is "rotating credentials and cloud resources across our infrastructure continuously" and will publish an FAQ. |
| 2026-12-19 22:08 | "If we have not contacted you directly about the security incident, we have found no evidence that your environment or data were compromised." |
| 2026-12-20 00:12 | The portal and API are restored. The first login must go through the "Forgot Password" link on the login page to set a new password. Cluster creation may fail for some configurations, and the Zendesk ticketing integration is still disabled. |
| 2026-12-20 00:32 | Cluster creation is available again to existing customers. Existing users can reach Zendesk through a direct link on the status page. |

The incident status is still "investigating". The page still gives no count of affected customers and no cause. The FAQ had not been linked from the status page when read.

## Update 2026-12-21

The JSON copy held 12 updates when read on 2026-12-21. The new one, dated 2026-12-20 16:34 UTC, says: "We have replaced all host keys across ScyllaDB Cloud. As an additional precaution, we are now replacing customer nodes across the platform." It adds that new account creation "remains unavailable until further notice".

The incident status is still "investigating". The update does not say whether customers need to act on the node replacement.

## Am I affected?

- You run a cluster on ScyllaDB Cloud. ScyllaDB's steps are addressed to all Cloud customers.
- You use Bring Your Own Account. The ScyllaDB role in your AWS or GCP account is in scope for the log review below.
- You have automation that uses a ScyllaDB Cloud personal API access token. ScyllaDB revoked all of them.
- You run self-managed ScyllaDB. The status page is about ScyllaDB Cloud and names no flaw in the database software.

## If you are affected

ScyllaDB's steps from the 2026-12-18 17:18 update, in its order:

1. Remove any CQL users and roles you do not recognise. ScyllaDB says users named `scylla_*` are its own and were rotated. Leave them.
2. Remove any CQL permission you did not create.
3. Remove any cloud permission you did not grant.
4. Change the password of every CQL user you own.
5. Remove from the allowed IP list any address that is not yours, in the AWS or GCP console and in the ScyllaDB Cloud console once it is available.
6. In CloudTrail or Cloud Audit Logs, in every region, review all activity of the ScyllaDB role (`ScyllaCloud` or `ScyllaCloudRole`) from 2026-12-16 00:00 UTC to 2026-12-18 10:00 UTC. Leave out calls made from ScyllaDB's own addresses.
7. Download those logs and send them to ScyllaDB through your support ticket.
8. Remove security group rules for the two addresses the status page lists, and any IAM user, role, key or policy created in that period.

The same update adds: "For AWS, you may delete any inbound rules but NOT security groups."

Now that the portal is back (2026-12-20 00:12 UTC update):

- On your first login, use the "Forgot Password" link on the login page to set a new password. The 2026-12-19 10:56 update had said an email with a link would arrive. This file follows the later update. The 10:56 update also says "ScyllaDB will never ask for your password by email or in any other way".
- Create new personal API access tokens and update the automation that used the old ones.

These steps go beyond the status page:

- Reach the portal by your own bookmark, not through a link in an email.
- Update every application, secret store and CI variable that holds a CQL password you changed.
- Treat data in an affected cluster as possibly read until ScyllaDB tells you otherwise.
- See [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md).

## Prevention

- Keep the allowed IP list of a managed database as narrow as your application needs, and alert on changes to it.
- Alert in CloudTrail or Cloud Audit Logs on actions by a vendor's cross-account role outside its normal pattern.
- See [credential hygiene](../prevention/credential-hygiene.md).

## Update 2026-12-23: incident closed, 11 customers notified of data access, attacker returned on 2026-12-19

The status JSON held 14 updates when read on 2026-12-23. The update of 2026-12-21 17:58 UTC says new account sign-up is re-enabled and "We are now closing this incident." The incident was marked resolved at 18:08 UTC.

ScyllaDB's incident page, in its "December 20 update", says the attacker opened network access "to a limited number of customer clusters. On some of those clusters, it then read data. We notified all 11 of those customers about the data breach." It says no path was opened for the vast majority of clusters, and that some customers "had the rules changed without an access".

NebuSec, the firm ScyllaDB hired, published its report on 2026-12-22. It says:

- The attack ran from 2026-12-16 to 2026-12-19 and began with a flaw in an internal build-monitoring service, which led to credentials stored in Jenkins.
- On 2026-12-18 ScyllaDB removed the stolen credentials from Jenkins. On 2026-12-19 the attacker tried to regain access. "The second wave used credentials that had been removed from Jenkins but were still valid at their issuers."
- ScyllaDB then locked the trust policies of the affected AWS roles. The last access NebuSec confirmed in the logs it reviewed was at 18:52 UTC on 2026-12-19.
- The attacker opened sessions in Bring Your Own Account customer accounts through cross-account roles.
- Findings reflect the investigation as of 14:15 UTC on 2026-12-21.

Neither page reports customer data access during the 2026-12-19 return.

NebuSec's steps for customers, which add to the steps below:

- Bring Your Own Account on AWS: review CloudTrail in every region for activity by the Scylla Cloud cross-account role between 21:11 UTC on 2026-12-16 and 07:28 UTC on 2026-12-17.
- If you configured cloud credentials or delegated roles in Scylla Cloud, rotate them and review their use since 2026-12-16.
- Check firewall rules, security groups and allow-lists for entries you did not create. The report prints the attacker's addresses in a table.

The Hacker News gives a wider review window from ScyllaDB's FAQ, 00:00 UTC on 2026-12-16 to 10:00 UTC on 2026-12-18. Use the wider one.

`status` moves to `contained` on ScyllaDB closing the incident. The password and access review steps still apply.

## Sources

- [ScyllaDB, "Scylla Cloud security incident"](https://www.scylladb.com/2026/12/19/scylla-cloud-security-incident/), with updates of 2026-12-20, 2026-12-21 and 2026-12-22, read 2026-12-23.
- [NebuSec, incident report on the ScyllaDB Cloud security incident](https://nebusec.ai/research/scylladb-security-incident/), dated 2026-12-22, read 2026-12-23 for dates, scope and customer steps.
- [The Hacker News, "Scylla Attacker Got Back In Using Stolen Credentials ScyllaDB Had Already Deleted From Jenkins"](https://thehackernews.com/2026/12/scylla-attacker-got-back-in-using.html), 2026-12-23.
- [ScyllaDB Cloud status, "Security Incident"](https://status.cloud.scylladb.com/incidents/8fs1nfq141x0), opened 2026-12-18 10:51 UTC, read as JSON on 2026-12-19 and 2026-12-20. Single source: the vendor. Every fact above except the steps marked as going beyond the page.
- [HOL, "ScyllaDB Cloud control plane breach"](https://hol.org/blog/scylladb-cloud-control-plane-breach), 2026-12-18, read through a summarizing fetch on 2026-12-19. Coverage of the status page.
- [Hacker News item 50953936](https://news.ycombinator.com/item?id=50953936), 2 points when read on 2026-12-19. Where the sweep found the incident.
- Not opened: `scylladb.com/blog` returned HTTP 429 on 2026-12-19.
