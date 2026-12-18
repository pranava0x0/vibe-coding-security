---
id: 2026-12-hashicorp-ci-bot-accounts-secrets-taken-12-repositories-release-signing-credentials-pin-versions
title: "HashiCorp ends its HCP Terraform data review on 2026-12-17 (HCSEC-2026-64): no evidence of customer data access through a platform compromise; service restored 2026-12-15"
date_disclosed: 2026-12-07
last_updated: 2026-12-18
severity: high
status: contained
ecosystems: [terraform, vault, packer, consul, github-actions]
tools_affected: ["HCP Terraform (hosted service, formerly Terraform Cloud)", "Terraform providers for AWS, Google, Azure and HCP", "Vault", "Packer", "Consul", "install instructions on developer.hashicorp.com", "coding agents and CI jobs that run `terraform init -upgrade` or pull `latest` images"]
tags: [supply-chain, ci-cd, github-actions, signing-keys, vendor-breach, vendor-bulletin, hcp-terraform, saas-breach]
---

## TL;DR

[HashiCorp bulletin HCSEC-2026-64](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844) says in its 2026-12-17 entry: "Our investigation into HCP Terraform customer data access is now complete." It found "no evidence that customer data within the HCP Terraform platform was accessed through a compromise of the platform or its cryptographic systems". It says customer API tokens in a small subset of organizations "were used within the scope of their existing permissions", and that it notified those customers. Service was restored on 2026-12-15 with auto-apply off. If HashiCorp notified you, revoke the affected tokens and review your audit trail. For Standard and Premium Tier customers it reaches back to 2026-11-26 until 2026-12-28.

## What happened

The summary of this incident on 2026-12-16 read:

> [HashiCorp bulletin HCSEC-2026-64](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844) says in its 2026-12-15 entry: "We have fully restored service of HCP Terraform and customers can resume operations." HashiCorp turned off auto-apply on all runs and workspaces, and each customer re-enables it. The entry says the signing-key investigation "is complete and did not identify evidence that the keys were compromised or exfiltrated", and that published releases "have been verified as authentic". The 2026-12-11 entry said a small subset of customers were impacted and notified, and no entry says what data was accessed. HCP Terraform customers should review their audit trails before re-enabling auto-apply.

Both firms date the activity to 2026-12-05. SafeDep puts it between 13:59 and 19:54 UTC and says none of the pushed code was merged.

| Fact | Aikido, 2026-12-07 | SafeDep, 2026-12-07 |
|---|---|---|
| Accounts | `hc-github-team-secure-vault-core` and `hashibot-web` | the same two, described as Vault release automation and docs repository sync |
| Repositories pushed to | 12 | 12 |
| Repositories where credentials left CI | "at least six": Vault, Packer, dev-portal and the AWS, Google and Azure providers. The HCP provider "very likely" too | run logs show secrets leaving four repositories, and release and signing credentials written to downloadable artifacts in a fifth |
| Default branches, releases | no malicious code found on a default branch, a release branch, a release or a production deploy of the developer site "at the time of writing" | "No default branch changed" |

The two counts differ and this file does not reconcile them.

Aikido says the credentials "appear to include" HashiCorp's release keys, credentials for its Signore signing service, an Artifactory token, a Terraform Registry sync token, several GitHub tokens and a Vercel token for the developer site. It says none has been used to publish anything it can see. SafeDep says only HashiCorp's internal logs can show whether anyone used the signing credentials afterwards.

Neither post says how the two accounts were taken over. Neither links the event to another campaign.

HashiCorp's [security bulletin category](https://discuss.hashicorp.com/c/security/52) showed HCSEC-2026-63, dated 2026-12-02, as its newest topic when first read on 2026-12-07. The bulletin for this event was posted at 18:51 UTC that day and is in the update below.

## Am I affected?

- You are in scope for the 2026-12-09 and 2026-12-11 updates if your organization uses HCP Terraform, the hosted service. HashiCorp says it notified impacted customers directly. It has not said what was accessed.
- You are in scope if you install Vault, Consul, Packer, or the AWS, Google, Azure or HCP Terraform providers, or follow install commands on developer.hashicorp.com.
- Versions you already run are not reported as changed. Aikido says the checksums in an existing `.terraform.lock.hcl` still protect the versions recorded there.
- The exposure Aikido describes is a future release. It says a valid signature on a new release "is not enough on its own" because signing credentials were among those taken.

