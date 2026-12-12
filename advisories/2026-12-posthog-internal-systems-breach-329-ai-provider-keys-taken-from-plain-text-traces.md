---
id: 2026-12-posthog-internal-systems-breach-329-ai-provider-keys-taken-from-plain-text-traces
title: "PostHog breach, 2026-12-06 to 2026-12-08: 329 AI provider keys taken from plain-text data such as LLM traces; replace keys named in PostHog's email"
date_disclosed: 2026-12-11
last_updated: 2026-12-12
severity: high
status: contained
ecosystems: [posthog, saas, llm-observability, mcp]
tools_affected: ["PostHog Cloud, US and EU", "PostHog AI and AI Observability (LLM traces, AI chats)", "PostHog SQL queries and the setup wizard", "AI provider keys saved in AI Observability settings", "PostHog connected app tokens and personal API keys"]
tags: [vendor-breach, saas-breach, llm-api-keys, llm-observability, traces, mcp-server, sql-injection, credential-exposure, no-cve]
---

## TL;DR

[PostHog's post of 2026-12-11](https://posthog.com/blog/posthog-attack-dec-2026) says an attacker was inside its internal systems from 2026-12-06 to 2026-12-08 and took 329 third-party AI provider keys. The post says the keys had been sent to PostHog in plain text, "such as LLM traces, AI chats, and SQL queries". The attacker also viewed names and email addresses for 321 customers. PostHog says it has no evidence that analytics events or session recordings were downloaded. If PostHog emailed you, follow that email, and replace any provider key you saved in AI Observability settings.

## What happened

All figures and times are PostHog's, in UTC. The post is the only source.

| When | What PostHog reports |
|---|---|
| 2026-12-06 19:35 | First successful request. The timeline row reads "Used a bug in our MCP server to send requests to our internal services." |
| 2026-12-07 | The attacker reached a deprecated internal endpoint with a SQL injection bug, ran 32 queries against the US database and gained elevated account access. |
| 2026-12-07 to 2026-12-08 | The attacker searched 14 days of query logs and PostHog's internal AI traces for secrets on a data warehouse server. |
| 2026-12-08 05:56 | Last successful signed-in request. |
| 2026-12-08 15:28 | PostHog signed everyone out in the US and the EU. |
| 2026-12-08 16:35 | PostHog revoked all connected app tokens in the US. At 20:41 it revoked 5,000 EU tokens "which may have been affected". |

What PostHog says was accessed:

- 329 AI provider keys from plain-text data. Its table lists Google 250, OpenAI 26, Anthropic 25, Groq 13, OpenRouter 12 and xAI 3.
- Names and email addresses for 321 customers.
- "Some non-critical internal secrets and settings", which it rotated.

What PostHog treats as exposed with no evidence of access:

- Login sessions and connected app tokens for US-region users, from 17:30 to 23:50 on 2026-12-07. These were revoked on 2026-12-08.
- AI provider keys saved in AI Observability settings. PostHog says they are encrypted and that it cannot revoke them.
- Secrets in plain destination fields, "such as a custom webhook header".

The post names three ways a key reached PostHog. Customers pasted keys into the setup wizard or SQL queries. Customers' own users had keys in the LLM traces that customer products sent. PostHog's AI features copied traces into its internal project.

PostHog says it worked with each provider to revoke the exposed keys. It emailed 760 people whose projects sent an exposed key, 2,365 owners and admins of organizations with saved provider keys, and the 321 customers. It says fewer than 0.5% of organizations were affected.

The post gives no CVE and names no affected version of the open-source or self-hosted product. PostHog says "We've fixed every bug we know the attacker used".

## Am I affected?

- You received an email from PostHog. The post says its security emails come only from `security@posthog.com`.
- Your organization saved an AI provider key in AI Observability settings.
- Your product sends LLM traces to PostHog, and a prompt or response in those traces could contain a key. The post says such a key "can belong to one of your users".
- Someone on your team pasted a key into PostHog AI, a SQL query or the setup wizard.

## If you are affected

1. Follow the steps in PostHog's email. Each email to the 760 lists the provider and the last 4 characters of each key.
2. Replace every provider key saved in AI Observability settings, at the provider. PostHog says "each customer must replace them".
3. Replace any secret that was put in a prompt, an event or a trace, in the service it belongs to.
4. Review your personal API keys, organization members and connected services in PostHog, and remove the ones not in use. These are PostHog's steps for every customer.
5. Check the provider's usage and billing pages for the replaced keys. This step is this file's suggestion. See [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md).

## Prevention

- Redact secrets before a trace leaves your application. PostHog says it is adding a step that removes keys and passwords from AI events before storage.
- Do not paste keys into an AI chat or a query editor. See [credential hygiene](../prevention/credential-hygiene.md).
- An earlier case of provider keys stored in traces is the [Braintrust SDK file](2026-12-braintrust-sdk-provider-credentials-recorded-in-trace-metadata-cve-2026-85273-cve-2026-85276.md).

## Sources

- [PostHog: PostHog got attacked. Here's what we're doing about it](https://posthog.com/blog/posthog-attack-dec-2026), 2026-12-11, read 2026-12-12. Single source: the vendor.
- [Hacker News item 50860362](https://news.ycombinator.com/item?id=50860362), 172 points on 2026-12-12. The lead. Comments not read.
