---
id: 2026-12-convex-fifteen-vendor-advisories-auth-v1-account-takeover-cli-local-code-execution-helpers
title: "Convex: 15 vendor advisories since August, five Critical in Auth v1; upgrade `@convex-dev/auth` to 0.0.100, `convex` to 1.48.0, `convex-helpers` to 0.1.132"
date_disclosed: 2026-12-09
date_fixed: 2026-12-09
last_updated: 2026-12-12
severity: critical
status: patched
ecosystems: [npm, convex, auth, javascript]
tools_affected: ["npm `@convex-dev/auth` 0.0.25 through 0.0.99 (Convex Auth v1)", "npm `convex` 1.15.0 through 1.47.0, local and anonymous deployments, including agent mode", "npm `convex-helpers` 0.1.64 through 0.1.131", "coding agents that run `npx convex dev` with `CONVEX_AGENT_MODE=anonymous`"]
tags: [convex, auth-sdk, account-takeover, brute-force, incomplete-fix, dns-rebinding, local-dev-server, agent-mode, row-level-security, vendor-tab-trickle, database-date-vs-vendor-date]
---

## TL;DR

Convex's three advisory tabs held 15 advisories on 2026-12-12, published between 2026-08-18 and 2026-12-09. Five are Critical account takeovers in Convex Auth v1. [GHSA-jrf4-9rqv-jq54](https://github.com/get-convex/convex-auth/security/advisories/GHSA-jrf4-9rqv-jq54) says the earlier fix in 0.0.98 and 0.0.99 is incomplete, so upgrade `@convex-dev/auth` to 0.0.100 or to 2.x and redeploy. Three High advisories let a web page run code on a developer's computer through a local or anonymous `npx convex dev` deployment, fixed in `convex` 1.48.0. Upgrade `convex-helpers` to 0.1.132 or later.

## What happened

The GitHub Advisory Database listed five of these rows on 2026-12-11 and 2026-12-12. The vendor tabs date them earlier and hold ten more. Counts by severity across the 15 rows: five Critical, six High, four Moderate. The five vendor pages read show no CVE id.

### Convex Auth v1, npm `@convex-dev/auth`

