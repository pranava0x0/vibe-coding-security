---
id: 2026-12-coder-december-1-three-advisories-first-user-setup-race-extra-owner-fixed-2-39-5
title: "Coder: three advisories on 2026-12-01; a first-user setup race lets an unauthenticated caller create a second owner (8.1); fixed 2.39.5"
date_disclosed: 2026-12-01
last_updated: 2026-12-21
severity: high
status: patched
ecosystems: [coder, go, cloud-dev-environment]
tools_affected: ["Coder (github.com/coder/coder/v2) before 2.39.5, 2.38.11, 2.37.15, 2.34.22 and 2.29.30", "new or reinitialized Coder deployments reachable before the first user exists", "end-of-life Coder lines 2.30 to 2.33, 2.35 and 2.36 (no patch)"]
tags: [coder, ghsa-batch, cloud-dev-environment, race-condition, first-user-setup, csrf, ssh-config, no-cve, patched]
---

## TL;DR
Coder published three advisories on 2026-12-01, none with a CVE. The High one, [GHSA-x9fv-q3m2-9q9h](https://github.com/coder/coder/security/advisories/GHSA-x9fv-q3m2-9q9h), lets an unauthenticated caller who reaches a new deployment during first-user setup create a second site owner. Releases 2.39.5, 2.38.11, 2.37.15, 2.34.22 and 2.29.30 fix it. If you set up a deployment on an older version, list its owner accounts.

## What happened

[The vendor tab](https://github.com/coder/coder/security/advisories) showed three rows dated 2026-12-01 when read that day. All three pages print "No known CVE". Earlier rows are in [the November file](2026-11-coder-november-seven-advisories-aws-iam-database-password-in-api-errors-cli-session-token.md).

| GHSA | Vendor score | What it is | Patched |
|---|---|---|---|
| GHSA-x9fv-q3m2-9q9h | 8.1 High | Concurrent first-user requests each create an owner | 2.39.5, 2.38.11, 2.37.15, 2.34.22, 2.29.30 |
| [GHSA-9632-c46p-9xhm](https://github.com/coder/coder/security/advisories/GHSA-9632-c46p-9xhm) | 5.9 Moderate | Repeated slashes in the request path skip CSRF protection | 2.37.15, 2.34.22, 2.29.30. Affected ranges start at 2.20.0 and end before 2.37.15 |
| [GHSA-9c6q-59rp-6fcm](https://github.com/coder/coder/security/advisories/GHSA-9c6q-59rp-6fcm) | 5.9 Moderate | An administrator-set SSH hostname prefix of `*` makes `coder config-ssh` apply Coder's SSH options to every host | 2.39.5, 2.38.11, 2.37.15, 2.34.22, 2.29.30 |

The Go module proxy dates the five patched releases 2026-11-24 and 2026-11-25.

First-user setup race:

- Only a deployment with no users is affected. The caller must reach the server during setup and send requests while the administrator does.
- The GitHub and OIDC first sign-in path had the same race, even with signups disabled.
- The administrator's setup still succeeds, so the advisory says the extra owner can go unnoticed.

CSRF bypass:

- The attacker must control a page on the deployment's site, such as a workspace app or shared port, and a signed-in user must open it.
- The browser can then send POST requests to API routes as that user. The attacker cannot read the responses.
- A deployment started with `--samesite-auth-cookie none` can be attacked from any website.
- The advisory says this is separate from GHSA-jvgx-787p-cfmg. A deployment upgraded for that advisory still needs one of the versions above.

SSH prefix:

- Only a deployment administrator can set the prefix, and a user must then run `coder config-ssh`.
- With the prefix `*`, host key checking is off for all of that user's SSH connections, and they route through Coder's proxy command.

All three advisories say lines 2.30 to 2.33, 2.35 and 2.36 are end-of-life and get no patch.

## Am I affected?

Check the deployment's version. Below the patched release on your line: yes.

For the setup race, the advisory suggests `GET /api/v2/users?q=role:owner` to list owners, and a review of the audit log around setup time.

For the SSH prefix, check that the Coder section of `~/.ssh/config` has no `Host **` line.

## If you are affected

1. Upgrade to 2.39.5, 2.38.11, 2.37.15, 2.34.22 or 2.29.30, or later on the same line. On an end-of-life line, move to a supported one.
2. Remove any owner you do not recognise. The advisory says to rotate any credentials or secrets that owner could have read.
3. For a new deployment, create the first admin with `coder server create-admin-user` before exposing the server, or keep it off untrusted networks until the first user exists.
4. Until you upgrade, the vendor's CSRF workaround is to reject request paths containing `//` at the reverse proxy.

## Prevention

- Finish first-user setup before a control plane is reachable from any network you do not trust.
- See [credential hygiene](../prevention/credential-hygiene.md) for limiting what one owner account can read.

## Update 2026-12-04: four more advisories, one Moderate

Coder's tab showed four advisories dated 2026-12-04, none with a CVE. One is Moderate and three are Low.

[GHSA-r3vq-3m7g-cww5](https://github.com/coder/coder/security/advisories/GHSA-r3vq-3m7g-cww5), Moderate, CVSS 3.1 5.4: the workspace agent API did not check whether the workspace owner was suspended. A suspended user with a shell in a workspace that was still running could keep fetching their Coder-managed Git SSH private key and refreshed external auth tokens, such as GitHub tokens. The advisory says they "gained no access beyond what they had before suspension".

Affected: below 2.34.9, 2.35.0 to below 2.35.7, and 2.36.0 to below 2.36.4. The advisory says the fix is also in 2.37.0, 2.38.0, 2.39.0 and 2.40.0, and that lines 2.29 through 2.33 are end of life and get no patch. A deployment on 2.39.5 for the 2026-12-01 advisories is past this one.

Coder's workaround: when suspending a user, also stop their running workspaces, and revoke or rotate their Git SSH key and external auth tokens.

The three Low rows were not opened. Their titles are "Markdown in user-supplied values lets users add links to notifications" (GHSA-f7wq-hp5c-37ff), "Rate limits bypassed by repeated slashes in the request path" (GHSA-2pqm-6qq9-h4qp) and "Open redirect in GitHub device flow sign-in via the `redirect` parameter" (GHSA-xrxh-8542-73g6).

## Update 2026-12-21: CVE-2026-156158 for the suspended-user advisory

VulnCheck published [CVE-2026-156158](https://cveawg.mitre.org/api/cve/CVE-2026-156158) on 2026-12-19 for GHSA-r3vq-3m7g-cww5. The record's ranges are before 2.34.9, 2.35.x before 2.35.7, and 2.36.x before 2.36.4. VulnCheck scores it 5.3 (CVSS 4.0) and 5.4 (CVSS 3.1). An install on 2.39.5 or later is past these ranges.

## Sources

- [CVE-2026-156158](https://cveawg.mitre.org/api/cve/CVE-2026-156158), VulnCheck, published 2026-12-19, read 2026-12-21.
- [Coder advisory tab](https://github.com/coder/coder/security/advisories): page 1, read 2026-12-01.
- [GHSA-x9fv-q3m2-9q9h](https://github.com/coder/coder/security/advisories/GHSA-x9fv-q3m2-9q9h), [GHSA-9632-c46p-9xhm](https://github.com/coder/coder/security/advisories/GHSA-9632-c46p-9xhm) and [GHSA-9c6q-59rp-6fcm](https://github.com/coder/coder/security/advisories/GHSA-9c6q-59rp-6fcm): ranges, preconditions, workarounds. Each was read through a summarizing fetch, so this file paraphrases them.
- [Go module proxy, v2.39.5](https://proxy.golang.org/github.com/coder/coder/v2/@v/v2.39.5.info): release times for the five patched versions.
- [GHSA-r3vq-3m7g-cww5](https://github.com/coder/coder/security/advisories/GHSA-r3vq-3m7g-cww5) and [Coder's advisory tab](https://github.com/coder/coder/security/advisories), read 2026-12-04.
