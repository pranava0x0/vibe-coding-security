---
id: 2026-12-infomaniak-unauthorised-download-of-website-database-backups-customers-notified
title: "Infomaniak: unauthorised download of some customers' website database backups, detected 2026-12-04; affected customers emailed"
date_disclosed: 2026-12-05
last_updated: 2026-12-06
severity: medium
status: contained
ecosystems: [infomaniak, web-hosting, database, backups]
tools_affected: ["Infomaniak Web hosting and Cloud Server customers who received the 2026-12-04 email", "web applications whose database backups were held by Infomaniak"]
tags: [breach, hosting-provider, database-backups, credential-rotation, status-page]
---

## TL;DR

[Infomaniak](https://infomaniakstatus.com/en/l1jPWM4PEW/) says its security systems detected an unauthorised download of some backup copies of customers' website databases on 2026-12-04. It says fewer than 0.2 per cent of its client base are potentially affected and that it emailed them that evening. If you received the email, treat everything stored in that database as read. Infomaniak says access is blocked and the flaw is fixed.

## What happened

Infomaniak is a Swiss hosting provider. Its status notice, dated 05/12/2026 10:00 and filed under Web hosting and Cloud Server, says:

- On 2026-12-04 its security systems "detected an unauthorised download affecting some of the backup copies of our clients’ website databases".
- "Fewer than 0.2 per cent of our total client base are potentially affected."
- It "immediately blocked access, replaced the affected security keys and strengthened the protection of the backups". It says the vulnerability that led to the download "has been identified and rectified".
- Affected customers were notified by email on the evening of 2026-12-04. "If you have not received this message, your backups are not affected."
- Services were not disrupted. External specialists are part of the investigation, and further information will appear on the same page.

The notice does not say how old the backups were, which database engines were involved, or whether the download was complete. It names no flaw. The notice reached this corpus through [Hacker News item 50780816](https://news.ycombinator.com/item?id=50780816).

## Am I affected?

- Only if Infomaniak emailed you on 2026-12-04. The notice says customers without that email are not affected.
- If you were emailed, list what the site's database holds: user records, password hashes, session rows, API keys in settings tables, OAuth tokens and webhook secrets.

## If you are affected

The notice gives customers no steps. These are this file's suggestions for a database backup that someone else has read.

1. Rotate any API key, OAuth client secret, SMTP password or webhook secret stored in a database table.
2. Expire sessions and reset tokens stored in the database.
3. Require a password reset if the user table holds password hashes, and check the hash scheme the application uses.
4. Check whether you must notify your own users or a regulator. A website database usually holds personal data.
5. For a compromised site, follow [if your webapp was compromised](../playbooks/if-your-webapp-was-compromised.md).

## Prevention

- Keep secrets out of database tables where the framework allows it. See [credential hygiene](../prevention/credential-hygiene.md).
- Know which copies of your database a host keeps, and for how long.

## Sources

- [Infomaniak status: Security incident involving database backups](https://infomaniakstatus.com/en/l1jPWM4PEW/), dated 05/12/2026 10:00, read 2026-12-06.
- [Hacker News item 50780816](https://news.ycombinator.com/item?id=50780816), 2026-12-06, 2 points.
- Single source: the vendor. The customer email was not opened. No outlet coverage was found on 2026-12-06.
