---
id: 2026-12-mixpanel-security-incident-third-party-open-source-flaw-oauth-revoked-project-secrets-disabled
title: "Mixpanel security incident: a subset of customers affected through a flaw in third-party open-source software; API secrets, service accounts and OAuth access revoked"
date_disclosed: 2026-12-04
last_updated: 2026-12-08
severity: medium
status: active
ecosystems: [mixpanel, analytics, saas]
tools_affected: ["Mixpanel accounts", "integrations that call Mixpanel's export or query APIs with a project API secret", "third-party apps connected to Mixpanel through OAuth"]
tags: [breach, analytics, saas, oauth-revocation, api-secret, third-party-software, credential-rotation]
---

## TL;DR

[Mixpanel's trust center](https://trust.mixpanel.com) posted a Security Update on 2026-12-04. It says an incident affecting a subset of customers came through a vulnerability in third-party open-source software used by its web application. [SecurityWeek](https://www.securityweek.com/mixpanel-resets-credentials-in-response-to-cyberattack/) dates the first exploitation to 2026-11-26. Mixpanel signed out all users, revoked OAuth access for connected apps and revoked all pre-incident project API secrets and service account credentials for the export and query APIs. Create new credentials and update integrations, as [its status page](https://www.mixpanelstatus.com/) asks.

## What happened

The trust center page was read through a summarizing fetch, so this section paraphrases it except for one quoted line.

Mixpanel says it patched the vulnerability, blocked the unauthorized party, signed out all users and rotated its internal credentials. It revoked OAuth access for connected third-party apps and purged cached content. It does not name the open-source software.

One change affects integrations that call the export or query APIs. When re-read on 2026-12-08 the page said: "Revoked all pre-incident project API secrets and service account credentials for the export/query APIs." It added: "Both authentication methods remain supported, but only rotated credentials will work." This file quoted a different sentence on 2026-12-05, saying project secret authentication was disabled. The page did not contain that sentence on 2026-12-08.

Mixpanel says it contacted customers directly where it found evidence their accounts were affected. The post does not say what data, tokens or keys the unauthorized party reached.

A [Hacker News submission](https://news.ycombinator.com/item?id=50770491) of 2026-12-05 links a Reddit post and summarises it as "Customer tokens, keys, and session cookies accessed via third-party open-source vulnerability". The Reddit post was not opened. That scope is the submitter's summary, not Mixpanel's text as read here.

## Am I affected?

- You have a Mixpanel account. Every user was signed out.
- A script, pipeline or agent calls the export or query API with a project API secret or a service account created before the incident. It stops working until the credential is rotated.
- A third-party app was connected to Mixpanel through OAuth. Its access was revoked.
- Mixpanel sent you a message from its security-notice address. That is the vendor's signal that your account was affected.

## If you are affected

1. Read any message from Mixpanel's security-notice address and follow its steps. As this file's suggestion, reach Mixpanel by your own bookmark, not by a link in an email.
2. Create new credentials and update your integrations. Mixpanel's status page says: "please create new credentials and update your integrations to use them". It links instructions for service accounts, OAuth tokens and resetting a project API secret. Reconnect the OAuth apps you still need.
3. Watch for phishing that asks for credentials or payment. Mixpanel says it will not ask for your password.
4. Do not expect old credentials to return. The status page says previous API secrets, tokens and service accounts "will not be restored".

## Prevention

- Use service accounts with the narrowest role for analytics exports. See [credential hygiene](../prevention/credential-hygiene.md).
- Keep a list of the OAuth apps connected to each SaaS account, so a mass revocation is a list to work through.

## Update 2026-12-08: SecurityWeek prints the dates

[SecurityWeek](https://www.securityweek.com/mixpanel-resets-credentials-in-response-to-cyberattack/) reported on 2026-12-07, from Mixpanel's updates, a timeline this file did not have:

| Date | Event, per SecurityWeek's account of Mixpanel's updates |
|---|---|
| 2026-11-26 | A threat actor started exploiting a media upload endpoint. |
| 2026-11-30 | Mixpanel identified the activity and blocked the attacker's address. |
| 2026-12-01 | Mixpanel fixed the flaw and brought in outside investigators. It has seen no related unauthorized activity since. |
| 2026-12-04 | Authentication issues from the credential reset were resolved, and email notifications began. |
| 2026-12-05 | Mixpanel noted that only a subset of customers was impacted. |

SecurityWeek quotes Mixpanel's status page: "Previous API secrets, GDPR tokens/OAuth tokens, and service accounts will not be restored. Requests that use the old credentials will continue to fail".

The status page's 2026-12-02 update says access with API secrets "has been restored for rotated secrets".

SecurityWeek writes that Mixpanel has not shared the number of impacted customers and "did not say if any customer data was compromised". The outlet asked Mixpanel and printed no reply. The status stays `active` and the severity `medium`.

## Sources

- [SecurityWeek: Mixpanel Resets Credentials in Response to Cyberattack](https://www.securityweek.com/mixpanel-resets-credentials-in-response-to-cyberattack/), 2026-12-07. The dates in the 2026-12-08 update.
- [Mixpanel Trust Center](https://trust.mixpanel.com), Security Update dated 2026-12-04, read through a summarizing fetch on 2026-12-05 and again on 2026-12-08.
- [Mixpanel status page](https://www.mixpanelstatus.com/), incident "Authentication issues affecting query/export endpoints", 2026-12-01 to 2026-12-04, read as JSON on 2026-12-08.
- [Hacker News item 50770491](https://news.ycombinator.com/item?id=50770491), 2026-12-05. Not opened: the Reddit post it links.
- Single source for the incident: the vendor.
