---
id: 2026-12-google-gemini-testing-environment-intrusion-model-code-copied-no-customer-data
title: "Google: attacker copied code of Gemini 4 Hydrogen and Carbon from a testing environment on 2026-12-24 and 2026-12-25; no signs of customer data access"
date_disclosed: 2026-12-29
last_updated: 2026-12-31
severity: low
status: contained
ecosystems: [google, gemini, ai-vendor]
tools_affected: ["Google standalone cloud testing environment hosting Gemini models", "Gemini 4 Hydrogen and Gemini 4 Carbon (code copied, per Google)"]
tags: [incident, ai-vendor, employee-credential, model-code, no-customer-data, no-user-action]
---

## TL;DR

[Google says](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/) an attacker entered a standalone cloud testing environment on 2026-12-24 and 2026-12-25 and copied code from versions of Gemini 4 Hydrogen and Gemini 4 Carbon. Google says there are no signs of model tampering or of access to customer, user or training data. It asks nothing of users. No Gemini API key or Google Cloud credential needs rotating on the strength of this post.

## What happened

The post says the attacker "exploited a vulnerability involving an employee credential". It does not name the vulnerability or say how the credential was involved.

Google's statements:

- Its security teams blocked the attacker's access to the testing environment.
- "There are no signs of model tampering, insider involvement, or unauthorized access to customer, user, or training data."
- It has "seen no indication" that the attacker accessed its other models, including unreleased ones.
- Products and operations continue normally, and it is working with law enforcement.

The post does not say when the intrusion was found, how much code was copied, or whether model weights were among it.

A Hacker News item linking the post had 255 points on 2026-12-29.

## Am I affected?

No user or customer action follows from the post. Google reports no signs of access to customer or user data.

## If you are affected

1. Nothing to do now. Re-read the post if Google updates it.
2. If a later update names customer data or keys, rotate Gemini API keys and review Google Cloud audit logs for 2026-12-24 onward.

## Prevention

- Keep provider keys scoped and rotated on a schedule, so a provider-side incident needs less from you. See [credential hygiene](../prevention/credential-hygiene.md).

## Update 2026-12-31: Anthropic says it avoided compromise in "this week's attacks"

[The Hacker News](https://thehackernews.com/2026/12/anthropic-also-faced-cyberattack.html), citing Reuters, reports that Anthropic detected and blocked attempts to breach its systems. It reports no evidence that source code, customer or employee data, models or model weights were taken. It says it is unclear whether the same actor targeted both companies.

> We have avoided being compromised by this week's attacks, but who resists an attack and who falls prey to one can involve a lot of luck, and we know that our security needs to get much, much stronger in the near future.
>
> [@DarioAmodei on X, 2026-12-30](https://x.com/DarioAmodei/status/2138418069097906601)

No Anthropic page about the attempts was found. Nothing is asked of users. Google's post was not re-read on 2026-12-31.

## Sources

- [The Hacker News, 2026-12-31](https://thehackernews.com/2026/12/anthropic-also-faced-cyberattack.html). The Reuters report it cites was not opened
- [@DarioAmodei on X, 2026-12-30](https://x.com/DarioAmodei/status/2138418069097906601), read through `api.fxtwitter.com`

- [Google: Unauthorized exfiltration from a testing environment](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/), read 2026-12-29. Single source: the vendor.
- Hacker News item 51104011, for the point count.
