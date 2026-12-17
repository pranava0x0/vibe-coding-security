---
id: 2026-12-php-december-17-security-release-15-cves-mod-php-memory-corruption-shell-and-mysql-escaping-fixed-8-5-14
title: "PHP 8.6.1, 8.5.14, 8.4.29, 8.3.38 and 8.2.37 fix 15 CVEs, five scored critical: mod_php memory corruption, shell and MySQL escaping bypasses"
date_disclosed: 2026-12-17
date_fixed: 2026-12-17
last_updated: 2026-12-17
severity: high
status: patched
ecosystems: [php, self-hosted, web-server, docker]
tools_affected: ["PHP 8.6 before 8.6.1", "PHP 8.5 before 8.5.14", "PHP 8.4 before 8.4.29", "PHP 8.3 before 8.3.38", "PHP before 8.2.37", "Apache with mod_php (apache2handler)", "MySQL connections that use the gb18030 character set"]
tags: [cve, php, mod-php, apache, use-after-free, command-injection, sql-injection, opcache-jit, security-release]
---

## TL;DR

[PHP released](https://www.php.net/archive/2026.php) 8.6.1, 8.5.14, 8.4.29, 8.3.38 and 8.2.37 on 2026-12-17. The [changelog](https://www.php.net/ChangeLog-8.php) lists 15 CVEs for each version, and the PHP CNA scores five of them critical. The project's notice of 2026-12-16 says "The issues rated CRITICAL require either non-default configuration or uncommon setups." Two need PHP running inside Apache, two need a legacy character set, and one needs the OPcache JIT. Upgrade to the fixed release on your line.

## What happened

All 15 CNA records, published 2026-12-17, give the same range: before 8.2.37, 8.3 before 8.3.38, 8.4 before 8.4.29, 8.5 before 8.5.14 and 8.6 before 8.6.1.

| CVE | CNA score (CVSS 4.0) | Record title | Condition in the record |
|---|---|---|---|
| [CVE-2026-151070](https://cveawg.mitre.org/api/cve/CVE-2026-151070) | 9.3 | MySQL string escaping bypass with the gb18030 charset can lead to SQL injection | The connection uses gb18030. "Statements prepared on the server and other connection character sets are not affected." |
| [CVE-2026-151113](https://cveawg.mitre.org/api/cve/CVE-2026-151113) | 9.2 | PHP Apache module use-after-free during internal redirects | PHP runs as an Apache module and "a local ErrorDocument 400 is handled by PHP". "PHP-FPM and PHP-CGI are not affected." |
| [CVE-2026-150630](https://cveawg.mitre.org/api/cve/CVE-2026-150630) | 9.2 | PHP Apache module memory corruption after an included script is aborted | PHP runs as an Apache module and a script is included through `virtual()` or a server-side include |
| [CVE-2026-128988](https://cveawg.mitre.org/api/cve/CVE-2026-128988) | 9.2 | Shell escaping bypass with legacy charsets can lead to command injection | A charset "such as GBK, GB18030, Big5 or Shift_JIS" is set for PHP or the shell, or Windows uses a double-byte ANSI code page |
| [CVE-2026-150691](https://cveawg.mitre.org/api/cve/CVE-2026-150691) | 9.2 | JIT memory corruption after a process is terminated during a compilation | "The JIT has to be enabled, which is not the default, and an attacker cannot cause the termination directly." |
| CVE-2026-150185 | 8.7 | Stale multibyte state in shell escaping can hang requests on ZTS builds | Thread-safe builds, after the application selects a multibyte locale |
| CVE-2024-8928 | 8.7 | Temporary files left behind by aborted requests can fill the disk | CGI, FPM and LiteSpeed. "Uploads require file_uploads, which is enabled by default." |
| CVE-2026-150739 | 8.2 | Unbounded loop in DateTimeZone::getTransitions() can lead to denial of service | Not read past the title |
| CVE-2026-151112 | 6.9 | PDO Firebird BLOB fetch can return uninitialized memory | Not read past the title |
| CVE-2026-151083 | 6.9 | Mysqlnd over-reads in greeting and column definition packets | Not read past the title |
| CVE-2026-151056 | 6.9 | SOAP WSDL schema group references resolved without a depth limit can crash PHP | Not read past the title |
| CVE-2026-151055 | 6.9 | SOAP WSDL schema attribute that refers to itself can crash PHP | Not read past the title |
| CVE-2026-150728 | 6.3 | Session files handler leaks path existence in strict mode | Not read past the title |
| CVE-2026-150690 | 6.3 | OPcache shared cache type confusion can crash PHP workers | Concurrent requests while uncached scripts load |
| CVE-2026-150387 | 5.3 | PHP-FPM sample status page XSS via status values inserted as HTML | The sample `status.html` page is served |

The count by CNA severity is five critical, three high and seven medium.

CVE-2026-151113 is the one the record describes as reachable without an account: "an unauthenticated remote attacker can trigger this with a chunked multipart request with malformed framing sent to any PHP script, which can crash the worker and may allow arbitrary code execution".

CVE-2026-128988 covers `escapeshellcmd()`, `escapeshellarg()` and the fifth argument of `mail()`. CVE-2026-151070 covers `mysqli_real_escape_string()`, `PDO::quote()` and PDO_MySQL emulated prepared statements, which the record calls the default.

[The Hacker News](https://thehackernews.com/2026/12/php-patches-four-potential-rce-flaws.html) wrote on 2026-12-17 that none of the advisories report attacks. It also reports that a copy of `status.html` placed in a document root is not replaced by the upgrade, and that PHP 8.2 leaves security support on 2026-12-31.

## Am I affected?

- You run PHP below the fixed version on your line: 8.6.1, 8.5.14, 8.4.29, 8.3.38 or 8.2.37.
- For the two Apache flaws: PHP is loaded as an Apache module. PHP-FPM and PHP-CGI setups are outside both records.
- For the escaping flaws: the application or its shell runs under a GBK, GB18030, Big5 or Shift_JIS locale, or a MySQL connection sets the gb18030 character set.
- For the JIT flaw: the OPcache JIT is enabled.
- Container images and platform PHP runtimes carry their own PHP build. Check the image tag or the platform's runtime version.

## If you are affected

1. Upgrade to 8.6.1, 8.5.14, 8.4.29, 8.3.38 or 8.2.37, and rebuild images that bundle PHP.
2. If you cannot upgrade yet, The Hacker News lists one measure per flaw from the advisories. Use built-in or static Apache error pages (`ErrorDocument 400 default`). Avoid `virtual()` and server-side includes while PHP is running. Keep PHP and the shell on a C or UTF-8 locale. Move MySQL connections to utf8mb4 or server-side prepared statements. Leave the JIT off.
3. If you copied the PHP-FPM sample `status.html` into a document root, replace that copy by hand.
4. Plan the move off PHP 8.2 before 2026-12-31.

## Prevention

- Run PHP behind PHP-FPM instead of inside the Apache worker where you have the choice.
- Use utf8mb4 and server-side prepared statements for MySQL.
- Pass arguments to subprocesses as an array where the API allows it, so no shell parses them.

## Sources

- [PHP news archive 2026](https://www.php.net/archive/2026.php), entries of 2026-12-16 (advance notice) and 2026-12-17 (release), read 2026-12-17.
- [PHP 8 ChangeLog](https://www.php.net/ChangeLog-8.php), versions 8.6.1, 8.5.14, 8.4.29, 8.3.38 and 8.2.37, read 2026-12-17. The 15 ids were counted in code per version.
- CVE Services records for all 15 ids (CNA: PHP Group), read 2026-12-17. Five are linked in the table.
- [The Hacker News, 2026-12-17](https://thehackernews.com/2026/12/php-patches-four-potential-rce-flaws.html).
- The `php/php-src` advisory pages the records reference were not opened.
- Earlier release: [PHP November 19 security release](2026-11-php-november-19-security-release-eight-cves-fpm-request-smuggling-session-code-execution-fixed-8-5-13.md).