## If you are affected

As of the 2026-12-15 entry, HashiCorp says releases were verified as authentic and the signing-key review is complete. See the 2026-12-16 update below for the current steps. HashiCorp's four precautions are in the 2026-12-08 update. Aikido's steps from 2026-12-07, written before that entry:

1. Pin exact versions of the affected providers, and of Vault and Consul, and commit `.terraform.lock.hcl`.
2. Hold automatic upgrades for these projects. Aikido names Dependabot, Renovate, `terraform init -upgrade` and image tags such as `latest`.
3. Before adopting a new release, check that it appears in HashiCorp's normal release channels with a matching tag, changelog and announcement.
4. Treat a release published at an unusual time, by an unusual account, or without a matching tag and changelog as suspect.
5. Check published checksums before installing, and use only packages published before 2026-12-05.
6. Do not copy install commands or download links from the developer site without checking them against another source.


## Prevention

- SafeDep's controls for maintainers: keep release secrets in environments with deployment-branch rules, require approval for workflow runs triggered by bot accounts, and give bots short-lived tokens with the least access they need.
- See [CI/CD hardening](../prevention/ci-cd-hardening.md) and [supply-chain attack surface](../prevention/supply-chain-attack-surface.md).

## Update 2026-12-08: HashiCorp bulletin HCSEC-2026-64

HashiCorp posted [HCSEC-2026-64](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844) on 2026-12-07 at 18:51 UTC. The topic held one post when read on 2026-12-08.

| Point | HashiCorp's bulletin |
|---|---|
| Detection | "On December 5, 2026, HashiCorp identified potentially malicious activity involving our continuous integration (CI) systems." |
| Scope under investigation | "potential unauthorized access to credentials used in our software build, signing, and distribution processes, as well as any potential impact on published software releases" |
| Releases | "we have not identified evidence that published community or enterprise releases of HashiCorp products have been compromised" |
| Vendor action | restrictions on new software releases while it completes validation and credential remediation |

The bulletin's recommended precautions:

1. Review activity logs for suspicious or unauthorized activity, including activity tied to the indicators the bulletin lists.
2. Pin Terraform dependencies with dependency lock files.
3. Use official distribution channels for Terraform providers, including the Terraform Registry.
4. Temporarily avoid automated upgrades of Terraform, providers and other HashiCorp software while it rotates potentially affected signing credentials.

The bulletin lists three addresses and two domains as indicators. This file does not reproduce them. Take them from the bulletin.

The bulletin does not say which credentials left, whether any was used, or how the accounts were taken over. It does not say the signing credentials have been rotated.

