---
id: 2026-12-node-forge-seven-advisories-december-28-certificate-checks-fixed-1-5-0
title: "node-forge: 30 advisories from 2026-12-28 to 2026-12-30, 14 rated High; all fixed by 1.5.0"
date_disclosed: 2026-12-28
last_updated: 2026-12-30
severity: high
status: patched
ecosystems: [npm, javascript, cryptography]
tools_affected: ["node-forge (npm) before 1.5.0 (six of 30 advisories)", "node-forge (npm) before 1.4.6 (eight)", "node-forge (npm) before 1.4.5 (sixteen)", "applications that use the forge.tls client", "applications that verify or issue X.509 certificates with node-forge", "applications that use forge.http or forge.xhr with the default certificate check"]
tags: [cve, node-forge, npm, cryptography, x509, certificate-validation, transitive-dependency, patched]
---

## TL;DR

The GitHub Advisory Database listed 30 node-forge advisories between 2026-12-28 and 2026-12-30, 14 of them High, per [the OSV package query](https://api.osv.dev/v1/query). They cover X.509 chain checks, the `forge.tls` client, PKCS#12 and parsing that blocks the process. Sixteen are fixed in 1.4.5, eight in 1.4.6 and six in 1.5.0. Run `npm ls node-forge` and upgrade to 1.5.0 or later if your code verifies certificates or uses `forge.tls` with it. npm's newest was 1.6.0 on 2026-12-30.

## What happened

The rows below come from the OSV copy of each advisory, read on 2026-12-29. Scores follow from the CVSS 3.1 vectors in those records.

| Advisory | CVE | Label, score | Affected | Fixed | Condition the advisory states |
|---|---|---|---|---|---|
| GHSA-q5xr-2c22-5qfr | CVE-2026-161164 | High, 7.4 | before 1.4.6 | 1.4.6 | PEM data with a misplaced `=` decodes differently while the signature verifies. To issue certificates, the attacker needs a certificate issued by a trusted CA, with its key, and the certificate must encode `cA` as FALSE explicitly. The advisory says few CAs do this |
| GHSA-9qhm-wq3j-j774 | CVE-2026-159117 | High, 7.4 | 1.4.3 before 1.5.0 | 1.5.0 | `forge.http` and `forge.xhr` with the default check, and `forge.tls` clients with the README's check, compare the host with the common name only. The attacker needs a name-constrained CA certificate from a trusted CA and must intercept the connection |
| GHSA-j9p8-jr9h-jf4f | CVE-2026-159116 | Moderate, 5.9 | before 1.5.0 | 1.5.0 | the CA store holds a certificate that is not a CA, such as a pinned server certificate, or one with a path length limit. The attacker needs the key of that certificate or of a CA below the limited one |
| GHSA-v27q-xm59-5w47 | CVE-2026-159119 | Moderate, 5.9 | before 1.4.6 | 1.4.6 | the application issues certificates for names supplied by others and allows characters above 0xFF |
| GHSA-4f24-j528-49r3 | CVE-2026-159115 | Low, 3.7 | before 1.5.0 | 1.5.0 | the application looks certificates up by `serialNumber` string or fingerprint, for example in a revocation list |
| GHSA-cr65-7wx4-q5vw | CVE-2026-159118 | Low, 3.7 | 1.4.3 before 1.4.6 | 1.4.6 | the application relies on directory-name constraints of a CA certificate |
| GHSA-8vcw-c7rf-mfwq | CVE-2026-159084 | Low, 3.7 | 1.4.3 before 1.5.0 | 1.5.0 | the application reads mail addresses from SmtpUTF8Mailbox names under a constrained CA |

The `forge.http` advisory says "`forge.http` and `forge.xhr` are not part of `require('node-forge')`". An application that never loads them is not affected by that row.

npm published 1.4.6 and 1.5.0 on 2026-12-27 and 1.6.0 on 2026-12-29. The 1.6.0 release notes were not opened.

This file's `severity` is `medium`. Both High rows need a certificate from a CA the application trusts, and one also needs a position on the network path.

[The 2026-11 node-forge file](2026-11-node-forge-rsa-signature-forgery-low-exponent-keys-pkcs12-mac-bypass-fixed-1-4-1.md) gave 1.4.1 as its target. That version is inside the four ranges that start at the first release.

## Am I affected?

```bash
npm ls node-forge
grep -rnE "forge\.(http|xhr)|verifyCertificateChain|decode64|certificateFromPem" --include=*.js --include=*.ts src/ 2>/dev/null
```

- node-forge below 1.5.0, and your code verifies certificate chains, issues certificates, or uses `forge.http`, `forge.xhr` or `forge.tls`.
- A copy that is only a transitive dependency of a build tool matters only if that tool does one of those things. No consumer package was checked for this file.

## If you are affected

1. Upgrade to node-forge 1.5.0 or later. For a transitive copy, add an `overrides` (npm) or `resolutions` (Yarn) entry.
2. If you use `forge.http`, `forge.xhr` or a `forge.tls` client, the advisory says to pass a `verify` callback that checks subjectAltName. It says the 1.5.0 README has an example.
3. If you issue certificates for names that others supply, reject names with characters above 0xFF, the workaround the advisory gives.

## Prevention

- Use the platform's TLS stack for connections where you can, and keep a JavaScript certificate library for the cases that need one.
- See [npm hardening](../prevention/npm-hardening.md) for override and lockfile practice.

## Update 2026-12-30: the batch is 30 advisories, and 1.5.0 still fixes all of them

This file listed seven advisories on 2026-12-29. An OSV package query on 2026-12-30 returned 30 with a publication date from 2026-12-28 to 2026-12-30: seven on the first day, 16 on the second and seven on the third.

| Count | Label | Fixed in |
|---|---|---|
| 14 | High | 1.4.5 (8), 1.4.6 (4), 1.5.0 (2) |
| 9 | Moderate | 1.4.5 (5), 1.4.6 (3), 1.5.0 (1) |
| 7 | Low | 1.4.5 (3), 1.4.6 (1), 1.5.0 (3) |

npm published 1.4.5 on 2026-12-14, 1.4.6 and 1.5.0 on 2026-12-27, and 1.6.0 on 2026-12-29. The 1.6.0 release notes were not opened.

Five of the 23 added rows, with the condition each advisory states:

| GHSA | CVE | Fixed | Condition |
|---|---|---|---|
| [GHSA-wh4r-fjr5-fj52](https://api.osv.dev/v1/vulns/GHSA-wh4r-fjr5-fj52) | CVE-2026-161284 | 1.4.6 | `forge.tls` clients that share one `createSessionCache()` object across hosts. The attacker must control a host the client connects to and intercept a later connection |
| [GHSA-7v6x-962f-pq9p](https://api.osv.dev/v1/vulns/GHSA-7v6x-962f-pq9p) | CVE-2026-161286 | 1.4.6 | `forge.tls` over a transport where the peer's reply arrives before the `tlsDataReady` handler returns, "such as a blocking or in-process transport" |
| [GHSA-4f2g-8g52-xpr2](https://api.osv.dev/v1/vulns/GHSA-4f2g-8g52-xpr2) | CVE-2026-161320 | 1.4.5 | the application trusts a CA that copies requested extensions into certificates without removing duplicates |
| [GHSA-m29p-c7xq-xwj3](https://api.osv.dev/v1/vulns/GHSA-m29p-c7xq-xwj3) | CVE-2026-161319 | 1.4.5 | node-forge 1.4.3 or 1.4.4 with a name-constrained certificate in the CA store |
| [GHSA-fmgx-xj44-xhxr](https://api.osv.dev/v1/vulns/GHSA-fmgx-xj44-xhxr) | CVE-2026-161304 | 1.4.5 | any application that verifies certificates or CSRs from untrusted sources. One certificate with a very large RSA key blocks the event loop. "No key, trust or authentication is needed" |

The other 18 added rows were read by title, label and fixed version only.

This file's `severity` moved from `medium` to `high` on 2026-12-30. GHSA-fmgx-xj44-xhxr needs no trusted certificate, and it applies to any server that verifies certificates or CSRs from strangers with node-forge.

## Sources

- [OSV package query for npm `node-forge`](https://api.osv.dev/v1/query), a POST request, read 2026-12-30: 30 advisories published from 2026-12-28 to 2026-12-30. Counts by label and fixed version were made in code
- [GitHub Advisory Database, reviewed npm listing](https://github.com/advisories?query=type%3Areviewed+ecosystem%3Anpm+sort%3Apublished-desc), read 2026-12-30

- OSV package query for npm `node-forge`, read 2026-12-29: seven records published 2026-12-28 of 44 in total. The description, ranges and scores of each come from `api.osv.dev`.
- [GHSA-q5xr-2c22-5qfr](https://api.osv.dev/v1/vulns/GHSA-q5xr-2c22-5qfr) and [GHSA-9qhm-wq3j-j774](https://api.osv.dev/v1/vulns/GHSA-9qhm-wq3j-j774), the two High rows. The reviewed npm listing showed all seven on 2026-12-29.
- npm registry `time` for `node-forge`, read 2026-12-29.
- The vendor repository's advisory tab was not opened.
