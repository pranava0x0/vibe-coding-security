---
id: 2026-12-popsql-tiger-cloud-breach-saved-database-credentials-ai-provider-keys-decrypted-rotate
title: "PopSQL breach: some saved database credentials and AI provider API keys decrypted on 2026-12-20, Tiger Cloud exporter credentials exposed; rotate everything saved"
date_disclosed: 2026-12-20
last_updated: 2026-12-23
severity: critical
status: active
ecosystems: [popsql, tiger-cloud, timescale, managed-database, sql-editor, openai, anthropic]
tools_affected: ["PopSQL accounts and saved data source credentials", "AI provider API keys saved in PopSQL", "PopSQL integrations with BigQuery, Snowflake, GitLab and Slack", "Tiger Cloud metrics and logs exporter credentials", "Tiger Cloud database credentials (precautionary)"]
tags: [vendor-breach, saas-breach, stored-credentials, provider-api-keys, oauth-tokens, database-passwords, credential-rotation, service-offline, status-page]
---

## TL;DR

[Tiger Data's status page for PopSQL](https://popsqlstatus.com) says an unauthorized party reached PopSQL's production environment and decrypted some saved database credentials and AI provider API keys between about 00:45 and 08:00 UTC on 2026-12-20. Integration tokens, saved queries and Tiger Cloud exporter credentials were also exposed. PopSQL is offline. Rotate every credential saved in PopSQL or written into a saved query, revoke PopSQL's third-party access, and rotate Tiger Cloud exporter and database credentials.

## What happened

Every fact here is from the status page update stamped "December 21, 2026, 22:18 UTC", read on 2026-12-23. PopSQL is a SQL editor owned by Tiger Data, which runs Tiger Cloud.

| When (UTC) | What the page says |
|---|---|
| 2026-12-19 | An unauthorized party created accounts using email addresses on one of the company's corporate domains and used one to sign in to PopSQL. The page says it "then escalated its privileges" and reached production, and gives that step no separate date |
| 2026-12-20, about 00:45 to 08:00 | It decrypted "certain database credentials and AI provider API keys that customers had saved in PopSQL" |
| 2026-12-20, about 05:10 | The company began investigating |
| 2026-12-20, about 08:40 | Access removed, PopSQL queries to Tiger Cloud disabled, PopSQL taken offline |

The page says the party "appears to have been searching for LLM API keys (for example, OpenAI and Anthropic) to use for their own purposes on other platforms".

What the page lists as accessed:

- Saved credentials: encrypted credentials to third-party data sources and AI provider API keys. "Some were decrypted, and affected customers were notified directly."
- Integration tokens: OAuth and sign-in tokens for integrations "including BigQuery, Snowflake, GitLab and Slack".
- Saved queries, "which may contain credentials or cloud access keys".
- Customer-provided credentials for Tiger Cloud metrics and logs exporters. The page says the company is aware of attempts to use some of them and is "not aware of any evidence that these attempts were successful".

The first update, dated 2026-12-20, says the company found "no evidence that the contents of customer databases hosted in Tiger Cloud services were accessed". It also lists account information as accessed. The later update says PopSQL passwords are stored only in salted bcrypt form and that it found no evidence of their compromise.

The page says the investigation is ongoing and that a root cause summary will follow. It does not say how the party escalated privileges, and it gives no customer count.

## Am I affected?

- You have a PopSQL account with saved data source connections, AI provider keys or connected integrations.
- You wrote credentials or cloud access keys into saved PopSQL queries.
- You gave Tiger Cloud credentials for a metrics or logs exporter.
- You connect to Tiger Cloud databases. The page calls the risk to these credentials low and recommends rotation as a precaution.

## If you are affected

The page's steps, after "follow the guidance in our direct communications":

1. Rotate any credentials saved in PopSQL, including database credentials, AI provider API keys and cloud access keys written into saved queries, and any credentials provided to Tiger Cloud metrics and logs exporters.
2. Revoke any third-party access you granted to PopSQL, such as BigQuery, Snowflake, GitLab or Slack.
3. Rotate your Tiger Cloud database credentials. The company did not rotate them for you because that would disrupt applications.
4. Change the password on any other account where you reused your PopSQL password.
5. Review your database, cloud and AI provider logs from 2026-12-19 onward for unexpected activity.
6. Be alert to phishing that references the incident. The page says Tiger Data will never ask for passwords, access keys or tokens by email or chat.

This step goes beyond the page:

- Check AI provider billing since 2026-12-19 for the keys you saved in PopSQL.

See [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md).

## Prevention

- Give a SQL editor a read-only database user where the work allows it, and never save production admin credentials in a hosted tool.
- Keep keys out of saved queries. Give each service its own provider key with a spending limit.
- See [credential hygiene](../prevention/credential-hygiene.md).

## Sources

- [PopSQL status page](https://popsqlstatus.com), updates of 2026-12-20 and 2026-12-21 signed by Tiger Data's co-founder and CTO, read 2026-12-23. Single source: the vendor.
- [Hacker News item 51003806](https://news.ycombinator.com/item?id=51003806), 2 points when read on 2026-12-23. Where the sweep found the page.
- Outlet coverage was not searched for. X, Bluesky and Reddit were not covered.
