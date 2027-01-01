---
id: 2026-12-meilisearch-cloud-master-keys-exfiltrated-projects-read-only-rotate-master-key
title: "Meilisearch Cloud: project master keys exfiltrated, detected 2026-12-31; projects go read-only until you rotate the master key"
date_disclosed: 2026-12-31
last_updated: 2027-01-01
severity: high
status: active
ecosystems: [meilisearch, saas, search]
tools_affected: ["Meilisearch Cloud projects in all nine listed clusters"]
tags: [breach, vendor-incident, search-backend, master-key, api-keys, status-page, rotate-credentials, investigation-ongoing]
---

## TL;DR

[Meilisearch says](https://status.meilisearch.com/en/incident/1171339) it detected an external user in its internal systems on 2026-12-31, and that the user exfiltrated data that includes the master keys of Meilisearch Cloud projects. It is putting every project in read-only mode, and writes return after you rotate the master key. It says embedder API keys, such as an OpenAI key, were not leaked. Rotate the master key and replace every API key your apps hold.

## What happened

The status entry was created at 18:59 UTC on 2026-12-31 and was the only update when read on 2027-01-01. Its state was "Degraded" for nine clusters and the API.

| Point | Meilisearch's statement |
|---|---|
| What was taken | "exfiltrated data including the master keys of Meilisearch Cloud projects" |
| Embedder keys | "No embedding key has been leaked" and "you do not need to rotate them" |
| Containment | "We have identified the source and blocked all unauthorized access." |
| Read-only mode | blocks adding documents, updating documents and updating settings. "Search requests are not blocked." |
| Restoring writes | "will require an action on your side to rotate the master key" |

The entry does not say what other data was taken, how many projects are affected, or whether any master key was used. It does not mention self-hosted Meilisearch.

[Meilisearch's documentation](https://www.meilisearch.com/docs/learn/security/differences_master_api_keys) says the master key "grants full control over your Meilisearch instance" and is the key that creates and deletes API keys. [Its reset guide](https://www.meilisearch.com/docs/learn/security/resetting_master_key) says "Resetting the master key automatically invalidates all API keys" and that Meilisearch Cloud then generates new default keys. The same guide says Cloud users change the master key by contacting support. The status entry does not describe the rotation step it asks for.

## Am I affected?

- You have a Meilisearch Cloud project. The entry lists the NYC, LON, SFO, FRA, SGP, JPN, SAO, PAR and SYD clusters.
- A self-hosted instance is outside the entry.

## If you are affected

1. Rotate the project's master key. Sign in to Meilisearch Cloud by your own bookmark and follow the instructions there, or contact support as the reset guide describes.
2. Replace the API keys in your apps, build settings and environment files. The reset guide says the old ones stop working.
3. Review the index for documents or settings you did not write, and your logs for reads of private indexes. The entry gives no start date for the access.
4. If you cannot rotate, the entry gives `support@meilisearch.com` as the contact.

Step 3 is this file's advice. The entry asks only for the master key rotation.

## Prevention

- Keep the master key out of application code. The documentation says to use it only when managing API keys.
- See [credential hygiene](../prevention/credential-hygiene.md).

## Sources

- [Meilisearch Cloud status, incident 1171339](https://status.meilisearch.com/en/incident/1171339), created 2026-12-31 18:59 UTC, read 2027-01-01. Single source: the vendor
- [Hacker News item 51137746](https://news.ycombinator.com/item?id=51137746), 5 points when read
- Meilisearch documentation: [master key and API keys](https://www.meilisearch.com/docs/learn/security/differences_master_api_keys), [resetting the master key](https://www.meilisearch.com/docs/learn/security/resetting_master_key), read 2027-01-01
- Not read: Meilisearch's blog. The incident's JSON address returned the HTML page
