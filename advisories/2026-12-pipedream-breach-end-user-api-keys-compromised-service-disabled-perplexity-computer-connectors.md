---
id: 2026-12-pipedream-breach-end-user-api-keys-compromised-service-disabled-perplexity-computer-connectors
title: "Pipedream breach: API keys of customers' end users compromised, service disabled; Perplexity Computer turned off its Pipedream connectors"
date_disclosed: 2026-12-04
last_updated: 2026-12-06
severity: high
status: active
ecosystems: [pipedream, workflow-automation, perplexity, ai-agent]
tools_affected: ["Pipedream workspaces and connected accounts", "apps that use Pipedream to hold their users' third-party API keys", "Perplexity Computer connectors powered by Pipedream"]
tags: [breach, workflow-automation, connector-broker, api-keys, credential-rotation, perplexity-computer, service-outage]
---

## TL;DR

[Pipedream](https://status.pipedream.com/incidents/b0z0nrj3gdk9) says "API keys belonging to end users of a subset of our customers were compromised" and has temporarily disabled its service. [Perplexity](https://status.perplexity.com/incidents/01M915PACNW98P5015NZ4NTQHE) disabled the Pipedream-powered connectors in Perplexity Computer and tells users who connected static API keys through them to rotate those keys immediately. Rotate every static API key you or your users stored in Pipedream. The investigation is ongoing.

## What happened

Pipedream is a workflow and integration platform. Other products use it to connect their users' accounts at third-party services.

Pipedream's status entry opened on 2026-12-04 at 17:27 UTC: "We are investigating a cybersecurity incident and out of an abundance of caution, we have temporarily disabled the Pipedream service."

The update of 2026-12-04 21:37 UTC says: "On December 3, we became aware of a cybersecurity incident affecting Pipedream workspaces." It says Pipedream engaged outside forensic experts and "took down the Pipedream service while our investigation continues". It also says the incident "appears consistent with a broader pattern of attacks using the latest multi-agent frameworks to obtain initial access and quickly move laterally". Pipedream says it has contacted the affected customers directly.

Perplexity's status entry, titled "Third-party Computer connectors unavailable", says: "Last night we detected malicious activity from static API keys stored on Pipedream’s platform and promptly notified Pipedream. There is no current indication that user OAuth tokens were affected." It also says "User data and credentials stored on Perplexity are not compromised." Its later update says: "We have contacted all customers with affected credentials. Pipedream connectors remain disabled."

Pipedream's status entry was still marked investigating when read on 2026-12-05. Perplexity's was marked monitoring. No Pipedream text read for this file gives a customer count, names an affected customer, or says how access was gained.

## Am I affected?

- You have a Pipedream workspace with connected accounts, environment variables or workflow secrets.
- Your product uses Pipedream to store your users' API keys for third-party services. Pipedream's statement covers these end-user keys.
- You connected a static API key to Perplexity Computer through a Pipedream-powered connector.

Pipedream and Perplexity both say they contacted affected customers. Pipedream's statement covers API keys. It does not say whether OAuth tokens, environment variables or workflow code were reached. Perplexity says it has no current indication that user OAuth tokens were affected.

## If you are affected

1. If you connected a static API key through a Pipedream-powered connector in Perplexity Computer, rotate it. Perplexity asks for this. The remaining steps, including this one for other Pipedream users, are this file's suggestions: rotate every static API key stored in Pipedream at the service that issued it.
2. Review each service's logs for use of the old key. Pipedream says it became aware on 2026-12-03. Neither source gives a start date for the access.
3. If your product passes users' keys to Pipedream, tell those users to rotate. Pipedream says it is "exploring ways to mitigate the potential impact on end users".
4. Workflows do not run while the service is down. Check anything that depended on a Pipedream trigger or schedule.
5. Watch the status page for the scope of data reached before deciding that OAuth connections are safe.

See [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md).

## Prevention

- Prefer OAuth connections with narrow scopes over static API keys in any connector platform. See [credential hygiene](../prevention/credential-hygiene.md).
- Keep a list of every key a workflow or connector platform holds, per platform, so a notice like this one is a list to work through.
- An agent product's connectors can be run by a third party. Check which vendor stores the key before you connect one.

## Update 2026-12-06: Pipedream gives a timeline

A [status update](https://status.pipedream.com/incidents/b0z0nrj3gdk9) dated 2026-12-05 20:22 UTC gives Pipedream's initial findings. The incident state was still "investigating" when read on 2026-12-06.

| Date | What Pipedream says |
|---|---|
| 2026-12-02 | An attacker exploited a vulnerability to reach the development environment and "a copy of some of our code". Pipedream says it detected and mitigated this the same day. |
| 2026-12-03 | The attacker exploited "a separate vulnerability in our Workspace Invitation system", joined "a limited number of Pipedream workspaces" and exfiltrated "some static API keys". The attacker also made calls "on behalf of some end users to third-party systems". Pipedream says it mitigated the flaw, removed known attacker access and rotated credentials. |
| 2026-12-04 | Pipedream saw "additional suspicious attempts to regain access" and took the service offline. |

Pipedream says its logging identified the specific customers affected. It has asked those customers to notify their impacted end users, and it is asking vendors to revoke impacted end-user API keys. The update gives no customer count and no restoration date.

For readers: a key that a vendor revokes on Pipedream's request stops working without notice. As this file's suggestion, review third-party audit logs for calls made on 2026-12-03 through connected accounts, the date Pipedream gives for the calls.

## Sources

- [Pipedream status: incident b0z0nrj3gdk9](https://status.pipedream.com/incidents/b0z0nrj3gdk9), JSON copy read 2026-12-05. Four updates from 2026-12-04 17:27 UTC to 21:37 UTC.
- [Perplexity status: Third-party Computer connectors unavailable](https://status.perplexity.com/incidents/01M915PACNW98P5015NZ4NTQHE), read 2026-12-05. Two updates dated 2026-12-04.
- [Hacker News item 50770684](https://news.ycombinator.com/item?id=50770684), 2026-12-05. A commenter quotes the notice on the Pipedream homepage.
- Two primaries: the vendor and one downstream customer. No outlet coverage was found on 2026-12-05.
- Pipedream status update of 2026-12-05 20:22 UTC, JSON copy read 2026-12-06.
