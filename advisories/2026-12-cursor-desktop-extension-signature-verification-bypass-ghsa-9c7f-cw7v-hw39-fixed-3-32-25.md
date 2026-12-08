---
id: 2026-12-cursor-desktop-extension-signature-verification-bypass-ghsa-9c7f-cw7v-hw39-fixed-3-32-25
title: "Cursor Desktop: extension signature verification not consistently enforced for sideloaded extensions (GHSA-9c7f-cw7v-hw39); fixed in 3.32.25"
date_disclosed: 2026-12-04
last_updated: 2026-12-08
severity: high
status: patched
ecosystems: [cursor, vscode, extensions]
tools_affected: ["Cursor Desktop below 3.32.25", "extensions installed from outside Cursor's official marketplace"]
tags: [cursor, extensions, signature-verification, code-execution, no-cve, vendor-advisory]
---

## TL;DR

[Cursor advisory GHSA-9c7f-cw7v-hw39](https://github.com/cursor/cursor/security/advisories/GHSA-9c7f-cw7v-hw39) says Cursor Desktop below 3.32.25 did not consistently enforce extension signature verification, when enabled, for extensions installed from outside the official marketplace. The page says a malicious extension installed that way "could execute code with the user's privileges". Cursor rates it High, 7.8. Update to 3.32.25 or later. The advisory has no CVE.

## What happened

The advisory is dated 2026-12-04 on Cursor's tab. It was read through a summarizing fetch on 2026-12-08, so this section paraphrases it except for the short quotations.

| Field | Advisory |
|---|---|
| Affected | below 3.32.25 |
| Patched | 3.32.25 |
| Score | CVSS 3.1 7.8, `AV:L/AC:L/PR:N/UI:R/S:U/C:H/I:H/A:H` |
| Weakness | CWE-347, improper verification of a cryptographic signature |
| CVE | "No known CVE" |
| Credit | none listed |

The page says: "In affected Cursor versions, signature verification, when enabled, was not consistently enforced". The two conditions it states are that signature verification is enabled and that the extension comes from outside the official marketplace. It lists no workaround.

The advisory does not say how an extension reaches the user. It names no extension and reports no exploitation.

OSV had no record for the id on 2026-12-08. No Cursor release channel was read for this file, so the 3.32.25 release date is not stated here.

This corpus holds an earlier incident on the same surface: [a compromised extension version on the Cursor Marketplace](2026-10-claude-code-extension-2-1-313-cursor-marketplace-remove-and-rotate.md). No source links the two.

## Am I affected?

- Check the installed Cursor version. Below 3.32.25 is affected.
- You meet the advisory's conditions if signature verification is enabled and you install extensions from outside Cursor's marketplace. An extension file someone sent you is one such case.
- Review the installed extension list for anything you did not install from the marketplace.

## If you are affected

1. Update Cursor to 3.32.25 or later.
2. Remove extensions that came from outside the marketplace unless you can confirm their publisher.
3. If an extension you cannot account for ran, rotate the credentials on that machine. See [if your local AI agent was exploited](../playbooks/if-your-local-ai-agent-was-exploited.md).

## Prevention

- Install extensions only from the marketplace your editor is configured for, and pin the ones a team depends on.
- Do not let a coding agent install an extension from a file or a URL without review.
- See [package vetting checklist](../prevention/package-vetting-checklist.md).

## Sources

- [GHSA-9c7f-cw7v-hw39](https://github.com/cursor/cursor/security/advisories/GHSA-9c7f-cw7v-hw39), Cursor, 2026-12-04, read 2026-12-08. Single source: the vendor.
- [Cursor advisory tab](https://github.com/cursor/cursor/security/advisories), page 1, read 2026-12-08. This is the only row dated after 2026-07-14.
- `api.osv.dev`, queried 2026-12-08, no record.
