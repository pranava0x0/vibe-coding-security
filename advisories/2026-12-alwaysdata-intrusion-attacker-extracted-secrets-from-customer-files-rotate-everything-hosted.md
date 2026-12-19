---
id: 2026-12-alwaysdata-intrusion-attacker-extracted-secrets-from-customer-files-rotate-everything-hosted
title: "alwaysdata intrusion of 2026-12-15: attacker scanned customer files and extracted secrets; rotate every credential stored on the host"
date_disclosed: 2026-12-18
last_updated: 2026-12-19
severity: critical
status: contained
ecosystems: [hosting, paas, ssh, databases, email]
tools_affected: ["alwaysdata hosting accounts", "applications, databases and mailboxes hosted on alwaysdata", "third-party API keys stored in files or environment variables on alwaysdata", "alwaysdata API tokens"]
tags: [vendor-breach, hosting-provider, stored-credentials, env-files, ssh-keys, api-tokens, credential-rotation, gdpr]
---

## TL;DR

[alwaysdata says](https://help.alwaysdata.com/en/blog/2026-12-18-security-bulletin-december-15-intrusion/) an attacker was inside its hosting infrastructure from 2026-12-15 06:55 to about 13:30 on 2026-12-16, Paris time, and "could access all of the data on our infrastructure, including our customers' data". The attacker scanned server files for passwords, API keys and tokens and extracted them. alwaysdata observed no retrieval of customer files or databases. Rotate every secret that was stored on alwaysdata, including keys for third-party services your applications use.

## What happened

The bulletin is dated 2026-12-18 and carries updates of 2026-12-18 and 2026-12-19. All times are Paris time (UTC+1).

| Time | Event per alwaysdata |
|---|---|
| 2026-12-15 06:55 | First trace of attacker activity, found later in the investigation |
| 2026-12-15 09:55 | Monitoring detects the intrusion |
| 2026-12-16 11:18 | Incident opened on the status page |
| 2026-12-16 about 13:30 | "Probable neutralization of the attacker" |
| 2026-12-17 12:55 | alwaysdata renews all customer API tokens and emails each affected customer |
| 2026-12-17 14:36 | Attack declared neutralized, suspended services restored |

alwaysdata says it "fixed the vulnerability that made the intrusion possible". The bulletin does not name the vulnerability.

| Data | Accessible | Retrieval observed |
|---|---|---|
| Website and application files | Yes | No |
| Customer databases | Yes | No |
| Hosted emails | Yes | No |
| Account data (identity, contact details and billing) | Yes | No |
| Credentials and secrets (passwords, SSH keys and API tokens) | Yes | "Yes—targeted extraction" |

Account profile data and IBANs were accessible. alwaysdata says it does not store card numbers.

The 2026-12-19 update says passwords that alwaysdata manages are stored as hashes. These are the account, mailbox, SSH, FTP and WebDAV passwords. It says the most exposed secrets are those "written in plain text in the files of your applications (configuration files, environment variables, third-party service keys, and database credentials), your SSH keys, and similar secrets".

The 2026-12-18 update says "in a targeted way" describes the type of data sought, and does not mean some customers were targeted more than others.

alwaysdata says it is notifying CNIL and CERT-FR and filing a criminal complaint. The bulletin gives no count of customers or secrets.

## Am I affected?

- You had an alwaysdata account between 2026-12-15 06:55 and 2026-12-16 13:30, Paris time.
- Your application files on alwaysdata held secrets in plain text: configuration files, environment variables, third-party service keys or database credentials.
- You stored SSH private keys on the host.

To list likely secret files in your account, run this over SSH on your alwaysdata account:

```bash
grep -rIlE '(API_KEY|SECRET|TOKEN|PASSWORD|DATABASE_URL)' ~/ 2>/dev/null | head -100
```

## If you are affected

alwaysdata's steps:

1. Change the password of your alwaysdata account and turn on two-factor authentication.
2. Renew the passwords of your databases, SSH and FTP accounts, and mailboxes.
3. Replace your SSH keys.
4. Change the secrets in your applications: configuration files, environment variables and keys for third-party services. The 2026-12-19 update says to renew these first.
5. Check the integrity of your files and databases for the period from 2026-12-15 06:55 to 2026-12-16 13:30.
6. If you process personal data of your own users, assess your obligations toward them.

alwaysdata says you do not need to renew alwaysdata API tokens, because it renewed them on 2026-12-17 at 12:55. Update the applications that use them.

These steps go beyond the bulletin:

- Rotate each third-party key at the provider, not only in the file. Check the provider's usage log from 2026-12-15 for calls you did not make.
- Remove the old SSH public keys from every other server and Git host that trusted them.
- See [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md) and [if your webapp was compromised](../playbooks/if-your-webapp-was-compromised.md).

## Prevention

- Give an application on shared hosting provider keys scoped to what that application needs, with spending limits where the provider offers them.
- Do not keep SSH private keys on a hosting account. Use agent forwarding or a deploy key limited to one repository.
- See [credential hygiene](../prevention/credential-hygiene.md).

## Sources

- [alwaysdata, "Security bulletin — December 15, 2026 intrusion", Nicolas Ferrari, 2026-12-18](https://help.alwaysdata.com/en/blog/2026-12-18-security-bulletin-december-15-intrusion/), read 2026-12-19 with its update of 2026-12-19 11:05 UTC+1. Single source: the vendor. Every fact above except the detection command and the steps marked as going beyond the bulletin.
- [Hacker News item 50961349](https://news.ycombinator.com/item?id=50961349), 2 points when read on 2026-12-19. Where the sweep found the bulletin.
- Not opened: the alwaysdata status page entry the bulletin mentions.
