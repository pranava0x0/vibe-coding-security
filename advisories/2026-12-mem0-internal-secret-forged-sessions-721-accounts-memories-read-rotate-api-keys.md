---
id: 2026-12-mem0-internal-secret-forged-sessions-721-accounts-memories-read-rotate-api-keys
title: "Mem0: attacker used an internal secret to forge sessions into 721 accounts from 2026-12-06 to 2026-12-08, rotate Mem0 and stored provider keys"
date_disclosed: 2026-12-18
last_updated: 2026-12-21
severity: high
status: contained
ecosystems: [mem0, ai-agents, agent-memory, saas]
tools_affected: ["Mem0 hosted platform accounts", "Mem0 API keys", "model provider keys stored in Mem0 (BYOK)"]
tags: [vendor-breach, agent-memory, session-forgery, stored-credentials, provider-api-keys, credential-rotation]
---

## TL;DR

[Mem0's postmortem](https://mem0.ai/blog/postmortem-december-2026-security-incident) says an attacker used an internal Mem0 secret to access 721 accounts between 2026-12-06 and 2026-12-08. The attacker read stored memories in "a small number of accounts" and deleted memories from two. Mem0 says it contained the incident on 2026-12-09 and emailed all affected account owners by 2026-12-11. It does not yet know how the attacker got the secret. If Mem0 notified you, create new Mem0 API keys, rotate provider keys stored in Mem0, and review your settings.

## What happened

Every fact here is from Mem0's post, read on 2026-12-21. Mem0 is a hosted memory service for AI agents.

| Date | What the post says |
|---|---|
| 2026-12-06 to 2026-12-08 | An attacker used an internal secret to forge session cookies and accessed 721 accounts |
| 2026-12-08 | Mem0 noticed a surge in login emails. About 1,120 email addresses received sign-in links they had not requested |
| 2026-12-09 | Mem0 rotated the secret, deployed a fix, signed everyone out, and revoked all refresh tokens and the API keys the attacker had created |
| by 2026-12-11 | All affected account owners emailed |
| 2026-12-12 | A model setting the attacker changed for one organization was restored |
| 2026-12-15 | Usage counters reset |

The post says the forged cookies let the attacker "open a customer's dashboard without triggering a login email or using the customer's credentials". It says receiving a login email alone does not mean an account was accessed.

What the attacker did, per the post:

- Read stored memories in a small number of accounts, and deleted memories from two accounts.
- Created new Mem0 API keys. Mem0 says the new keys "were never used".
- Changed settings for customers who use their own model provider keys. For one organization the change stopped some new memories from being saved.

What Mem0 says it found no evidence of, or rules out:

- "For most affected accounts, we found no evidence that the attacker read memory data through the API."
- "We found no evidence that the attacker read existing API key values."
- "BYOK configuration keys were not accessed, as they are encrypted on our end."

Mem0 says its logs suggest the attack "appears to have been aimed at extracting API keys or any other exposed secrets stored in the project's memory". It says Mem0 redacts secrets from extracted memories.

The post says: "We're still investigating how the attacker obtained the secret." It says it will be updated.

The page prints "Dec 18, 2026" and "Updated on Dec 17, 2026". No outlet coverage was found.

## Am I affected?

- You have a Mem0 hosted account and received Mem0's notification email. Mem0 says it emailed all affected account owners by 2026-12-11.
- You received an unrequested Mem0 sign-in link around 2026-12-08. Mem0 says that alone does not mean your account was accessed.
- Your agents wrote secrets into memories. The post says the attacker appeared to be looking for them.

The post is about the hosted platform. It does not mention the open-source `mem0ai` package or self-hosted installs.

## If you are affected

Mem0's steps for notified customers:

1. Create new Mem0 API keys, update your applications to use them, then revoke the old keys.
2. Rotate any third-party model provider keys you stored in Mem0.
3. Check your API keys, organization members, project settings and model settings for changes you do not recognize.
4. Contact Mem0 Support for help rotating keys or for a record of access to your account.

These steps go beyond the post:

- Search your stored memories for API keys, passwords and tokens, and rotate any you find.
- Review provider usage and billing since 2026-12-06 for the keys you stored in Mem0.

See [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md).

## Prevention

- Keep secrets out of what an agent stores as memory. Pass them through environment variables or a secret store.
- Give each third-party service its own provider key with a spending limit.
- See [credential hygiene](../prevention/credential-hygiene.md).

## Sources

- [Mem0, "Postmortem: Unauthorized access to Mem0 accounts in December 2026"](https://mem0.ai/blog/postmortem-december-2026-security-incident), read 2026-12-21. Single source: the vendor.
- [Hacker News item 50990164](https://news.ycombinator.com/item?id=50990164), 2 points when read on 2026-12-21. Where the sweep found the post.
- X, Bluesky and Reddit were not covered.
