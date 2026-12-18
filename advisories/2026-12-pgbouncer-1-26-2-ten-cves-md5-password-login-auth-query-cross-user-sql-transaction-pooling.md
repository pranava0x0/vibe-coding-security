---
id: 2026-12-pgbouncer-1-26-2-ten-cves-md5-password-login-auth-query-cross-user-sql-transaction-pooling
title: "PgBouncer 1.26.2 fixes ten CVEs: login with the password `md5`, empty-password SCRAM login, and SQL run as another user in transaction pooling"
date_disclosed: 2026-12-15
date_fixed: 2026-12-15
last_updated: 2026-12-18
severity: critical
status: patched
ecosystems: [postgresql, pgbouncer, self-hosted, docker, database]
tools_affected: ["PgBouncer before 1.26.2", "PgBouncer with `auth_query` (CVE-2026-145678, CVE-2026-145682)", "PgBouncer in transaction or statement pooling mode (CVE-2026-145683)", "PgBouncer with `auth_type = scram-sha-256` and password-less users (CVE-2026-145680)", "container images and managed PostgreSQL setups that bundle PgBouncer"]
tags: [cve, pgbouncer, postgresql, connection-pooler, authentication-bypass, privilege-escalation, denial-of-service, security-release]
---

## TL;DR

[PgBouncer 1.26.2](https://www.pgbouncer.org/changelog.html#pgbouncer-126x), released 2026-12-15, fixes ten CVEs. Five let a client log in or run SQL as a user it should not be. With `auth_query`, an unauthenticated attacker who knew the name of a role with an expired or missing password could log in with the password `md5` (CVE-2026-145678). The PostgreSQL CNA scores seven of the ten 8.4 or higher. Upgrade to 1.26.2.

## What happened

The changelog entry for 1.26.2 lists ten fixes under Security. The ten CVE records were published on 2026-12-16 by the PostgreSQL CNA. Each references only the changelog.

| CVE | CNA score | Record range | Condition in the changelog |
|---|---|---|---|
| [CVE-2026-145683](https://cveawg.mitre.org/api/cve/CVE-2026-145683) | 9.9 | before 1.26.2 | Transaction or statement pooling. "A client with a single valid login could use this to execute SQL as another user, in another database. The default session pooling mode is not affected." |
| [CVE-2026-145679](https://cveawg.mitre.org/api/cve/CVE-2026-145679) | 9.8 | 1.25.0 to before 1.26.2 | `auth_type = hba` and an HBA file with `ldap` rules for non-replication connections. An unauthenticated client could log in "as any user that has no entry in `auth_file`". |
| [CVE-2026-145680](https://cveawg.mitre.org/api/cve/CVE-2026-145680) | 9.8 | before 1.26.2 | `auth_type = scram-sha-256` and a user whose stored password is empty. That includes users in `auth_file` without a password and users removed from `auth_file` followed by a reload. |
| [CVE-2026-145678](https://cveawg.mitre.org/api/cve/CVE-2026-145678) | 9.1 | 1.6.0 to before 1.26.2 | `auth_query` returns a NULL password. "With the default `auth_query`, this happens for roles whose password has expired", and with any `auth_query` for roles that have no password. |
| [CVE-2026-145682](https://cveawg.mitre.org/api/cve/CVE-2026-145682) | 8.8 | before 1.26.2 | `auth_query` with `plain`, `trust`, `cert` or `peer` authentication. A client's queries "would run with the privileges of `auth_user`". The `md5`, `scram-sha-256` and `pam` methods are not affected. |
| [CVE-2026-145681](https://cveawg.mitre.org/api/cve/CVE-2026-145681) | 8.5 | 1.21.0 to before 1.26.2 | Prepared statement support (`max_prepared_statements`) enabled, and an out-of-memory error while handling a `Parse` message |
| CVE-2026-145684 | 8.4 | before 1.26.2 | A database is killed with `KILL` or removed from the configuration and reloaded while a client waits. Use-after-free and a possible crash. |
| CVE-2026-145686 | 7.5 | before 1.26.2 | Clear-text password authentication for users whose stored password is a SCRAM secret. An unauthenticated client could make PgBouncer unresponsive for all clients. |
| CVE-2026-145685 | 5.9 | 1.25.2 to before 1.26.2 | "A malicious backend" that sends a long SCRAM nonce. The changelog calls the 1.25.2 fix for CVE-2026-6665 incomplete. |
| CVE-2026-145687 | 5.9 | 1.23.0 to before 1.26.2 | `log_connections` enabled, which the changelog calls the default. An unauthenticated client could make PgBouncer read freed memory and possibly crash. |

The changelog says CVE-2026-145678 affects `plain`, `md5` and `scram-sha-256` authentication and "defeats the fix for CVE-2025-2291". The changelog entry for 1.24.1 says that before the CVE-2025-2291 fix PgBouncer "did not take into account" the `VALID UNTIL` attribute.

## Am I affected?

- You run PgBouncer below 1.26.2. Check the version on every pooler, including sidecar containers and the copy a managed PostgreSQL setup or Helm chart installs.
- CVE-2026-145678: `auth_user` and `auth_query` are in use, and PostgreSQL has a login role with `VALID UNTIL` in the past or with no password.
- CVE-2026-145683: `pool_mode` is `transaction` or `statement` for any pool, and more than one database user connects through the pooler.
- CVE-2026-145680: `auth_type = scram-sha-256` and `auth_file` holds a user with no password.
- CVE-2026-145679: `auth_type = hba` with `ldap` rules.
- A managed database provider runs its own pooler build. No provider page was read.

## If you are affected

1. Upgrade to PgBouncer 1.26.2 and restart it.
2. Until then, four CVE records list a workaround. CVE-2026-145683: "Use session pooling mode". CVE-2026-145682: "Use md5, scram-sha-256, or pam authentication for users looked up via auth_query". CVE-2026-145681: "Set max_prepared_statements = 0". CVE-2026-145687: "Set log_connections = 0".
3. The records for the three login flaws list no workaround. As this file's suggestions from the changelog's conditions: give every role that `auth_query` can return a valid password or remove its login right, and remove password-less entries from `auth_file`.
4. Keep the pooler's port reachable only from your application hosts.
5. If a role with an expired password could have been reached from an untrusted network, review PostgreSQL logs for sessions by that role and rotate what the role could read. See [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md).

## Prevention

- Drop or lock roles you no longer use instead of letting their passwords expire.
- Give each application its own database role with the least privilege it needs. A pooler flaw that swaps users then reaches less.
- Earlier database release: [PostgreSQL November 12 release](2026-11-postgresql-november-12-release-52-cves-type-confusion-code-execution-cve-2026-6460-fixed-18-7.md).

## Sources

- [PgBouncer changelog, 1.26.x](https://www.pgbouncer.org/changelog.html#pgbouncer-126x), entry "2026-12-15 - PgBouncer 1.26.2", read 2026-12-18. The ten ids were counted in code.
- CVE Services records CVE-2026-145678 to CVE-2026-145687 (CNA: PostgreSQL), published 2026-12-16, read 2026-12-18. Six are linked in the table.
- Hacker News item 50928992 (293 points) linked the changelog. The thread was not read.
- Single source: the vendor, with its CNA records.
