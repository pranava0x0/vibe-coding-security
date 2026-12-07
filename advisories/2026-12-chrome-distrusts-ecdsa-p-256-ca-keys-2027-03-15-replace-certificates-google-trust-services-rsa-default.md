---
id: 2026-12-chrome-distrusts-ecdsa-p-256-ca-keys-2027-03-15-replace-certificates-google-trust-services-rsa-default
title: "Chrome intends to stop trusting ECDSA P-256 CA keys on 2027-03-15; sites whose certificate chain has one need a new certificate"
date_disclosed: 2026-12-03
last_updated: 2026-12-07
severity: medium
status: ongoing
ecosystems: [web, tls, chrome, acme]
tools_affected: ["any HTTPS site whose certificate chain contains a CA key on ECDSA P-256", "sites with certificates from Google Trust Services chains under GTSR4 or GlobalSign ECC Root CA - R4"]
tags: [tls, certificates, deadline, cryptography, hosting]
---

## TL;DR

[Chrome](https://blog.google/security/keeping-https-connections-safe-in-chrome/) says it intends to stop trusting CA keys that use ECDSA P-256 on 2027-03-15. After that date a site whose certificate chains to such a CA shows a full-page warning in Chrome. The trigger is a CA key in the chain, not the site's own key. Check each certificate in your chain, and ask your CA or host for a replacement before the date.

## What the vendors say

| Vendor | Date | Statement |
|---|---|---|
| [Chrome](https://blog.google/security/keeping-https-connections-safe-in-chrome/) | 2026-12-03 | From 2027-03-15 it "intends to stop trusting" CA keys using ECDSA P-256 (secp256r1). The new certificate "must be issued by a CA that does not use an ECDSA P-256 key". It has contacted all CAs using impacted keys. |
| [Google Trust Services](https://status.pki.goog/incidents/VSQyEJ7pzBoGYGBAkbUG) | 2026-12-03 | It "highly discourages" intermediates chaining up to GTSR4 and GlobalSign ECC Root CA - R4, recommends RSA certificates under GTS R1, and is making GTS R1 the default issuance profile "until further notice". It is limiting issuance from the discouraged chains "with a goal of preventing further issuance by the end of next week". |
| [Let's Encrypt](https://letsencrypt.org/2026/12/03/crypto-algorithms) | 2026-12-03 | It recommends ACME clients that request ECDSA certificates default to 384 bits, and those that request RSA default to 3072 bits. It aims to offer post-quantum certificates in early February 2027 and gives no fixed date. |

Chrome also "strongly" encourages operators to move their own server keys off ECDSA P-256 and to adopt X25519MLKEM768 key agreement. Those are separate from the chain requirement.

Chrome's post gives no list of affected CAs. [The Hacker News](https://thehackernews.com/2026/12/google-chrome-to-distrust-p-256-ca-keys.html) says the Google Trust Services WE1 intermediate has a P-256 key under a P-384 root, and that its own spot check found WE1 serving npmjs.com. It cites a ctlogs.dev count that 27.5% of certificates issued in November 2026 were signed by a CA with a P-256 key. Neither ctlogs.dev nor the Sulat check it cites was opened for this file.

Chrome's post states no reason beyond "increased urgency". This file does not cover the cryptography reports that outlets link to it.

## Am I affected?

- Look at every certificate in the chain your site serves, not only the leaf. A chain is affected if any CA certificate in it has an ECDSA P-256 key.
- Sites on a platform that issues certificates for you depend on the platform's CA. Ask the platform which chain it serves and when it will change.
- Chains can differ by client and change at renewal, so check again after each renewal.

## If you are affected

1. Get a replacement certificate from a CA whose chain has no ECDSA P-256 CA key, and install it before 2027-03-15.
2. For Google Trust Services certificates, follow its recommendation to move to RSA certificates under GTS R1.
3. If you pin an intermediate or a root in a mobile app, an API client or a webhook receiver, update the pin with the new chain. This step is this file's, not a vendor's.

## Prevention

- Do not pin CA certificates in generated client code unless you also own the rotation.
- Keep certificate issuance automated, so a chain change is a configuration change.

## Sources

- [Chrome: Keeping HTTPS connections safe in Chrome](https://blog.google/security/keeping-https-connections-safe-in-chrome/), 2026-12-03.
- [Google Trust Services status incident](https://status.pki.goog/incidents/VSQyEJ7pzBoGYGBAkbUG), incident began 2026-12-03, read 2026-12-07.
- [Let's Encrypt: Cryptographic Algorithm Plans and Recommendations](https://letsencrypt.org/2026/12/03/crypto-algorithms), 2026-12-03.
- [The Hacker News](https://thehackernews.com/2026/12/google-chrome-to-distrust-p-256-ca-keys.html), read 2026-12-07. The WE1 detail and the ctlogs.dev figure.
- Not opened: ctlogs.dev, the Sulat check, Mozilla's and Cloudflare's posts.
