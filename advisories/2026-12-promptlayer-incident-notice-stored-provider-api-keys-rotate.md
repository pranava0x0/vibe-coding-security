---
id: 2026-12-promptlayer-incident-notice-stored-provider-api-keys-rotate
title: "PromptLayer is closing after an attacker stole stored provider API keys on 2026-12-18 and 2026-12-19: revoke every key ever stored there"
date_disclosed: 2026-12-20
last_updated: 2026-12-23
severity: critical
status: active
ecosystems: [promptlayer, openai, anthropic, google-gemini, llm-observability]
tools_affected: ["PromptLayer accounts that stored OpenAI, Anthropic, Google Gemini or other provider API keys", "applications that fetch prompts from PromptLayer or send it logs"]
tags: [vendor-breach, prompt-management, stored-credentials, provider-api-keys, credential-rotation, service-offline, unauthorized-charges]
---

## TL;DR

[PromptLayer's incident report](https://docs.google.com/document/d/16wFwo4O3GJU-HvmZ2vqo0UtzBjVEdu6rI_wLTUm_1Zs), dated 2026-12-22, says an attacker stole customer API keys for third-party model providers on 2026-12-18 and 2026-12-19. It confirms decryption of OpenAI and Anthropic keys and treats every stored provider credential as compromised. Account records were also read, including names, email addresses and, where applicable, password hashes. [PromptLayer's home page](https://promptlayer.com/) says the company is closing and the dashboard and API stay offline. Revoke every provider key you ever stored there, check billing, and request a data export if you need one.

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

## Update 2026-12-22: incident report published, PromptLayer is closing

PromptLayer's home page, dated 2026-12-22 and read on 2026-12-23, is headed "PromptLayer is closing". It says: "The PromptLayer dashboard and API will remain offline permanently." It links an incident report and a data export form.

The report says:

- On 2026-12-18 an attacker reached production infrastructure, "most likely through a vulnerability in our custom provider integration". A service account with excessive permissions gave access to production secrets, including database credentials and "the encryption key used to protect stored customer API keys".
- On 2026-12-19 the attacker used a compromised GitHub access token to get elevated infrastructure permissions, and created two temporary copies of the production database.
- The attacker queried five tables holding provider credentials and secrets. "The only provider credentials for which we have confirmed decryption to date are OpenAI and Anthropic API keys. However, given the scope of access, we consider all stored provider credentials compromised."
- One recovered database copy showed queries returning 50,000 user records, 50,000 workspace records and 50,000 organization records. The information included names, email addresses, "password hashes where applicable", and account metadata.
- Request logs and traces: "no evidence of bulk extraction". The storage audit configuration did not record individual file access, and Google Cloud could not recover it.
- Prompts and datasets: "no confirmed extraction". The report says it is "unable to definitively rule out access to individual customer records".
- The report cites "reports of unauthorized provider usage".

The home page's current steps: revoke every API key you ever stored in PromptLayer directly with each provider, and update your applications with new keys. Check usage and billing, and report unauthorized activity to the provider's support team. To get a copy of your data, choose "Export only" on the form. The page says not to resubmit an existing request.

The page lists three customer emails sent from `hello@promptlayer.com`, dated 2026-12-19, 2026-12-20 and 2026-12-22 in U.S. Eastern time.

The steps in "If you are affected" above were read from the page on 2026-12-21. The 2026-12-22 page no longer prints the refund form step, and the deletion option is not mentioned.

If you reused your PromptLayer password elsewhere, change it there. This step goes beyond the page.

## Sources

- [PromptLayer, "PromptLayer Security Incident Report"](https://docs.google.com/document/d/16wFwo4O3GJU-HvmZ2vqo0UtzBjVEdu6rI_wLTUm_1Zs), dated 2026-12-22, read 2026-12-23 through the document's text export.
- [PromptLayer home page, "Security incident and company update"](https://promptlayer.com/), dated 2026-12-22, read 2026-12-23.
- [PromptLayer, "PromptLayer is offline"](https://www.promptlayer.com/), undated, read 2026-12-21 at about 15:10 UTC. Single source: the vendor.
- [Hacker News item 50975620, "PromptLayer AI provider API keys exposed and abused"](https://news.ycombinator.com/item?id=50975620), posted 2026-12-20 11:11 UTC, read through the Algolia items API on 2026-12-20 and 2026-12-21. A customer relaying the vendor's email. The email itself was not opened.
- [Hacker News item 50983806](https://news.ycombinator.com/item?id=50983806), 2026-12-21 00:59 UTC, which links the vendor page.
- [PromptLayer status](https://status.promptlayer.com/), JSON copy at `status.promptlayer.com/index.json`, read 2026-12-20 15:08 UTC and 2026-12-21.
- One web search on 2026-12-21 found no outlet coverage. X, Bluesky and Reddit were not covered.
