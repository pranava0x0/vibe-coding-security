---
id: 2026-11-react-router-seven-advisories-november-18-dos-prototype-pollution-csrf-fixed-7-18-6-8-5-1
title: "React Router: seven advisories dated 2026-11-18, four High; denial of service, prototype pollution, CSRF; fixed by 7.18.6 and 8.5.1"
date_disclosed: 2026-11-18
last_updated: 2026-12-01
severity: high
status: patched
ecosystems: [npm, react, react-router, remix]
tools_affected: ["react-router 7.0.0 to before 7.18.5", "react-router 8.0.0 to before 8.5.1", "@react-router/node and @react-router/serve before 7.18.6, and 8.0.0 to before 8.3.1", "@react-router/dev 8.0.0 to before 8.3.1", "react-router 6.x (two advisories, no 6.x patched version listed)"]
tags: [react-router, ghsa-batch, denial-of-service, prototype-pollution, csrf, open-redirect, xss, rsc, end-of-life-line, patched]
---

## TL;DR
[React Router's advisory tab](https://github.com/remix-run/react-router/security/advisories) shows seven advisories dated 2026-11-18, four rated High. The High ones are three denial-of-service flaws and one prototype pollution in Framework mode. `react-router` 7.18.5 and 8.5.1, with `@react-router/node` 7.18.6, carry every fix. Two advisories also cover 6.x and list no 6.x patched version. The advisory database listed three of the seven on 2026-12-01.

## What happened

The tab was read on 2026-12-01. The seven rows, counted in code, are four High and three Moderate. Six carry a CVE id and one prints "None known".

| GHSA | CVE | Label, score | Package and affected range | Patched, npm date | Modes the advisory names |
|---|---|---|---|---|---|
| GHSA-2rq8-3rm6-2w8f | CVE-2026-139995 | High, 7.5 on the database row | `react-router` 7.0.0 to before 7.18.5, 8.0.0 to before 8.5.1 | 7.18.5, 8.5.1, 2026-10-27 | Framework, RSC Data, RSC Framework |
| GHSA-qhgm-jj2j-75wj | CVE-2026-139996 | High, 7.4 CNA | same ranges | 7.18.5, 8.5.1, 2026-10-27 | Framework |
| GHSA-x8j4-g9rr-8j87 | CVE-2026-139998 | High, 8.7 CNA | `react-router` 6.0.0 to before 7.18.3, 8.0.0 to before 8.3.1 | 7.18.3, 8.3.1, 2026-08-28 | Declarative, Data, Framework, RSC Data, RSC Framework |
| GHSA-mp5r-736v-j8x9 | None known | High, 7.5 vendor | `@react-router/node` 7.0.0 to before 7.18.6, `@react-router/serve` 7.9.2 to before 7.18.6, both and `@react-router/dev` 8.0.0 to before 8.3.1 | 7.18.6 on 2026-11-18, 8.3.1 on 2026-08-28 | Framework, RSC Data, RSC Framework |
| GHSA-8wpx-2pj4-ggvx | CVE-2026-139999 | Moderate, 6.0 CNA | `react-router` 7.12.0 to before 7.18.3, 8.0.0 to before 8.3.1 | 7.18.3, 8.3.1 | Framework, RSC Data, RSC Framework |
| GHSA-7m2v-44vx-v55w | CVE-2026-139997 | Moderate, 5.3 CNA | `react-router` 6.4.0 to before 7.18.3, 8.0.0 to before 8.3.1 | 7.18.3, 8.3.1 | Data, Framework, RSC Data, RSC Framework |
| GHSA-mjj8-rxh9-q8f5 | CVE-2026-139994 | Moderate, 4.7 CNA | `react-router` 7.11.0 to before 7.18.4, 8.0.0 to before 8.4.0 | 7.18.4, 8.4.0, 2026-09-15 | RSC Data, RSC Framework |

What each one is, in the advisories' words:

- GHSA-2rq8-3rm6-2w8f. Server-side route discovery "may consume excessive server resources" on crafted requests. In Framework mode it needs server-side rendering with lazy route discovery.
- GHSA-qhgm-jj2j-75wj. Prototype pollution in data deserialization. It "requires attacker influence over serialized data processed by the affected decoder".
- GHSA-x8j4-g9rr-8j87. Route matching can use excessive CPU on crafted paths, in the browser or on the server.
- GHSA-mp5r-736v-j8x9. A request-handling dependency of the Node.js packages may let crafted requests terminate the server process.
- GHSA-8wpx-2pj4-ggvx. A flaw in server-side origin validation may allow cross-site request forgery. The advisory says it depends on deployment, cookie configuration and use of server-side actions.
- GHSA-7m2v-44vx-v55w. An open redirect when an app uses attacker-controlled input as a redirect destination.
- GHSA-mjj8-rxh9-q8f5. Cross-site scripting in the unstable RSC support when a redirect destination holds untrusted input.

Dates and records:

- The tab dates all seven 2026-11-18. Five of the six CVE records were published by the GitHub CNA on 2026-11-30, and the advisory database listed three rows on 2026-12-01. Scanners start to flag from those dates.
- CVE Services returned `CVE_RECORD_DNE` for CVE-2026-139995 on 2026-12-01. The database row prints the id.
- Six of the seven fixes were on npm between 2026-08-28 and 2026-10-27. The 7.x fix for GHSA-mp5r-736v-j8x9 shipped on 2026-11-18.

The 6.x line. GHSA-x8j4-g9rr-8j87 and GHSA-7m2v-44vx-v55w list ranges that start at 6.0.0 and 6.4.0. Neither lists a 6.x patched version. The registry's `version-6` tag is 6.30.6, published 2026-08-18, before the 7.18.3 fix of 2026-08-28. Treat 6.x as affected by those two.

## Am I affected?

```bash
npm ls react-router @react-router/node @react-router/serve @react-router/dev
```

- 7.x below 7.18.5, or `@react-router/node` below 7.18.6: yes.
- 8.x below 8.5.1: yes.
- 6.x: yes for the route-matching denial of service, and from 6.4.0 for the open redirect. The other five do not list 6.x.
- A Declarative or Data mode app is in the Modes column for GHSA-x8j4-g9rr-8j87, and Data mode also for GHSA-7m2v-44vx-v55w.

## If you are affected

1. Upgrade to 7.18.6 or later on 7.x, or 8.5.1 or later on 8.x. The registry's newest on 2026-12-01 were 7.18.7 and 8.5.3.
2. On 6.x, no patched version is listed and the advisories give no workaround. Move to 7.x. Until then, validating redirect destinations and limiting path length at the proxy are this file's suggestions, not the vendor's.
3. Do not pass request input straight to `redirect()`.

## Prevention

- Keep the framework on its current patch release. See [npm hardening](../prevention/npm-hardening.md).
- Review generated apps for redirects built from request input. See [auditing a vibe-coded repo](../playbooks/auditing-a-vibe-coded-repo.md).

## Sources

- [React Router advisory tab](https://github.com/remix-run/react-router/security/advisories): seven rows dated 2026-11-18. Read 2026-12-01.
- Vendor pages [GHSA-mp5r-736v-j8x9](https://github.com/remix-run/react-router/security/advisories/GHSA-mp5r-736v-j8x9), [GHSA-x8j4-g9rr-8j87](https://github.com/remix-run/react-router/security/advisories/GHSA-x8j4-g9rr-8j87), [GHSA-8wpx-2pj4-ggvx](https://github.com/remix-run/react-router/security/advisories/GHSA-8wpx-2pj4-ggvx) and [GHSA-7m2v-44vx-v55w](https://github.com/remix-run/react-router/security/advisories/GHSA-7m2v-44vx-v55w): ranges, modes and preconditions.
- OSV copies of [GHSA-2rq8-3rm6-2w8f](https://api.osv.dev/v1/vulns/GHSA-2rq8-3rm6-2w8f), [GHSA-qhgm-jj2j-75wj](https://api.osv.dev/v1/vulns/GHSA-qhgm-jj2j-75wj) and [GHSA-mjj8-rxh9-q8f5](https://api.osv.dev/v1/vulns/GHSA-mjj8-rxh9-q8f5): the quoted text and ranges.
- CVE Services records [CVE-2026-139994](https://cveawg.mitre.org/api/cve/CVE-2026-139994), [CVE-2026-139996](https://cveawg.mitre.org/api/cve/CVE-2026-139996), [CVE-2026-139997](https://cveawg.mitre.org/api/cve/CVE-2026-139997), [CVE-2026-139998](https://cveawg.mitre.org/api/cve/CVE-2026-139998) and [CVE-2026-139999](https://cveawg.mitre.org/api/cve/CVE-2026-139999): CNA scores, read 2026-12-01.
- [Advisory database, reviewed npm listing](https://github.com/advisories?query=type%3Areviewed+ecosystem%3Anpm+sort%3Apublished-desc): three rows dated 2026-12-01.
- [npm registry, react-router](https://registry.npmjs.org/react-router) and [@react-router/node](https://registry.npmjs.org/@react-router/node): publish times and dist-tags.
