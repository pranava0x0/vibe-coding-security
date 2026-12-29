---
id: 2026-12-node-forge-seven-advisories-december-28-certificate-checks-fixed-1-5-0
title: "node-forge: seven X.509 advisories on 2026-12-28, two High with stated conditions; all fixed by 1.5.0"
date_disclosed: 2026-12-28
last_updated: 2026-12-29
severity: medium
status: patched
ecosystems: [npm, javascript, cryptography]
tools_affected: ["node-forge (npm) before 1.5.0 (four advisories)", "node-forge (npm) before 1.4.6 (three advisories)", "applications that verify or issue X.509 certificates with node-forge", "applications that use forge.http or forge.xhr with the default certificate check"]
tags: [cve, node-forge, npm, cryptography, x509, certificate-validation, transitive-dependency, patched]
---

## TL;DR

node-forge published seven advisories on 2026-12-28 about how it verifies and issues X.509 certificates. Three are fixed in 1.4.6 and four in 1.5.0, both on npm since 2026-12-27. The two rated High score 7.4 and need a certificate from a CA the application already trusts, per [GHSA-q5xr-2c22-5qfr](https://api.osv.dev/v1/vulns/GHSA-q5xr-2c22-5qfr) and [GHSA-9qhm-wq3j-j774](https://api.osv.dev/v1/vulns/GHSA-9qhm-wq3j-j774). Run `npm ls node-forge` and upgrade to 1.5.0 or later if your code verifies or issues certificates with it. npm's newest was 1.6.0 on 2026-12-29.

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

## Sources

- OSV package query for npm `node-forge`, read 2026-12-29: seven records published 2026-12-28 of 44 in total. The description, ranges and scores of each come from `api.osv.dev`.
- [GHSA-q5xr-2c22-5qfr](https://api.osv.dev/v1/vulns/GHSA-q5xr-2c22-5qfr) and [GHSA-9qhm-wq3j-j774](https://api.osv.dev/v1/vulns/GHSA-9qhm-wq3j-j774), the two High rows. The reviewed npm listing showed all seven on 2026-12-29.
- npm registry `time` for `node-forge`, read 2026-12-29.
- The vendor repository's advisory tab was not opened.
