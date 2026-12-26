---
id: 2026-12-adminer-pre-auth-code-execution-pdo-pgsql-ghsa-ppcf-545x-q33p-fixed-6-3-4-docker-image-6-3-2
title: "Adminer through 6.3.3: code execution from the login page without an account (GHSA-ppcf-545x-q33p); fixed in 6.3.4, Docker image still 6.3.2"
date_disclosed: 2026-12-25
last_updated: 2026-12-26
severity: critical
status: mitigated
ecosystems: [php, composer, docker]
tools_affected: ["Adminer (vrana/adminer) 6.3.3 and older, with the PHP pdo_pgsql driver installed", "Docker official image adminer, every tag when read on 2026-12-26", "docker-compose development stacks that include an adminer service"]
tags: [adminer, pre-auth, remote-code-execution, database-admin, docker-official-image, no-cve, image-not-updated]
---

## TL;DR

Adminer 6.3.3 and older lets anyone who can open its login page run code on the web server when PHP has the `pdo_pgsql` driver. [The maintainer's advisory GHSA-ppcf-545x-q33p](https://github.com/vrana/adminer/security/advisories/GHSA-ppcf-545x-q33p) of 2026-12-25 rates it 9.8. Adminer 6.3.4 fixes it, and the Docker official image was still 6.3.2 when read on 2026-12-26 at 15:09 UTC. The advisory has no CVE id, so scanners keyed on CVE will not flag it. Replace the file with 6.3.4, or take the container off any network an untrusted client can reach.

## What happened

| Fact | Value | Source |
|---|---|---|
| Affected | `vrana/adminer` 6.3.3 and older | vendor advisory, Packagist PKSA-spqx-vywz-bqz9 |
| Fixed | 6.3.4, Packagist 2026-12-25 10:14 UTC | Packagist, adminer.org |
| Score | 9.8, `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`, the maintainer's | vendor advisory |
| CVE | "None known" when read on 2026-12-26 | vendor advisory |
| Reporter | thecasual | vendor advisory |

The advisory lists four conditions:

- PHP has the `pdo_pgsql` driver. Which database you use Adminer for does not matter.
- The web server can open a connection to a host the attacker controls.
- A temporary directory is not mounted `noexec`.
- OpenSSL 3.x with engine support is present.

The advisory says the password check runs after the database connection, so a strong database password does not stop it. It says the `login-ip` plugin did not stop it in the reporter's tests.

The advisory says "The official Docker image is affected as published." It reports tests on the 6.3.3, 6.3.2, 5.4.2 and 5.0.6 images, and on Debian 13 with Apache and with nginx and PHP-FPM.

Docker image state, read 2026-12-26 at 15:09 UTC:

| Channel | What it showed |
|---|---|
| Docker Hub tag API, `library/adminer` | `latest`, `6` and `standalone` last pushed 2026-12-21. Newest version tag 6.3.2 |
| [`docker-library/official-images` file for adminer](https://github.com/docker-library/official-images/blob/master/library/adminer) | `latest` and `6` map to 6.3.2. `5` maps to 5.5.1 |

Both mapped versions are inside the affected range. [The Hacker News](https://thehackernews.com/2026/12/adminer-fixes-critical-pre-auth-rce.html) reported on 2026-12-25 that `latest` still mapped to 6.3.2 in the tag listing and the build manifest. It said the project listed no fixed 5.x release, and that no attacks on real installations had been publicly reported at publication.

Code runs as the web server's account. The advisory says that in the Docker image this account owns the web directory, so an attacker could change Adminer and collect database logins typed into it.

Adminer 6.3.4 also fixes GHSA-g58q-jvwr-x3pg, rated high on Packagist: importing a database dump can run text from a table row as the administrator's SQL on MySQL and MariaDB, in 4.8.1 through 6.3.3. That advisory page was not opened.

## Am I affected?

- `grep -rn "adminer" docker-compose*.yml compose*.yml` finds an `adminer` service, or `docker ps --filter ancestor=adminer` lists a container.
- A web root holds an `adminer*.php` file. The version is on its login page. Look for old copies under other names.
- `php -m | grep pdo_pgsql` on the host, or inside the container, prints the driver.
- The login page is reachable from the internet, or from a network with untrusted clients.
- The advisory says an attempt shows in the access log as a `db=` parameter containing `%00` with `sslkey` in the `username` parameter.

## If you are affected

1. File install: replace the PHP file with 6.3.4 from [adminer.org](https://www.adminer.org/en/) and delete old copies.
2. Docker: stop the container, or bind its port to `127.0.0.1` only, until a 6.3.4 tag exists. The `latest` tag on 2026-12-26 was still 6.3.2. After a new tag appears, recreate the container and check the version on the login page.
3. Until then, the advisory lists two untested options: HTTP authentication in front of Adminer, and refusing requests with `%00` in the query string.
4. If the login page was exposed and the access log shows the pattern above, compare the deployed files with a clean copy, or rebuild the container. Then change the database passwords that were typed into that Adminer. This step is this file's advice, drawn from the advisory's impact text.

See [if your web app was compromised](../playbooks/if-your-webapp-was-compromised.md).

## Prevention

- Do not publish a database admin tool's port. In compose files, bind it to `127.0.0.1` or leave it out of the production profile.
- Remove the `adminer` service from stacks an agent generated if nobody uses it.
- Track the vendor's advisory tab. Packagist's API lists five advisories for the package dated 2026-11-20 or later. The CVE field is empty on all five.

## Sources

- [vrana/adminer advisory GHSA-ppcf-545x-q33p](https://github.com/vrana/adminer/security/advisories/GHSA-ppcf-545x-q33p), published 2026-12-25, read 2026-12-26. Its proof-of-concept section is not reproduced here.
- [Packagist security advisories API for `vrana/adminer`](https://packagist.org/api/security-advisories/?packages[]=vrana/adminer) and [the package's version list](https://repo.packagist.org/p2/vrana/adminer.json), read 2026-12-26.
- [adminer.org](https://www.adminer.org/en/), read 2026-12-26: "v 6.3.4, 2026-12-25".
- Docker Hub tag API for `library/adminer` and the [`docker-library/official-images` adminer file](https://github.com/docker-library/official-images/blob/master/library/adminer), read 2026-12-26 at 15:09 UTC.
- [The Hacker News, "Adminer Fixes Critical Pre-Auth RCE Flaw, But Official Docker Image Still Ships Vulnerable Version"](https://thehackernews.com/2026/12/adminer-fixes-critical-pre-auth-rce.html), 2026-12-25.
- OSV had no record for GHSA-ppcf-545x-q33p when queried on 2026-12-26.
