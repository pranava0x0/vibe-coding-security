---
id: 2026-12-datadog-partner-network-api-and-application-keys-accessed
title: "Datadog: Partner Network API and application keys accessed and used to read limited data from partner organizations; notified customers rotate keys"
date_disclosed: 2026-12-31
last_updated: 2027-01-01
severity: medium
status: contained
ecosystems: [datadog, saas, observability]
tools_affected: ["Datadog organizations provisioned and managed through the Datadog Partner Network that received a notice"]
tags: [breach, vendor-incident, observability, api-keys, application-keys, partner-network, rotate-credentials]
---

## TL;DR

[Datadog says](https://trust.datadoghq.com/?tcuUid=0d092cfd-1dca-41d5-b3e6-f35e1d4ebb59) an unauthorized third party accessed a system holding the API and application keys used to provision organizations in the Datadog Partner Network, and used those keys to read limited data from those organizations. It detected the activity on 2026-12-29 and says it revoked the affected application keys. The notice, read through a summarizing fetch, says an organization that received no notice was not affected. If you were notified, rotate API keys as the notice instructs.

## What happened

The notice is on Datadog's trust site. The Hacker News reports it as follows:

- Datadog detected that a third party had accessed a system containing the API and application keys used to provision and manage organizations in the Datadog Partner Network.
- "The third-party used those keys to read limited data from the affected Datadog organizations."
- "Those keys were the only credentials retrieved and used, and our backend infrastructure was not impacted."

The notice says the incident affected only the Partner Network environment and its organizations, that GovCloud customers are not affected, and that Datadog found no evidence of access to other systems. Datadog says it removed the access, revoked the affected application keys and blocked the addresses involved. It gives no count of organizations and does not say what the "limited data" was.

[The Hacker News](https://thehackernews.com/2027/01/zapier-breach-exposes-customer-records.html) reports a Datadog spokesperson told Reuters it notified "a small number of partners" of an issue affecting "some accounts", "as a result of the leak of an employee's credentials". The outlet's account of the notice gives no cause.

A Datadog organization can hold logs, traces and LLM observability data from an application. The notice does not say which of these were read.

## Am I affected?

- Your Datadog organization was created or is managed by a reseller or managed service provider through the Datadog Partner Network, and you or the partner received a notice.
- The notice, as summarized by the fetch, says an organization without one was not affected. The page text was not saved.

## If you are affected

1. Follow the steps in the notice, including rotating API keys.
2. Review the organization's audit trail for key use you do not recognise. Datadog gives 2026-12-29 as the detection date and no start date.
3. Ask your partner which keys it holds for your organization.

Steps 2 and 3 are this file's advice.

## Prevention

- Scope application keys to the permissions an integration needs, and keep secrets out of logs and traces sent to any observability vendor.
- See [credential hygiene](../prevention/credential-hygiene.md).

## Sources

- [Datadog security notification, Partner Network](https://trust.datadoghq.com/?tcuUid=0d092cfd-1dca-41d5-b3e6-f35e1d4ebb59), read through a summarizing fetch on 2027-01-01. `curl` received HTTP 403. Single source: the vendor
- [The Hacker News, 2027-01-01](https://thehackernews.com/2027/01/zapier-breach-exposes-customer-records.html), for the quotations
- Not opened: the Reuters report of 2026-12-31 (paywall)
