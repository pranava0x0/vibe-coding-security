---
id: 2026-12-ibm-contextforge-mcp-gateway-eleven-cves-december-14-22-admin-escalation-account-takeover-fixed-1-1-3
title: "IBM ContextForge MCP Gateway: eleven High CVEs in bulletins of 2026-12-14 and 2026-12-22, seven fixed in 1.1.2, four in 1.1.3; upgrade to 1.1.3"
date_disclosed: 2026-12-14
date_fixed: 2026-12-09
last_updated: 2026-12-24
severity: high
status: patched
ecosystems: [mcp, pypi, python, ibm, mcp-gateway, a2a]
tools_affected: ["mcp-contextforge-gateway (PyPI) 1.0.0 through 1.1.1 (seven CVEs)", "mcp-contextforge-gateway (PyPI) 1.0.0 through 1.1.2 (four CVEs)", "multi-team ContextForge deployments that issue team-scoped API tokens", "ContextForge deployments with A2A agents, virtual servers with OAuth, SSO or identity propagation"]
tags: [cve, mcp, mcp-gateway, contextforge, ibm, a2a, authorization-bypass, privilege-escalation, account-takeover, session-invalidation, stored-xss, multi-tenant, cna-ibm, patched]
---

## TL;DR

IBM published eleven CVE records for ContextForge MCP Gateway on 2026-12-23, each scored High and each pointing to its own bulletin. Seven cover 1.0.0 through 1.1.1 and are fixed in 1.1.2, starting with [bulletin 7300250](https://www.ibm.com/support/pages/node/7300250) of 2026-12-14. Four cover 1.0.0 through 1.1.2 and are fixed in 1.1.3, starting with [bulletin 7302156](https://www.ibm.com/support/pages/node/7302156) of 2026-12-22. They include a user with team-scoped user management permission becoming platform administrator, account takeover, and use of another tenant's A2A agent credentials. Upgrade `mcp-contextforge-gateway` to 1.1.3 or later, then review gateways that have a client certificate configured.

## What happened

The count of eleven comes from an NVD keyword search for 2026-12-15 to 2026-12-24 and the CVE Services record of each id, read 2026-12-24. Scores are IBM's CVSS 3.1 base scores. The file is dated by the first bulletins.

| Id | IBM score | Affected | Fixed | Bulletin, date | What IBM says |
|---|---|---|---|---|---|
| CVE-2026-127068 | 8.5 | 1.0.0 through 1.1.1 | 1.1.2 | [7300250](https://www.ibm.com/support/pages/node/7300250), 2026-12-14 | a remote authenticated attacker can "bypass security restrictions due to missing authorization". The stopgap is to disable elicitation |
| CVE-2026-128883 | 8.1 | 1.0.0 through 1.1.1 | 1.1.2 | [7300252](https://www.ibm.com/support/pages/node/7300252), 2026-12-14 | a remote authenticated attacker can "obtain sensitive information due to improper authorization" |
| CVE-2026-128882 | 7.4 | 1.0.0 through 1.1.1 | 1.1.2 | [7300251](https://www.ibm.com/support/pages/node/7300251), 2026-12-14 | JWTs issued before a password reset stay valid until they expire |
| CVE-2026-130564 | 7.4 | 1.0.0 through 1.1.1 | 1.1.2 | [7300255](https://www.ibm.com/support/pages/node/7300255), 2026-12-14 | a remote attacker can "take over an existing user account due to improper authentication" |
| CVE-2026-130570 | 7.4 | 1.0.0 through 1.1.1 | 1.1.2 | [7300257](https://www.ibm.com/support/pages/node/7300257), 2026-12-14 | identity claims sent to upstream servers can be forged or replayed, because the signature omits role, team and administrator fields and has no expiry |
| CVE-2026-130559 | 7.2 | 1.0.0 through 1.1.1 | 1.1.2 | [7300254](https://www.ibm.com/support/pages/node/7300254), 2026-12-14 | a user with team-scoped user management permission can gain platform administrator privileges |
| CVE-2026-130568 | 7.1 | 1.0.0 through 1.1.1 | 1.1.2 | [7300253](https://www.ibm.com/support/pages/node/7300253), 2026-12-14 | a user can impersonate other users, the platform administrator included, on virtual server endpoints the user configures |
| CVE-2026-133123 | 8.2 | 1.0.0 through 1.1.2 | 1.1.3 | [7302182](https://www.ibm.com/support/pages/node/7302182), no date printed | a user can invoke another tenant's private A2A agent with that tenant's stored credential |
| CVE-2026-128880 | 8.1 | 1.0.0 through 1.1.2 | 1.1.3 | [7302156](https://www.ibm.com/support/pages/node/7302156), 2026-12-22 | a team-scoped API token can modify, disable or delete another team's A2A agent, and redirect it to obtain its stored upstream credentials |
| CVE-2026-141359 | 7.2 | 1.0.0 through 1.1.2 | 1.1.3 | [7302184](https://www.ibm.com/support/pages/node/7302184), 2026-12-22 | stored cross-site scripting in the Web UI by an unauthenticated attacker |
| CVE-2026-130558 | 7.1 | 1.0.0 through 1.1.2 | 1.1.3 | [7302175](https://www.ibm.com/support/pages/node/7302175), 2026-12-22 | a user with gateway management permission can use a TLS client certificate stored on the gateway host |

PyPI shows `mcp-contextforge-gateway` 1.1.2 uploaded 2026-11-25, 1.1.3 on 2026-12-09 and 1.1.4 on 2026-12-22. The 1.1.4 release notes were not opened.

The [file of 2026-11-12](2026-11-ibm-contextforge-mcp-gateway-eight-cves-upstream-credential-override-identity-replay-fixed-1-1-1.md) gave 1.1.1 as the upgrade target. Every id in this file affects 1.1.1.

## Am I affected?

- `pip show mcp-contextforge-gateway` reports a version below 1.1.3.
- More than one team or tenant shares the gateway, or team-scoped API tokens exist.
- The gateway stores upstream credentials, A2A agent credentials or TLS client certificates.

## If you are affected

1. Upgrade to 1.1.3 or later.
2. Bulletin 7302175 says upgrading does not disable existing gateways. After upgrading, review every gateway that has a client certificate configured and was created or modified by a user who is not a platform administrator. Remove it or have a platform administrator reconfigure it.
3. After any password reset or change made on an affected version, revoke that user's session tokens and the API tokens the user created. Bulletin 7300251 gives this as its stopgap, with a short `TOKEN_EXPIRY`.
4. Review role assignments for unexpected global or cross-team roles, `platform_admin` in particular. This is from bulletin 7300254.

If you cannot upgrade, each bulletin gives its own stopgap. The shortest ones:

- CVE-2026-127068: set `MCPGATEWAY_ELICITATION_ENABLED=false`.
- CVE-2026-130564: keep `SSO_ALLOW_PROVIDER_LINKING` at `false`, the default.
- CVE-2026-130570: set `IDENTITY_SIGN_CLAIMS=false`, or `IDENTITY_PROPAGATION_ENABLED=false`.
- CVE-2026-141359: keep `PUBLIC_REGISTRATION_ENABLED` at `false`, the default, and restrict user management to trusted administrators.
- CVE-2026-133123: deactivate every A2A agent that is not public. The bulletin says setting `MCPGATEWAY_A2A_ENABLED=false` "is not sufficient in the affected versions".

The other six bulletins give token, role or permission steps. Read the bulletin for each.

See [MCP hygiene](../prevention/mcp-hygiene.md).

## Prevention

- Until a multi-team gateway is patched, treat every stored upstream credential as reachable by every user with an account.
- Subscribe to the vendor's bulletins. These eleven followed eight in November.

## Sources

- IBM security bulletins [7300250](https://www.ibm.com/support/pages/node/7300250), [7300251](https://www.ibm.com/support/pages/node/7300251), [7300252](https://www.ibm.com/support/pages/node/7300252), [7300253](https://www.ibm.com/support/pages/node/7300253), [7300254](https://www.ibm.com/support/pages/node/7300254), [7300255](https://www.ibm.com/support/pages/node/7300255) and [7300257](https://www.ibm.com/support/pages/node/7300257), each "14 Dec 2026: Initial Publication", read 2026-12-24.
- IBM security bulletins [7302156](https://www.ibm.com/support/pages/node/7302156), [7302175](https://www.ibm.com/support/pages/node/7302175) and [7302184](https://www.ibm.com/support/pages/node/7302184), each "22 Dec 2026: Initial Publication", and [7302182](https://www.ibm.com/support/pages/node/7302182), whose change history printed no date, read 2026-12-24.
- CVE Services records for the eleven ids, IBM CNA, each published 2026-12-23, starting at [CVE-2026-127068](https://cveawg.mitre.org/api/cve/CVE-2026-127068).
- [NVD keyword search for ContextForge](https://services.nvd.nist.gov/rest/json/cves/2.0?keywordSearch=ContextForge&pubStartDate=2026-12-15T00:00:00.000&pubEndDate=2026-12-24T23:59:59.000), 11 results on 2026-12-24.
- [PyPI simple index for mcp-contextforge-gateway](https://pypi.org/simple/mcp-contextforge-gateway/), upload times read 2026-12-24.
- Single source: the vendor. X, Bluesky and Reddit were not covered.
