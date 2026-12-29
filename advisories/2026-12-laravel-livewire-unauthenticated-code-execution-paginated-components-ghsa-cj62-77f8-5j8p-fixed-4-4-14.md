---
id: 2026-12-laravel-livewire-unauthenticated-code-execution-paginated-components-ghsa-cj62-77f8-5j8p-fixed-4-4-14
title: "Livewire 4.3.2 through 4.4.13: unauthenticated code execution through paginated components (GHSA-cj62-77f8-5j8p, no CVE); fixed in 4.4.14"
date_disclosed: 2026-12-29
last_updated: 2026-12-29
severity: critical
status: patched
ecosystems: [php, composer, laravel, livewire, web-framework]
tools_affected: ["livewire/livewire (Composer) 4.3.2 through 4.4.13", "Laravel applications with a reachable Livewire component that uses the WithPagination trait"]
tags: [no-cve, laravel, livewire, rce, unauthenticated, web-framework, app-key, patched]
---

## TL;DR

Livewire 4.3.2 through 4.4.13 lets an unauthenticated attacker run PHP code on the server when the application has a reachable component that uses the `WithPagination` trait, per [the vendor advisory](https://github.com/livewire/livewire/security/advisories/GHSA-cj62-77f8-5j8p). The advisory is rated Critical and has no CVE, so CVE-keyed scanners do not flag it. Upgrade `livewire/livewire` to 4.4.14, published on 2026-12-29. If the application may have been targeted before the upgrade, rotate `APP_KEY` and the credentials in its configuration.

## What happened

The advisory, published 2026-12-29, gives the affected range as `>= 4.3.2, < 4.4.14` and the patched version as 4.4.14. It prints "No known CVE" and no CVSS score. Packagist's advisory API lists the same range and dates the report 2026-12-29.

[The Hacker News](https://thehackernews.com/2026/12/laravel-livewire-patches-critical-flaw.html) quotes the advisory: "Using classes that ship with Laravel, this can expose the application's APP_KEY and configuration, read database records, and execute arbitrary PHP code on the server."

Conditions the advisory states, read through a summarizing fetch:

- An attacker can reach any Livewire component that uses the `WithPagination` trait, including components behind open registration.
- No special configuration is needed, and applications in production mode are affected.
- Livewire 3.x and 4.0.0 through 4.3.1 are not affected.
- There is no workaround other than upgrading.

The Hacker News says Livewire makes no mention of exploitation.

Packagist dates v4.4.14 2026-12-29 and v4.4.13 2026-12-14.

## Am I affected?

```bash
composer show livewire/livewire | grep -E '^versions'
grep -rn "WithPagination" app/ resources/ 2>/dev/null
```

- `livewire/livewire` 4.3.2 through 4.4.13, and at least one component uses `WithPagination`.
- A component behind a login counts if anyone can register.

## If you are affected

1. Run `composer update livewire/livewire` and confirm 4.4.14 or later.
2. If the application was reachable on an affected version and may have been targeted, rotate `APP_KEY` and the database, mail and third-party credentials in its configuration. This is the advisory's instruction.
3. Rotating `APP_KEY` invalidates sessions and encrypted values. Plan for re-encryption of stored encrypted fields.
4. For signs of compromise, see [if your webapp was compromised](../playbooks/if-your-webapp-was-compromised.md).

## Prevention

- Add the Packagist advisory feed or `composer audit` to CI. It lists advisories that have no CVE.
- Keep `APP_KEY` and service credentials out of the repository. See [credential hygiene](../prevention/credential-hygiene.md).

## Sources

- [Livewire advisory GHSA-cj62-77f8-5j8p](https://github.com/livewire/livewire/security/advisories/GHSA-cj62-77f8-5j8p), 2026-12-29, read once through a summarizing fetch. Single source: the vendor.
- Packagist security-advisories API and package metadata for `livewire/livewire`, read 2026-12-29.
- [The Hacker News](https://thehackernews.com/2026/12/laravel-livewire-patches-critical-flaw.html), 2026-12-29.
- OSV had no record for the id on 2026-12-29.
