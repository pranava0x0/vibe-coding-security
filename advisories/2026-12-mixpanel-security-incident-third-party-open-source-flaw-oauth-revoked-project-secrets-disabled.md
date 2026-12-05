---
id: 2026-12-mixpanel-security-incident-third-party-open-source-flaw-oauth-revoked-project-secrets-disabled
title: "Mixpanel security incident: a subset of customers affected through a flaw in third-party open-source software; OAuth access revoked, project-secret API auth disabled"
date_disclosed: 2026-12-04
last_updated: 2026-12-05
severity: medium
status: active
ecosystems: [mixpanel, analytics, saas]
tools_affected: ["Mixpanel accounts", "integrations that call Mixpanel's export or query APIs with a project API secret", "third-party apps connected to Mixpanel through OAuth"]
tags: [breach, analytics, saas, oauth-revocation, api-secret, third-party-software, credential-rotation]
---

## TL;DR

[Mixpanel's trust center](https://trust.mixpanel.com) posted a Security Update on 2026-12-04. It says an incident affecting a subset of customers began in the week of the post through a vulnerability in third-party open-source software used by its web application. Mixpanel signed out all users, revoked OAuth access for connected apps and turned off project API secret authentication for the export and query APIs. Export and query integrations that use a project secret now need a service account. The investigation is ongoing.

## What happened

The trust center page was read through a summarizing fetch, so this section paraphrases it except for one quoted line.

Mixpanel says it patched the vulnerability, blocked the unauthorized party, signed out all users and rotated its internal credentials. It revoked OAuth access for connected third-party apps and purged cached content. It does not name the open-source software.

One change affects integrations that call the export or query APIs with a project secret: "Disabled project API secret authentication for the export/query APIs; these APIs now accept service accounts only".

Mixpanel says it contacted customers directly where it found evidence their accounts were affected. The post does not say what data, tokens or keys the unauthorized party reached.

A [Hacker News submission](https://news.ycombinator.com/item?id=50770491) of 2026-12-05 links a Reddit post and summarises it as "Customer tokens, keys, and session cookies accessed via third-party open-source vulnerability". The Reddit post was not opened. That scope is the submitter's summary, not Mixpanel's text as read here.

## Am I affected?

- You have a Mixpanel account. Every user was signed out.
- A script, pipeline or agent calls the export or query API with a project API secret. It stops working.
- A third-party app was connected to Mixpanel through OAuth. Its access was revoked.
- Mixpanel sent you a message from its security-notice address. That is the vendor's signal that your account was affected.

## If you are affected

1. Read any message from Mixpanel's security-notice address and follow its steps. As this file's suggestion, reach Mixpanel by your own bookmark, not by a link in an email.
2. As this file's suggestion, replace project API secrets in export and query integrations with a service account, and reconnect the OAuth apps you still need. Mixpanel states the changes and gives no step for them.
3. Watch for phishing that asks for credentials or payment. Mixpanel says it will not ask for your password.
4. As this file's suggestion, treat old project API secrets and service account secrets as exposed and rotate them. No Mixpanel text read for this file asks for that.

## Prevention

- Use service accounts with the narrowest role for analytics exports. See [credential hygiene](../prevention/credential-hygiene.md).
- Keep a list of the OAuth apps connected to each SaaS account, so a mass revocation is a list to work through.

## Sources

- [Mixpanel Trust Center](https://trust.mixpanel.com), Security Update dated 2026-12-04, read 2026-12-05 through a summarizing fetch, twice.
- [Hacker News item 50770491](https://news.ycombinator.com/item?id=50770491), 2026-12-05. Not opened: the Reddit post it links.
- Single source for the incident: the vendor.
