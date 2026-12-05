---
id: 2026-12-openhands-cloud-unauthorized-access-agent-traces-searched-for-tokens-rotate-keys
title: "OpenHands Cloud: email relayed by a user reports unauthorized access detected on 2026-12-03 and agent traces searched for tokens; rotate connected keys"
date_disclosed: 2026-12-05
last_updated: 2026-12-05
severity: high
status: unconfirmed
ecosystems: [openhands, ai-agent, cloud-agent-platform]
tools_affected: ["OpenHands Cloud accounts with connected secrets, MCP variables or LLM keys", "any credential that appeared in an OpenHands Cloud agent trace"]
tags: [breach, openhands, ai-agent, agent-traces, llm-keys, credential-rotation, relayed-notice, unconfirmed]
---

## TL;DR

A user posted on [Hacker News](https://news.ycombinator.com/item?id=50770897) an email signed by OpenHands' CEO. It says OpenHands detected unauthorized access to parts of OpenHands Cloud infrastructure on 2026-12-03, and that the attacker searched agent traces for leaked tokens. The email recommends rotating every API key or secret connected to OpenHands Cloud. No OpenHands page carrying the notice was found on 2026-12-05, so this file is unconfirmed.

## What happened

The post is dated 2026-12-05 and reproduces the email. Every quotation below is the email as the poster relayed it.

"On December 3 we detected unauthorized access to parts of OpenHands Cloud infrastructure. We took affected services offline, rotated all production credentials, patched the exploited holes in both third-party and first-party services, and have restored service as of this morning."

"The attack focused on token harvesting, and attempted to exfiltrate OpenAI, Anthropic, and other LLM keys. While we don't believe the attacker was able to access keys owned by users (which are encrypted at rest), they did mine through agent traces for leaked tokens."

The email says OpenHands notified two third-party vendors about zero-day vulnerabilities involved in the attack and patched them internally. It names neither vendor. It calls the attack automated.

The email gives no count of affected accounts, no start or end time for the access, and no date of its own.

What was checked on 2026-12-05: the blog index at `openhands.dev/blog` contained no incident text. The status hosts `status.openhands.dev` and `status.all-hands.dev` could not be reached from this session. A web search returned no coverage.

## Am I affected?

You are in scope if you have an OpenHands Cloud account. The self-hosted OpenHands package is not mentioned in the email.

Two groups of credentials matter:

- Keys you connected to OpenHands Cloud. The email lists "secrets, MCP variables, and LLM keys".
- Any token that an agent printed, read or pasted during a session. The email says the attacker searched agent traces for these.

## If you are affected

1. If you received the email, follow it: rotate the API keys and secrets connected to OpenHands Cloud.
2. If you did not receive it, sign in to OpenHands Cloud by your own bookmark and look for a notice there before acting on a forwarded copy.
3. As this file's suggestion, also rotate credentials that appeared in session output, such as a cloud key an agent read from a `.env` file or a token in a command it ran.
4. Review usage and billing at each LLM provider. The email dates the detection to 2026-12-03 and gives no start date.

See [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md) and [if your GitHub PAT leaked](../playbooks/if-your-github-pat-leaked.md).

## Prevention

- Agent traces are a second copy of every secret the agent saw. Give cloud agents short-lived, narrowly scoped credentials. See [credential hygiene](../prevention/credential-hygiene.md) and [agent sandboxing](../prevention/agent-sandboxing.md).
- Set spending limits on LLM provider keys used by hosted agents.

## Sources

- [Hacker News item 50770897](https://news.ycombinator.com/item?id=50770897), 2026-12-05, read through the Algolia items API. A text-only post that reproduces the email.
- Single source: one recipient's copy of the vendor email. Not reached: the OpenHands status hosts. Checked and silent: `openhands.dev/blog`, read 2026-12-05.
