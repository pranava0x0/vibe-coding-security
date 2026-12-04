---
id: 2026-11-acquia-security-incident-environment-variables-pipelines-secrets-rotate
title: "Acquia security incident: environment variables, Pipelines secrets and Code Studio CI/CD variables may have been copied; rotate them"
date_disclosed: 2026-11-23
last_updated: 2026-12-04
severity: high
status: active
ecosystems: [acquia, drupal, hosting, ci-cd]
tools_affected: ["Acquia Cloud Platform environments", "Acquia Pipelines", "Acquia Code Studio", "Cloud IDE and Cloud CD environments", "Acquia Cloud API tokens created before 2025-05-09"]
tags: [breach, hosting-platform, ci-cd, environment-variables, pipeline-secrets, credential-rotation, ssh-keys, saml-keys, drupal]
---

## TL;DR
Acquia says intruders may have copied configuration data from customer environments, including environment variables that can hold credentials. [Its customer-actions page](https://docs.acquia.com/resources/help/102016-customer-actions-november-2026-security-incident) tells every customer to delete and reissue credentials stored in Acquia environments and Pipelines. Malicious activity began on 2026-11-19 at 09:59 UTC, per [Acquia's status page](https://status.acquia.com/incidents/289tg0v47fx0). The investigation is ongoing. Rotate at each provider and review that provider's logs from that time.

## What happened

Acquia hosts Drupal sites and runs build services for them. Its status entry opened on 2026-11-22 as a service interruption. On 2026-11-23 at 04:58 UTC an update said Acquia had "detected malicious activity targeting Acquia" beginning 2026-11-19 09:59:09 UTC, and listed source addresses to block.

The customer-actions page says: "Our preliminary findings suggest the activity may have allowed unauthorized individuals to copy configuration data held in customer environments, including environment variables, which may include credentials."

Acquia's [incident summary of 2026-11-26](https://status.acquia.com/incidents/8kf9kzhr6p21) says its teams "have identified no evidence of ongoing unauthorized activity in the Acquia environment". It tells customers to "treat any credential stored in Acquia services (including Pipelines) as at-risk".

[SecurityWeek](https://www.securityweek.com/acquia-data-breach-puts-customer-credentials-at-risk/) reported on 2026-12-04 that Acquia found renewed suspicious activity on 2026-11-27, paused restoration and resumed it on 2026-11-28. It says some functions were still unavailable on 2026-12-02. The status updates read for this file end on 2026-11-27 and do not include that.

Cloud UI, Acquia AI, Acquia Source, Code Studio, Content Hub and Web Governance were unavailable during the response, per the status updates. No Acquia text read for this file gives a customer count.

## Am I affected?

You are in scope if you have an Acquia subscription. The customer-actions page applies these to stored credentials wherever they sit:

- environment variables and Pipelines secrets
- files on the environment, such as `secrets.settings.php` or the `nobackup` directory
- configuration and the database
- Code Studio CI/CD variables, including Acquia Cloud API keys, database credentials and third-party API keys
- private SSH keys stored in an environment, Pipelines or Code Studio
- a SAML private key and certificate stored on the environment
- log-forwarding destination credentials and self-managed TLS certificates uploaded to Cloud Platform

## If you are affected

Acquia's page is the full list. Its main steps:

1. Delete and reissue each stored credential at its provider. Acquia says to delete the old one, not only disable it. "If you are unsure whether to rotate something, rotate it."
2. Review each provider's access logs from 2026-11-19 09:59 UTC.
3. Block the addresses on Acquia's status page in your own systems, CDN, WAF or firewall, and review logs from 2026-11-16 00:00 UTC.
4. Replace Cloud API tokens created before 2025-05-09. Acquia's summary says these no longer work.
5. Review the SSH keys on your account and remove any you do not recognise. Re-add keys under a new name.
6. In Code Studio, rotate every CI/CD variable. Revoke and recreate OAuth tokens of third-party tools connected to it.
7. Reactivate Pipelines with a new API token, and re-encrypt secrets in `acquia-pipelines.yml`. Acquia says jobs fail until this is done.
8. Acquia's status summary also says to remove environment variables, users, tokens, SSH keys or webhooks you do not recognise.

## Prevention

- Keep long-lived third-party keys out of hosting environment variables where a short-lived or scoped credential works. See [credential hygiene](../prevention/credential-hygiene.md).
- Keep an inventory of every secret a hosting or CI platform holds, so a notice like this one is a list to work through. See [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md) and [CI/CD hardening](../prevention/ci-cd-hardening.md).

## Sources

- [Acquia status: incident 289tg0v47fx0](https://status.acquia.com/incidents/289tg0v47fx0), JSON copy read 2026-12-04. 100 updates from 2026-11-22 15:41 UTC to 2026-11-27 02:01 UTC.
- [Acquia status: Incident Summary 8kf9kzhr6p21](https://status.acquia.com/incidents/8kf9kzhr6p21), update of 2026-11-26 18:57 UTC.
- [Acquia: Customer and Partner actions, November 2026 security incident](https://docs.acquia.com/resources/help/102016-customer-actions-november-2026-security-incident), read 2026-12-04.
- [SecurityWeek](https://www.securityweek.com/acquia-data-breach-puts-customer-credentials-at-risk/), 2026-12-04. The 2026-11-27 activity and the 2026-12-02 state are its account.
- Single source for the incident: the vendor.
