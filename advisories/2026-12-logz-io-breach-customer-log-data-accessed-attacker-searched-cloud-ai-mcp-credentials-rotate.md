---
id: 2026-12-logz-io-breach-customer-log-data-accessed-attacker-searched-cloud-ai-mcp-credentials-rotate
title: "Logz.io breach: assume the logs you sent were accessed; the attacker searched for cloud keys, AI service credentials and MCP configuration; rotate"
date_disclosed: 2026-12-21
last_updated: 2026-12-24
severity: critical
status: contained
ecosystems: [logz-io, observability, logging, google-cloud, vertex-ai, gemini, mcp]
tools_affected: ["Logz.io accounts and the log data sent to them", "Logz.io API tokens (all revoked on 2026-12-21)", "credentials that appear in shipped logs: API keys, access tokens, passwords, connection strings", "Google Cloud service account keys, Vertex AI and Gemini credentials in logs", "MCP client configuration written to logs (`mcpServers`, `mcp.json`, `claude_desktop_config`)"]
tags: [vendor-breach, saas-breach, observability, secrets-in-logs, provider-api-keys, service-account-keys, mcp-config, credential-rotation, status-page]
---

## TL;DR

[Logz.io's status page](https://status.logz.io/incidents/l3kg65v5hd5y) says an attacker stole API tokens and reached restricted networks, and that its investigation indicates the attacker had access to customer data. Logz.io says: "Please assume that the data you sent to Logz.io was accessed." It says it believes the attacker was mainly looking for credentials in logs, with a focus on Google Cloud service account keys, private keys and Vertex AI and Gemini credentials. The attacker also searched for MCP configuration. Rotate every secret that may appear in your logs and create new Logz.io API tokens.

## What happened

Every fact here is from the status entry and [Logz.io's notice page](https://logz.io/important-notice-to-customers/), read on 2026-12-24. Status entry times are converted to UTC.

| When (UTC) | What Logz.io says |
|---|---|
| 2026-12-20 15:45 | "The earliest confirmed access to non-public Logz.io resources" |
| 2026-12-21 | Logz.io identified the attack, removed all API tokens and ended all web sessions |
| 2026-12-21 23:23 | First advice to rotate credentials that may be in logs, "as a precaution" |
| 2026-12-22 11:12 | "Our investigation now indicates that the attacker had access to customer data." |
| 2026-12-23 11:40 | The list of the attacker's search terms |
| 2026-12-24 | Account-specific findings start to appear under Settings > Admin Zone, in stages, for main account admins |

The notice page says: "The incident is contained, and we now consider it resolved." The status entry was still in the "identified" state when read. Logz.io says it patched what it believes was the entry point and does not describe it. A root cause analysis is promised.

What the attacker searched for, per the 2026-12-23 update:

- Private keys: `BEGIN PRIVATE KEY`, `BEGIN RSA PRIVATE KEY`, `private_key`, `private_key_id`.
- Google Cloud service accounts and authentication: `"type": "service_account"`, `client_email`, `gserviceaccount.com`, `GOOGLE_APPLICATION_CREDENTIALS`, `AIza`, and related names.
- Vertex AI, Gemini and other AI services: `aiplatform`, `vertexai`, `gemini`, `generateContent`, `LLM_CREDENTIALS`, and related names.
- Access tokens and sessions: `Bearer`, `x-auth-token`, `logz-user-session`, `refresh_token`.
- General secrets: `token`, `secret`, `credentials`, `iam_credentials`, `api_key`, `apiKey`.
- AI agent (MCP) configuration: `mcpServers`, `mcp.json`, `claude_desktop_config`, and `google-sheets` combined with `mcp`.

Logz.io says the list is not complete. The full list is in the status entry.

Logz.io says it has no evidence so far that shipping tokens were exposed, or that data in the cold tier or the Logz.io archive was accessed. Shipping tokens were not revoked.

## Am I affected?

- You sent logs to Logz.io. Logz.io gives the same advice to all customers and gives no customer count.
- Your logs contain secrets. Logz.io gives two searches to run first across your full retention period and any restored archives:
  - `"BEGIN PRIVATE KEY" OR "BEGIN RSA PRIVATE KEY" OR "private_key_id" OR "GOOGLE_APPLICATION_CREDENTIALS"`
  - `"service_account" OR "client_email" OR "gserviceaccount.com" OR AIza`
- Your applications or agents log MCP client configuration, request headers or environment dumps.

Logz.io says a match shows that your logs contain text the attacker may have searched for, not that the attacker retrieved it. It says no match does not clear you, because the list is incomplete and logs may have expired.

## If you are affected

Logz.io's steps:

1. Rotate all secrets that may appear in your data, including API keys, access tokens, passwords and connection strings.
2. Check those credentials for unusual activity.
3. Replace credentials used in your alert notification endpoints, "such as Slack webhooks and paging keys".
4. Create new Logz.io API tokens in the Logz.io UI and update the integrations that used the old ones.
5. If you archive to Amazon S3, check whether the IAM role used for Logz.io archiving also has read access. Logz.io says archiving does not need it. Review AWS CloudTrail for access to the archive.
6. Main account admins: read the account-specific findings under Settings > Admin Zone.

These steps go beyond the vendor's pages:

- Rotate the credentials inside any MCP configuration that reached your logs, and review the audit logs of the services those MCP servers connect to from 2026-12-20.
- Check Google Cloud audit logs and Vertex AI and Gemini billing from 2026-12-20 for service accounts whose keys were in logs.

See [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md).

## Prevention

- Redact secrets before logs leave the host. Do not log request headers, environment dumps or agent configuration files.
- Use short-lived credentials in place of service account key files where the platform allows it.
- See [credential hygiene](../prevention/credential-hygiene.md).

## Sources

- [Logz.io status entry l3kg65v5hd5y](https://status.logz.io/incidents/l3kg65v5hd5y), read as JSON on 2026-12-24, eight updates from 2026-12-21 to 2026-12-24.
- [Logz.io, "Important notice to customers"](https://logz.io/important-notice-to-customers/), read 2026-12-24. Single source: the vendor.
- [Hacker News item 51029383](https://news.ycombinator.com/item?id=51029383), 6 points when read on 2026-12-24. Where the sweep found the page.
- Outlet coverage was not searched for. X, Bluesky and Reddit were not covered.