[SecurityWeek](https://www.securityweek.com/hashicorp-restricts-software-releases-following-cyberattack/) and [The Hacker News](https://thehackernews.com/2026/12/hashicorp-urges-users-to-pause.html) add findings from a third firm, StepSecurity, whose post was not opened for this file. Per The Hacker News, StepSecurity checked 30 HashiCorp GitHub Actions repositories and found no tag pushes, tag moves or new releases. Per SecurityWeek, StepSecurity had observed no new release from the affected projects as of 2026-12-08. The Hacker News also reports that one attack wave referenced a branch in the private `vault-enterprise` repository, that the run failed instantly, and that public records cannot show whether anything was pushed there.

The Hacker News writes that every credential in the researchers' lists belongs to HashiCorp's own CI environment and that nothing in the public findings involves secrets customers keep in their own Vault servers.

The status stays `active`. The vendor's investigation is open and no source says the signing credentials are rotated.

## Update 2026-12-09: bulletin revised with four findings

HashiCorp edited the bulletin on 2026-12-08 at 21:49 UTC. Its title now ends "(Updated: December 8, 2026)". The topic still held one post when read on 2026-12-09. The 2026-12-07 text stays on the page below the update.

| Area | HashiCorp's finding, 2026-12-08 |
|---|---|
| Signing key | The investigation into exposure of the Signore1 signing key "is complete and did not identify evidence that the key was compromised or exfiltrated". |
| Release signing | A review of recorded release-signing activity "from December 4 through December 8, 2026, identified no unauthorized successful release-signing activity". |
| Repositories | The review of identified commits and merges on main and release branches, with workflow logs, "did not identify evidence that published releases were compromised". |
| Vault | Integrity verification of the Vault Enterprise and Vault Community Edition binaries "included in our review" found "no integrity issues". |

The bulletin limits these findings to "the specific systems, credentials, and software artifacts examined". It says work continues on other releases, "prioritizing HashiCorp-maintained Terraform providers and Vault credential engines". It also says: "The completion of the specific forensic assessments described above does not constitute completion of the overall incident investigation."

The 2026-12-08 text describes the event as "malicious activity" where the 2026-12-07 text said "potentially malicious activity". The update repeats the four precautions and says the 2026-12-07 guidance "remains applicable". The update does not repeat the sentence about restrictions on new releases, and does not say credentials have been rotated.

The status stays `active` on the vendor's sentence that the investigation is not complete.

## Update 2026-12-10: unauthorized access to HCP Terraform, service suspended

HashiCorp edited the bulletin on 2026-12-09. Its title now ends "(Updated: December 9, 2026)", and the topic JSON showed post version 6, edited at 18:04 UTC, when read on 2026-12-10. The new entry is dated "December 9, 2026 (16:13 UTC)". HashiCorp's [status page](https://status.hashicorp.com/incidents/01M9DS6RZCX399J3JDHHHVJ65W) carries the opening paragraphs, without the verification list.

What the entry says. It introduces the four verification points with "Based on our investigation to date":

- "HashiCorp has identified unauthorized access within the HCP Terraform environment (previously known as Terraform Cloud, Terraform SaaS)."
- Steps were taken to contain the activity, "including suspending HCP Terraform services". The entry gives no date for resumption.
- "Vault Self Hosted and Terraform Self Hosted customers are not impacted."
- Releases for Vault, Terraform, Packer, Boundary, Consul and Nomad on releases.hashicorp.com and IBM Passport Advantage "have been verified as authentic".
- HashiCorp-maintained Terraform providers on the Terraform Registry and Vault plugins "have been verified for release integrity, including Terraform providers for AWS, Azure, and GCP".
- Third-party, community and partner providers "do not participate in our CI or signing processes and are considered out-of-scope".
- "We will notify any clients if we determine any impact to a client or client data."

The entry does not say what was accessed in HCP Terraform, when the access began, or whether it is linked to the CI activity of 2026-12-05. It does not repeat or withdraw the four precautions of 2026-12-07.

For HCP Terraform users, the bulletin asks for nothing. As a caution beyond the bulletin, list the cloud credentials, API tokens and variable sets your workspaces store. List the VCS and agent tokens connected to the organization too. You can then rotate them quickly if HashiCorp notifies you. Plans and applies that depend on HCP Terraform will not run while the service is suspended.

The status stays `active`. HashiCorp says an investigation is underway.

## Update 2026-12-15: restoration announced, customers re-enable their own tenant

The bulletin's 2026-12-14 entry, posted at 19:31 UTC, reads: "We expect return to service will be achieved by 8pm Eastern/5pm Pacific on Monday December 14, 2026." It adds that HashiCorp is "implementing a feature that will require customers to re-enable operations for their tenant, and allow customers to resume operations at their discretion and control."

The [status page incident](https://status.hashicorp.com/incidents/01M9DS6RZCX399J3JDHHHVJ65W) carried the same text at 19:38 UTC and still showed the state "investigating" when read at 00:24 UTC on 2026-12-15, before the expected return. No source read says the service is back. The entry adds nothing on what was accessed or on the customers notified.

[Aikido's readiness post](https://www.aikido.dev/blog/hcp-terraform-unauthorized-access), dated 2026-12-09 and updated 2026-12-10, gives the steps The Hacker News relayed. Before re-enabling a tenant, as this file's caution:

1. List the credentials in workspace variables and variable sets, and look for secrets in Terraform state, per Aikido.
2. Review cloud audit logs (CloudTrail, Azure Activity Log, Google Cloud Audit Logs) for actions with Terraform credentials that do not match your own runs, per Aikido.
3. If you received HashiCorp's notice, rotate those credentials before resuming runs.

The status stays `active`. HashiCorp says its investigation is ongoing.

## Update 2026-12-12: a small subset of HCP Terraform customers impacted

The bulletin's 2026-12-11 entry, posted at 18:25 UTC, reads: "A small subset of customers have been impacted, and we have notified those customers directly. HCP Terraform services continue to be suspended while we conduct ongoing security hardening activities in preparation for service restoration." It says the investigation is ongoing.

The entry gives no count, no data types and no start date for the access. It does not say whether the HCP Terraform access is linked to the CI activity of 2026-12-05. The 2026-12-09 entry's statements on self-managed products and verified releases stay in the bulletin unchanged.

[The Hacker News](https://thehackernews.com/2026/12/hashicorp-confirms-hcp-terraform-breach.html) reported on 2026-12-12 that HashiCorp's incident page still listed a full outage with no return date, and that it lists HCP Waypoint as part of the outage. The article says the bulletin "reports unauthorized access only within the HCP Terraform environment".

For HCP Terraform customers:

1. Check whether your organization received HashiCorp's notice. That is the vendor's stated channel.
2. The Hacker News relays readiness steps from Aikido. List the credentials in workspace variables and variable sets, and look for secrets in Terraform state. Note which user, team, organization and agent tokens are in use. Review cloud audit logs for actions that do not match your own runs. Aikido's post was not opened.
3. If you were notified, rotate those credentials. See [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md).

HashiCorp says its investigation is ongoing, and the status stays `active`.

## Update 2026-12-18: customer data review complete

The bulletin's entry dated "December 17, 2026 (20:22 UTC)", read as JSON on 2026-12-18 (post edited 2026-12-17 20:40 UTC), closes the review of HCP Terraform customer data.

| Question | The 2026-12-17 entry |
|---|---|
| Was customer data accessed? | "We have found no evidence that customer data within the HCP Terraform platform was accessed through a compromise of the platform or its cryptographic systems." |
| How many attack paths? | "two attack paths occurring during overlapping time periods": the CI activity detected on 2026-12-05, and "potential malicious use of customer API tokens within a small subset of HCP Terraform customer organizations" |
| What happened with those tokens? | HashiCorp concluded they "were used within the scope of their existing permissions on the HCP Terraform platform". It notified those customers "so they could perform their own investigations". |
| Could the platform have leaked tokens? | The entry says HCP Terraform "does not store customer API tokens" and keeps one-way HMAC-SHA512 hashes. |
| Why was the service suspended? | HashiCorp "initially could not rule out a connection" between the CI activity and the token use. |
| Audit logs | Retention for Standard and Premium Tier customers now includes "records dating back to November 26, 2026". |

The entry does not say how the customer API tokens were obtained, and it does not say the two paths are linked.

Steps for HCP Terraform customers:

1. If HashiCorp notified you, revoke the affected API tokens and review what they did. The entry says the use stayed inside each token's own permissions, so the review is of your own workspaces, runs, state and variables.
2. As this file's suggestion, rotate HCP Terraform user, team and organization tokens that are stored in CI systems or on developer machines, whether or not you were notified.
3. The 2026-12-15 steps for re-enabling auto-apply still apply.

## Update 2026-12-16: service restored, auto-apply off, signing-key review complete

The bulletin's entry dated "December 15, 2026 (05:33 UTC)", read as JSON on 2026-12-16 (post edited 2026-12-15 06:00 UTC), says the service is restored. The [status incident for the restoration](https://status.hashicorp.com/incidents/01M9W3KK98B4ENHPNQQ8FFCM7A) showed the state "monitoring" when read on 2026-12-16, and the original incident showed "resolved".

Customer actions the entry gives:

1. Auto-apply is off on all runs and workspaces. Log in to HCP Terraform and re-enable it at your discretion.
2. Audit log retention for Standard and Premium tier customers was extended back to and including 2026-11-26. The extension expires on 2026-12-28, when the 14-day period resumes. The audit trails are available through the Audit trails API.

What HashiCorp says it did:

- Rotated, within the HCP Terraform environment, "all cloud access credentials; internal service-to-service credentials; source control related credentials; and internal cryptography keys".
- "Rebuilt the hosting infrastructure and deployment infrastructure for HCP Terraform."
- "We have removed all bots from the HashiCorp GitHub organization."

What it says it verified:

- Signing keys: the investigation "is complete and did not identify evidence that the keys were compromised or exfiltrated".
- Release signing: a review of recorded activity from 2026-12-04 through 2026-12-12 "identified no unauthorized successful release-signing activity".
- Repositories: "there was no evidence that any published release was compromised".
- Releases of Vault, Terraform, Packer, Boundary, Consul, Nomad, Vagrant, Terraform providers, container images and distribution packages "have been verified as authentic". Third-party, community and partner providers are out of scope.
- It assessed 16 official release channels and "did not identify evidence of any tampering".

The entry does not say what data of the impacted customers was accessed, and it does not say the investigation is closed. Pull the extended audit trail before 2026-12-28 and review it before you re-enable auto-apply. HashiCorp does not give this order. If you received HashiCorp's notice, rotate the credentials your workspaces hold. The Aikido steps in the 2026-12-15 update still apply to that review.

## Sources

- [HashiCorp HCSEC-2026-64](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844), re-read as JSON on 2026-12-18: post edited 2026-12-17 20:40 UTC, entry dated "December 17, 2026 (20:22 UTC)".
- [HashiCorp HCSEC-2026-64](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844), re-read as JSON on 2026-12-16: the JSON reports post version 2, edited 2026-12-15 06:00 UTC, title "Updated: December 15, 2026".
- [HashiCorp status API](https://status.hashicorp.com/api/v2/incidents.json), read 2026-12-16, for both HCP Terraform incidents.
- [HashiCorp HCSEC-2026-64](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844), re-read as JSON on 2026-12-15: post edited 2026-12-14 20:09 UTC, entry "December 14, 2026 (19:31 UTC)".
- [HashiCorp status page incident](https://status.hashicorp.com/incidents/01M9DS6RZCX399J3JDHHHVJ65W), read through its JSON API on 2026-12-15.
- [Aikido: HCP Terraform unauthorized access](https://www.aikido.dev/blog/hcp-terraform-unauthorized-access), read 2026-12-15. Readiness steps.
- [HashiCorp HCSEC-2026-64](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844), re-read as JSON on 2026-12-12: post version 8, edited 2026-12-11 18:27 UTC, title "Updated: December 11, 2026".
- [The Hacker News: HashiCorp Confirms HCP Terraform Breach Impacted Customers as Service Remains Offline](https://thehackernews.com/2026/12/hashicorp-confirms-hcp-terraform-breach.html), 2026-12-12.
- [HashiCorp HCSEC-2026-64](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844), re-read as raw text and JSON on 2026-12-10: post version 6, edited 2026-12-09 18:04 UTC.
- [HashiCorp status page incident](https://status.hashicorp.com/incidents/01M9DS6RZCX399J3JDHHHVJ65W), read 2026-12-10.
- [HashiCorp HCSEC-2026-64](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844), re-read as JSON on 2026-12-09: post version 3, edited 2026-12-08 21:49 UTC.
- [Aikido: Stolen HashiCorp release keys put Terraform and Vault users at risk](https://www.aikido.dev/blog/stolen-hashicorp-release-keys-users-at-risk), 2026-12-07. Accounts, repositories, credential list and user steps.
- [SafeDep: Two HashiCorp Bots Pushed Secret-Stealing Code to 12 Repositories](https://safedep.io/blog/hashicorp-ci-bot-secret-theft), 2026-12-07. Times, counts and maintainer controls. It credits Aikido with the first report and bases its counts on run logs.
- [HashiCorp HCSEC-2026-64](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844), 2026-12-07, read as JSON on 2026-12-08.
- [HashiCorp security bulletins](https://discuss.hashicorp.com/c/security/52), read 2026-12-07 before the bulletin was posted, and again on 2026-12-08.
- [SecurityWeek: HashiCorp Restricts Software Releases Following Cyberattack](https://www.securityweek.com/hashicorp-restricts-software-releases-following-cyberattack/), 2026-12-08.
- [The Hacker News: HashiCorp Urges Users to Pause Automated Terraform and Vault Upgrades After CI Attack](https://thehackernews.com/2026/12/hashicorp-urges-users-to-pause.html), 2026-12-08.
- [Hacker News item 50807594](https://news.ycombinator.com/item?id=50807594), 2026-12-08, 422 points when first read.
- Not opened: the StepSecurity post.
- [Hacker News item 50793412](https://news.ycombinator.com/item?id=50793412), 2026-12-07, 9 points.
- `status.hashicorp.com/history.json` returned 404. The HashiCorp blog was not opened.
