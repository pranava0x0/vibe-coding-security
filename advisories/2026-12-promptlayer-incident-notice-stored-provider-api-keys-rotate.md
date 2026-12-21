---
id: 2026-12-promptlayer-incident-notice-stored-provider-api-keys-rotate
title: "PromptLayer takes its dashboard and API offline over a security incident: revoke every provider API key ever stored there"
date_disclosed: 2026-12-20
last_updated: 2026-12-21
severity: critical
status: active
ecosystems: [promptlayer, openai, anthropic, google-gemini, llm-observability]
tools_affected: ["PromptLayer accounts that stored OpenAI, Anthropic, Google Gemini or other provider API keys", "applications that fetch prompts from PromptLayer or send it logs"]
tags: [vendor-breach, prompt-management, stored-credentials, provider-api-keys, credential-rotation, service-offline, unauthorized-charges]
---

## TL;DR

[PromptLayer's home page](https://www.promptlayer.com/), read on 2026-12-21, is a security notice titled "PromptLayer is offline". It says the dashboard and API are offline "while we investigate a security incident". It tells customers to sign in to each provider and "revoke every API key you've ever stored in PromptLayer". The page has steps for reporting unauthorized charges to OpenAI, Anthropic and Google. It does not say how keys were exposed, when, or how many customers are affected.

## What happened

### The vendor page, read 2026-12-21 at about 15:10 UTC

`promptlayer.com` serves one page, headed "Security update" and "PromptLayer is offline". It carries no date.

- "We've taken the dashboard and API offline while we investigate a security incident. Applications that fetch prompts from PromptLayer or send us logs can't do so during this time."
- "Sign in directly to each provider and revoke every API key you've ever stored in PromptLayer. Replace those keys in your applications and check your usage and billing for unexpected charges."
- Under "Report unauthorized charges": "We can only help with a refund after you've opened a support ticket with the affected provider."
- It offers one form for an export or permanent deletion of your data.
- "Never share API keys, passwords or other credentials in a reply, form or screenshot."

The page does not mention prompts, logs or other stored data as exposed. It gives no cause, no dates and no count.

The Hacker News commenter `exdeusmachina` wrote at 23:26 UTC on 2026-12-20 that the site had been "completely replaced with an incident page". The status page's JSON copy showed `aggregate_state` "downtime" and no status report when read on 2026-12-21.

### The relayed email, 2026-12-20

On 2026-12-20 a customer posted on [Hacker News](https://news.ycombinator.com/item?id=50975620) an email they say PromptLayer sent them. The poster, `jhogervorst`, says OpenAI had emailed them the day before about suspicious activity on a key they had once used with PromptLayer. The poster wrote that PromptLayer did not seem to have published the notice online yet.

The notice as the poster relays it:

> We identified a security incident affecting PromptLayer and are investigating its scope. If you stored or configured any third-party API keys in PromptLayer, treat them as potentially exposed and rotate them immediately. This includes keys from OpenAI, Anthropic, and any other provider or service you connected to PromptLayer.

The commenter `exdeusmachina` wrote "Same situation here." at 14:34 UTC.

The email said "potentially exposed". The page says to revoke every key and describes a refund process for unauthorized charges.

## Am I affected?

- You have, or had, a PromptLayer account with a provider API key stored or configured in it. The page says "every API key you've ever stored". The poster's key was one used "in the past".
- Your application fetches prompts from PromptLayer at run time or sends it logs. The page says those calls fail while the service is offline.

## If you are affected

PromptLayer's steps, from the page:

1. Sign in directly to each provider and revoke every API key you have ever stored in PromptLayer.
2. Replace those keys in your applications.
3. Check provider usage and billing for unexpected charges.
4. For unauthorized charges, open a support ticket with the provider first. Report the dates, amount and currency and ask for a billing review. Then submit PromptLayer's refund form, once per provider ticket.
5. Request an export or deletion of your data through PromptLayer's form if you want one.

These steps go beyond the page:

- Set a spending limit on each provider project.
- Give your application a fallback for prompts it fetches from PromptLayer, such as a copy in the repository.
- Reach PromptLayer and the providers by your own bookmarks, not through a link in an email.

See [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md).

## Prevention

- Give each third-party service its own provider key, in its own provider project, with a spending limit.
- Revoke a provider key when you stop using the service that held it.
- Do not make a production request path depend on fetching a prompt from a third party at run time.
- See [credential hygiene](../prevention/credential-hygiene.md).

## Sources

- [PromptLayer, "PromptLayer is offline"](https://www.promptlayer.com/), undated, read 2026-12-21 at about 15:10 UTC. Single source: the vendor.
- [Hacker News item 50975620, "PromptLayer AI provider API keys exposed and abused"](https://news.ycombinator.com/item?id=50975620), posted 2026-12-20 11:11 UTC, read through the Algolia items API on 2026-12-20 and 2026-12-21. A customer relaying the vendor's email. The email itself was not opened.
- [Hacker News item 50983806](https://news.ycombinator.com/item?id=50983806), 2026-12-21 00:59 UTC, which links the vendor page.
- [PromptLayer status](https://status.promptlayer.com/), JSON copy at `status.promptlayer.com/index.json`, read 2026-12-20 15:08 UTC and 2026-12-21.
- One web search on 2026-12-21 found no outlet coverage. X, Bluesky and Reddit were not covered.
