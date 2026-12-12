---
id: 2026-12-letta-cloud-byok-llm-provider-keys-may-have-been-accessed-replace-stored-keys
title: "Letta Cloud: encrypted BYOK LLM provider keys may have been accessed, per a vendor notice dated 2026-12-09; replace stored keys"
date_disclosed: 2026-12-09
last_updated: 2026-12-12
severity: high
status: unconfirmed
ecosystems: [letta, agent-platform, saas]
tools_affected: ["Letta Cloud accounts with a Bring Your Own Key (BYOK) LLM provider configured", "secrets used or stored by agents hosted on Letta Cloud"]
tags: [vendor-breach, saas-breach, llm-api-keys, byok, agent-platform, credential-exposure, vendor-page-not-opened, no-cve]
---

## TL;DR

A Letta notice dated 2026-12-09, as quoted by [breachidents](https://breachidents.com/incidents/letta-dec-2026-cloud-byok-llm-api-keys), says an unauthorized third party "may have accessed encrypted LLM provider API keys on Letta Cloud". The quoted notice limits the incident to Letta Cloud and says Letta Code CLI and SDK users who do not use the hosted service are not affected. Letta's own post returned HTTP 403 to this sweep, so the file is `unconfirmed`. Replace every provider key stored in Letta Cloud at the provider.

## What happened

The notice text below is the vendor's wording as reproduced by breachidents, a third-party incident site, on 2026-12-10. Letta's blog post at `letta.com/blog/december-2026-security-incident` returned HTTP 403 to `curl` and to `WebFetch` on 2026-12-12, and the Wayback Machine was offline.

The quoted notice dates the detection to "This morning (December 9th, 2026)". It says Letta detected "anomalous activity on our systems that store BYOK providers", and believes "an unauthorized third party may have accessed encrypted LLM provider API keys on Letta Cloud".

It also says: "Our investigation indicates the access was limited to BYOK LLM provider keys, but we would also recommend rotating any secrets used or stored by your agent out of an abundance of caution. We have notified upstream LLM providers of the breach to proactively invalidate any affected keys."

On scope it says: "This security incident is limited to Letta Cloud, and does not affect users of Letta Code CLI or SDKs that are not using the hosted cloud service."

The quoted text does not state how the access happened, when it began, how many customers are affected, or whether the keys could be decrypted.

[Letta's status feed](https://status.letta.com/index.json) showed an aggregate state of "operational" on 2026-12-12.

## Am I affected?

- You use Letta Cloud and added your own OpenAI, Anthropic, Google or other LLM provider key to it.
- Your agents on Letta Cloud use or store other secrets. The quoted notice recommends rotating those too.
- You run Letta Code CLI or the SDKs without the hosted service. The quoted notice says you are not affected.

## If you are affected

1. Create a new key at each LLM provider, update Letta Cloud, then revoke the old key at the provider. The quoted notice says Letta asked providers to invalidate affected keys. Do the replacement yourself as well.
2. Rotate any secret your hosted agents use or store. This is the quoted notice's recommendation.
3. Check each provider's usage page for requests you did not make. This step is this file's suggestion. See [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md).
4. Confirm the notice in your Letta account or inbox, and reach Letta by your own bookmark.

## Prevention

- Give a hosted agent platform a provider key with its own spend limit, separate from the key your other systems use. See [credential hygiene](../prevention/credential-hygiene.md).

## Sources

- [breachidents: Letta Cloud, unauthorized access hits encrypted BYOK LLM provider API keys](https://breachidents.com/incidents/letta-dec-2026-cloud-byok-llm-api-keys), published 2026-12-10, read 2026-12-12. The quotations of Letta's notice are from this page. Its own analysis of Letta's CI logs and DNS is not used here.
- [Letta status feed](https://status.letta.com/index.json), read 2026-12-12.
- [Hacker News item 50851420](https://news.ycombinator.com/item?id=50851420), 1 point, 2026-12-11. The lead.
- Not opened: `letta.com/blog/december-2026-security-incident`, HTTP 403 on 2026-12-12.