| Advisory | Vendor date | Severity | Affected | Patched | Needs |
|---|---|---|---|---|---|
| [GHSA-jrf4-9rqv-jq54](https://github.com/get-convex/convex-auth/security/advisories/GHSA-jrf4-9rqv-jq54) | 2026-12-09 | Critical 9.3 | 0.0.97 to before 0.0.100 | 0.0.100 | email or phone codes, plus conditions the vendor withholds for 30 days |
| [GHSA-2rvq-qw9x-f762](https://github.com/get-convex/convex-auth/security/advisories/GHSA-2rvq-qw9x-f762) | 2026-12-09 | Critical 9.3 | before 0.0.100 | 0.0.100 | `Password` with `verify` or `reset`, and a `profile` function that changes the email |
| GHSA-m367-7cq4-92jj | 2026-12-09 | Moderate | not read | not read | tab title: user fields set by `profile` in the `Password` provider |
| [GHSA-8294-qrgq-r2pw](https://github.com/get-convex/convex-auth/security/advisories/GHSA-8294-qrgq-r2pw) | 2026-12-03 | Critical 9.3 | before 0.0.99 | 0.0.99 | any password-based provider, attacker knows the account email |
| [GHSA-v5f6-vr9p-5pr6](https://github.com/get-convex/convex-auth/security/advisories/GHSA-v5f6-vr9p-5pr6) | 2026-12-03 | Critical 9.3 | before 0.0.99 | 0.0.99 | a phone sign-in provider |
| [GHSA-hmvv-g278-4x95](https://api.osv.dev/v1/vulns/GHSA-hmvv-g278-4x95) | 2026-11-09 | Critical | 0.0.25 onward, see below | 0.0.98 | email or phone codes, plus withheld conditions |
| GHSA-579h-4cfp-fh53 | 2026-10-06 | High | not read | not read | tab title: unauthorized document deletion |
| GHSA-c3rg-jwq9-3233 | 2026-08-22 | High | before 0.0.95 | 0.0.95 | [filed here](2026-08-convex-auth-otp-rate-limit-bypass-cve-2026-141544-fixed-0-0-95.md) |

GHSA-hmvv-g278-4x95 says an unauthenticated attacker "can sign in as another user of the application by performing a brute-force attack". Its text gives the range as "from 0.0.25 up to 0.0.96" and as "< 0.0.97", and its patched field is 0.0.98. npm published 0.0.97 and 0.0.98 on 2026-11-09. GHSA-jrf4-9rqv-jq54 then covers 0.0.97 through 0.0.99.

GHSA-hmvv-g278-4x95 says "Not every configuration is exploitable" and recommends "that all users update rather than assess their configuration". The GHSA-jrf4-9rqv-jq54 page carries the same recommendation. Full details are withheld for 30 days after each advisory.

Three of the four Critical pages read on the vendor tab list Convex Auth v2, 2.0.0 and later, as not affected. The fourth, the phone advisory, lists 2.x, which it says does not support phone login yet.

GHSA-v5f6-vr9p-5pr6 says Convex cloud deployments have had a best-effort server-side fix since 2026-12-02. GHSA-jrf4-9rqv-jq54 says cloud deployments have no server-side mitigation for it. Each advisory read says the vendor is not aware of exploitation, except GHSA-v5f6-vr9p-5pr6, which makes no statement.

### Convex CLI, npm `convex`

| Advisory | Vendor date | Severity | Affected | Patched | Deployment type |
|---|---|---|---|---|---|
| [GHSA-qw8j-4xj7-6f28](https://api.osv.dev/v1/vulns/GHSA-qw8j-4xj7-6f28) | 2026-10-30 | High | 1.41.0 to before 1.48.0 | 1.48.0 | anonymous mode, including agent mode |
| [GHSA-p8mc-r577-q897](https://api.osv.dev/v1/vulns/GHSA-p8mc-r577-q897) | 2026-10-30 | High | 1.22.0 to before 1.41.0 | 1.41.0 | anonymous mode, including agent mode |
| [GHSA-x7w9-v9f4-288p](https://github.com/get-convex/convex-backend/security/advisories/GHSA-x7w9-v9f4-288p) | 2026-10-30 | High 8.7 | 1.15.0 to before 1.41.0 | 1.41.0 | local deployments of signed-in users |
| GHSA-9mw5-7p28-rvv4 | 2026-10-29 | Moderate | not read | not read | tab title: path traversal in the CLI's local backend version, untrusted project |
| GHSA-52c3-c7j7-vjx6 | 2026-08-18 | Moderate | not read | not read | tab title: query cache serves internal query results to unauthorized callers |

GHSA-p8mc-r577-q897 says that in anonymous mode "Any website visited while it ran could read the admin keys with a single `fetch`, deploy code to the local deployment, and run that code on the developer's computer." It says 1.41.0 "partially fixed this issue". GHSA-qw8j-4xj7-6f28 covers the remaining path, DNS rebinding against the local dashboard, in 1.41.0 through 1.47.0.

Both anonymous-mode advisories include agent mode, `CONVEX_AGENT_MODE=anonymous`. GHSA-qw8j-4xj7-6f28 says agents "that only run `npx convex dev --once` or `npx convex dev --until-success` do not start the dashboard".

GHSA-x7w9-v9f4-288p says every local deployment started before 1.41.0 used the same hardcoded instance secret. The fix needs `npx convex dev` to be run once after the upgrade in each project. The page says other commands that start a local deployment keep the old secret.

All three say Convex cloud deployments and self-hosted deployments are not affected, and that the vendor is not aware of exploitation.

### `convex-helpers`

| Advisory | Vendor date | Severity | Affected | Patched | Needs |
|---|---|---|---|---|---|
| [GHSA-wpxp-gqx6-4p5w](https://api.osv.dev/v1/vulns/GHSA-wpxp-gqx6-4p5w) | 2026-11-09 | Moderate | 0.1.104 to before 0.1.132 | 0.1.132 | RLS with `defaultPolicy: "deny"`, a table with no rule, RLS as the only check |
| [GHSA-g5c8-w9fp-h5vm](https://api.osv.dev/v1/vulns/GHSA-g5c8-w9fp-h5vm) | 2026-10-13 | High | 0.1.64 to before 0.1.127 | 0.1.127 | the `stream` or `paginator` helper with a client-supplied cursor |

GHSA-g5c8-w9fp-h5vm says a client-supplied cursor could make a query process "documents from anywhere in the index (potentially the entire table)". Convex applied a runtime mitigation to cloud deployments on 2026-10-07 and calls it "best-effort". It says self-hosted and local deployments "do not receive this mitigation".

### Registry dates

Read from the npm registry on 2026-12-12.

| Package | Version | Published |
|---|---|---|
| `@convex-dev/auth` | 0.0.98 | 2026-11-09 |
| `@convex-dev/auth` | 0.0.99 | 2026-12-03 |
| `@convex-dev/auth` | 0.0.100, tag `v1-latest` | 2026-12-09 |
| `@convex-dev/auth` | 2.1.0, tag `latest` | 2026-11-19 |
| `convex` | 1.41.0 | 2026-06-09 |
| `convex` | 1.48.0 | 2026-10-22 |
| `convex-helpers` | 0.1.127 | 2026-10-06 |
| `convex-helpers` | 0.1.132 | 2026-10-30 |

The current `latest` tags were `convex` 1.51.2 and `convex-helpers` 0.1.139. The GHSA-g5c8-w9fp-h5vm timeline dates the 0.1.127 publish 2026-10-05, and the registry time is 2026-10-06 05:29 UTC.

## Am I affected?

```bash
npm ls @convex-dev/auth convex convex-helpers
```

- `@convex-dev/auth` below 0.0.100 on the 0.0 line: affected by at least one Critical advisory if you use passwords, email codes or phone codes. Three of the four Critical pages read list apps that only use OAuth or OIDC as not affected. The phone advisory lists apps with no phone sign-in provider.
- `convex` below 1.48.0 in anonymous mode, or below 1.41.0 with a local deployment of a signed-in user: affected if `npx convex dev` ran while a browser was open on the same machine. That includes an agent's run.
- `convex-helpers` below 0.1.132: check the two "Needs" cells above against your code.
- A scanner may not flag the newest Auth rows. OSV had no record for the 2026-12-03 and 2026-12-09 advisories on 2026-12-12.

## If you are affected

1. Upgrade `@convex-dev/auth` to 0.0.100 or later on the 0.0 line, or to 2.x, and redeploy. The pages read say the 0.0.99 and 0.0.100 updates have no breaking changes.
2. Look at function call volume for `auth:signIn` and at sign-in logs. The vendor says that without an unusual spike "it is unlikely that it was exploited".
3. Upgrade `convex` to 1.48.0 or later in every project. Both anonymous-mode advisories say "Stop any running `npx convex dev` and start it again". Run `npx convex dev` once in each project that uses a local deployment.
4. Upgrade `convex-helpers` to 0.1.132 or later. For the RLS advisory, one of the vendor's workarounds is a rule entry for every table.
5. If a local or anonymous deployment ran on an affected version, a page you visited then could have run code as your user. Rotate the credentials that user account could read. See [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md).

## Prevention

- Do not leave an agent's `npx convex dev` running in anonymous mode while browsing. On 1.41.0 or later, use `--once` or `--until-success` where the task allows.
- Have a person review any authentication code or RLS rule an agent writes. See [auditing a vibe-coded repo](../playbooks/auditing-a-vibe-coded-repo.md).
- Open the vendor's advisory tab for an auth SDK you depend on. Most of these rows were not in the GitHub Advisory Database on 2026-12-12.

## Sources

- Vendor tabs, read 2026-12-12 through a summarizing fetch: [convex-auth](https://github.com/get-convex/convex-auth/security/advisories) (8 rows), [convex-backend](https://github.com/get-convex/convex-backend/security/advisories) (5 rows), [convex-helpers](https://github.com/get-convex/convex-helpers/security/advisories) (2 rows). Ids, severities, dates and titles.
- Vendor pages read through a summarizing fetch on 2026-12-12: GHSA-jrf4-9rqv-jq54, GHSA-2rvq-qw9x-f762, GHSA-8294-qrgq-r2pw, GHSA-v5f6-vr9p-5pr6, GHSA-x7w9-v9f4-288p. Quotations from these pages are the ones the fetch returned as quotations.
- Full advisory text from OSV, read 2026-12-12: GHSA-hmvv-g278-4x95, GHSA-qw8j-4xj7-6f28, GHSA-p8mc-r577-q897, GHSA-wpxp-gqx6-4p5w, GHSA-g5c8-w9fp-h5vm. Database-published 2026-12-11 and 2026-12-12.
- npm registry `time` fields and dist-tags for the three packages, read 2026-12-12.
- Not opened: GHSA-m367-7cq4-92jj, GHSA-579h-4cfp-fh53, GHSA-9mw5-7p28-rvv4, GHSA-52c3-c7j7-vjx6. OSV had no record for them on 2026-12-12. For GHSA-52c3-c7j7-vjx6, OSV named the alias CVE-2026-97691, which was not opened.
- Single source: the vendor.
