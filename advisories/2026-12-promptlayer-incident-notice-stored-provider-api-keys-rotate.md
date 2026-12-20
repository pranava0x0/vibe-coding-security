---
id: 2026-12-promptlayer-incident-notice-stored-provider-api-keys-rotate
title: "PromptLayer incident notice relayed on Hacker News: treat provider API keys stored in PromptLayer as potentially exposed and rotate them"
date_disclosed: 2026-12-20
last_updated: 2026-12-20
severity: high
status: unconfirmed
ecosystems: [promptlayer, openai, anthropic, llm-observability]
tools_affected: ["PromptLayer accounts that stored OpenAI, Anthropic or other provider API keys"]
tags: [vendor-breach, prompt-management, stored-credentials, provider-api-keys, credential-rotation, relayed-notice, no-public-vendor-page]
---

## TL;DR

A PromptLayer customer posted on [Hacker News](https://news.ycombinator.com/item?id=50975620) on 2026-12-20 an incident email they say PromptLayer sent them. The email says to treat any third-party API key stored or configured in PromptLayer as potentially exposed and to rotate it at the provider. The poster says OpenAI had flagged suspicious activity on a key they once used with PromptLayer. No PromptLayer page carrying the notice was found on 2026-12-20, so this file is `unconfirmed`.

## What happened

Every fact here is from Hacker News item 50975620, read through the Algolia items API on 2026-12-20.

The poster, `jhogervorst`, says OpenAI emailed them the day before the post about suspicious activity on one API key. They say the key was one they had used with PromptLayer. They say PromptLayer's email arrived a couple of hours later.

The notice as the poster relays it:

> We identified a security incident affecting PromptLayer and are investigating its scope. If you stored or configured any third-party API keys in PromptLayer, treat them as potentially exposed and rotate them immediately. This includes keys from OpenAI, Anthropic, and any other provider or service you connected to PromptLayer.

The relayed notice also says: "We’ll temporarily restrict access to the PromptLayer platform while we investigate and take steps to contain the incident."

A second commenter, `exdeusmachina`, wrote "Same situation here."

The relayed notice does not say how keys were exposed, when, or how many customers are affected. It does not mention prompts, logs or other stored data.

What PromptLayer's own pages showed on 2026-12-20:

| Page | Read | What it showed |
|---|---|---|
| `status.promptlayer.com` | 15:08 UTC | "Some services are down". The JSON copy marks Get Prompts, Log Prompts and Run Agents as down on 2026-12-19 and 2026-12-20, with no status report text. |
| `promptlayer.com` | same day | No incident notice |
| `blog.promptlayer.com` | same day | No incident post |

## Am I affected?

- You have, or had, a PromptLayer account with a provider API key stored or configured in it. The poster's key was one used "in the past".
- You received the email. The relayed text asks for no login and no link click.

## If you are affected

The steps in the relayed notice:

1. Rotate the keys directly with each provider now. Create replacements, update the applications that need them, and revoke the old keys. If you see signs of unauthorized use, revoke the affected keys immediately. Wait for PromptLayer's guidance before adding replacement keys to PromptLayer.
2. Review provider usage and billing for unfamiliar requests, spikes in usage or unexpected charges.
3. Contact each provider's support through its official channel. Never put an API key in an email or a support ticket.

These steps go beyond the notice:

- Rotate old keys too, including ones you stopped using with PromptLayer and never revoked.
- Set a spending limit on each provider project.
- Reach PromptLayer by your own bookmark, not through a link in an email.

See [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md).

## Prevention

- Give each third-party service its own provider key, in its own provider project, with a spending limit.
- Revoke a provider key when you stop using the service that held it.
- See [credential hygiene](../prevention/credential-hygiene.md).

## Sources

- [Hacker News item 50975620, "PromptLayer AI provider API keys exposed and abused"](https://news.ycombinator.com/item?id=50975620), posted 2026-12-20 11:11 UTC, 1 point when read on 2026-12-20. Single source: a customer relaying the vendor's email. The email itself was not opened.
- [PromptLayer status](https://status.promptlayer.com/), read 2026-12-20 15:08 UTC, with its JSON copy at `status.promptlayer.com/index.json`.
- `promptlayer.com` and `blog.promptlayer.com`, read 2026-12-20. Neither showed a notice.
- X, Bluesky and Reddit were not covered.
