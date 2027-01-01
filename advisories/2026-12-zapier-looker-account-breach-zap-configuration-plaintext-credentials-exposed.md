---
id: 2026-12-zapier-looker-account-breach-zap-configuration-plaintext-credentials-exposed
title: "Zapier: intruder queried Zap configuration data from 2026-03-30 to 2026-07-27; treat credentials typed into Zap steps as exposed and rotate them"
date_disclosed: 2026-12-31
last_updated: 2027-01-01
severity: high
status: active
ecosystems: [zapier, saas, workflow-automation]
tools_affected: ["Zapier accounts with API keys, bearer tokens, authorization headers or passwords entered directly in Webhooks steps, Code by Zapier steps (including StoreClient) or URLs", "Paused and deleted Zaps with such values"]
tags: [breach, vendor-incident, workflow-automation, plaintext-credentials, api-keys, analytics-tool, looker, rotate-credentials, investigation-ongoing]
---

## TL;DR

[Zapier says](https://help.zapier.com/hc/en-us/articles/51564498263181-Security-Bulletin-December-31-2026-Unauthorized-access-to-internal-analytics-tool) an unauthorized party used a team member's account to query customer records and Zap configuration data in its Looker analytics tool between 2026-03-30 and 2026-07-27. Zapier says to treat credentials typed directly into Zap steps as exposed, including those in paused and deleted Zaps. Zapier reports no evidence that credentials held in App Connections were affected. Rotate and revoke every key, token or password you entered in a Webhooks step, a Code step or a URL.

## What happened

The bulletin is dated 2026-12-31 and its status line reads "Active investigation and customer remediation in progress." It does not say how the account was compromised or when Zapier found the activity.

| Data | Zapier's statement |
|---|---|
| Credentials entered directly in Zap steps | "you should treat any credentials entered directly into Zap steps as exposed" |
| Paused and deleted Zaps | "Configuration data from paused and deleted Zaps was included in the queried dataset" |
| App Connections, API by Zapier, private apps | "we have no evidence that credentials stored through Zapier's standard App Connections ... were affected" |
| Zap execution data | "no evidence that customer records or payloads processed during Zap execution were accessed" |
| Customer accounts | no evidence that the actor "logged directly into individual customer Zapier accounts" |
| Account records | "unauthorized queries involving customer names, email addresses, hashed passwords (not readable passwords), and a subset of customer support ticket content" |

Zapier says it suspended the account's access, revoked its sessions, and now enforces SSO and multi-factor authentication on its internal analytics tools. It is notifying organizations where it identified credentials that may have been entered directly into Zap steps. It gives no count of affected customers.

Zapier released a credential cleanup tool inside the product. The bulletin warns that "A clean scan doesn't prove there are no keys". The tool can miss a key in a web address or an unusual header, and it does not check deleted Zaps or older versions.

[The Hacker News](https://thehackernews.com/2027/01/zapier-breach-exposes-customer-records.html) covered the bulletin on 2027-01-01 and adds nothing the bulletin lacks.

## Am I affected?

- You have, or had, a Zap with a secret typed into a Webhooks step, a Code by Zapier step, a `StoreClient` call, a URL or another step field.
- A Zap you paused or deleted counts.
- A provider key for an LLM or a database pasted into a header field is in this category.

## If you are affected

1. Open the credential cleanup tool from your Zapier account and review the steps it flags. Reach it from the product, not from a link in an email.
2. Rotate each credential with the service that issued it, update the workflow, then revoke the old credential. Zapier says pausing or deleting a Zap is not enough.
3. Include secrets from deleted Zaps and old versions, which the tool does not check.
4. Review each service's logs for calls you did not make since 2026-03-30.
5. Enable two-factor authentication on the Zapier account, and change the password if you reused it elsewhere.

## Prevention

- Store secrets in App Connections, API by Zapier or a private app, as the bulletin advises. Do the same on any automation platform: use its credential store, never a step field.
- See [credential hygiene](../prevention/credential-hygiene.md) and [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md).

## Sources

- [Zapier, Security Bulletin December 31, 2026](https://help.zapier.com/hc/en-us/articles/51564498263181-Security-Bulletin-December-31-2026-Unauthorized-access-to-internal-analytics-tool), updated 2026-12-31 22:21, read 2027-01-01. Single source: the vendor
- [The Hacker News, 2027-01-01](https://thehackernews.com/2027/01/zapier-breach-exposes-customer-records.html)
- [Hacker News item 51140295](https://news.ycombinator.com/item?id=51140295), 11 points when read
- Related: [the May 2026 Zapier exploit chain](2026-05-zapier-zapocalypse-exploit-chain.md), a separate matter
