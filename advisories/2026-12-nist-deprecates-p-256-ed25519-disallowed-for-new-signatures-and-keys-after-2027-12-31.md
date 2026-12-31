---
id: 2026-12-nist-deprecates-p-256-ed25519-disallowed-for-new-signatures-and-keys-after-2027-12-31
title: "NIST deprecates P-256 and Ed25519 now and disallows them for new signatures and key exchange after 2027-12-31"
date_disclosed: 2026-12-30
last_updated: 2026-12-31
severity: medium
status: ongoing
ecosystems: [tls, jwt, ssh, cryptography]
tools_affected: ["Elliptic-curve cryptography on curves smaller than 384 bits, including P-256 and Ed25519", "Finite-field Diffie-Hellman and MQV with FIPS 186-type parameters (disallowed now)", "RSA and elliptic curves of 384 bits and larger (deprecated after 2028-12-31)"]
tags: [deadline, cryptography, post-quantum, standards, nist, tls, certificates, signing-keys, compliance]
---

## TL;DR

[NIST's transition page](https://csrc.nist.gov/projects/crypto-transitions), updated 2026-12-30, deprecates elliptic curves smaller than 384 bits, "including P-256 and Ed25519", and disallows them after 2027-12-31 except to verify existing signatures. RSA and larger curves are deprecated after 2028-12-31. The page names no attack on a deployed system. If you must follow NIST approvals, inventory where you create new signatures or keys with P-256 or Ed25519 and plan the move to ML-KEM, ML-DSA or SLH-DSA.

## What happened

The page says its statuses and dates "supersede the transition guidelines in SP 800-131A and NIST IR 8547". It gives two reasons: progress toward a quantum computer, and "cryptanalytic advances recently disclosed by U.S. frontier SI labs that affect traditional public-key algorithms". NIST says it "remains confident in the security of its PQC standards".

| When | What changes, per the page |
|---|---|
| Now | Curves smaller than 384 bits, including P-256 and Ed25519, are deprecated. Finite-field Diffie-Hellman and MQV with FIPS 186-type parameters are disallowed |
| After 2027-12-31 | Those curves are disallowed. "The only exception is legacy use: verifying signatures and recomputing keys for information that is already protected." |
| After 2028-12-31 | Other quantum-vulnerable public-key algorithms, "such as RSA and elliptic-curve cryptography on P-384 and larger curves", are deprecated |
| After 2032-12-31 | Quantum-vulnerable public-key algorithms "are planned to be generally disallowed" |

[NIST's timelines page](https://csrc.nist.gov/projects/crypto-transitions/timelines) defines deprecated as "May still be used in the specified manner but may present some level of security risk."

[The Hacker News](https://thehackernews.com/2026/12/nsa-cisa-urge-immediate-action-on-3.html) reports a joint statement from five US agencies the same day. By its account the statement asks for three groups to be "mitigated immediately": DSA, deprecated Diffie-Hellman groups such as IKE groups 22, 23 and 24, and pairing-based elliptic-curve cryptography. The outlet says neither statement names the labs or the findings, and neither documents an attack on a deployed system. The NSA page returned 403 and was not read.

The outlet also says the dates set what NIST approves. Whether they bind a system depends on the laws, contracts and compliance frameworks that adopt NIST guidance.

A browser deadline lands sooner. Chrome stops trusting CA keys that use ECDSA P-256 on 2027-03-15, per [the earlier file here](2026-12-chrome-distrusts-ecdsa-p-256-ca-keys-2027-03-15-replace-certificates-google-trust-services-rsa-default.md).

This file's `severity` is `medium`. It is a dated approval change with a year of notice, and no source reports a break of either curve in use.

## Am I affected?

- You are in scope if a contract, a compliance framework or a customer's policy ties you to NIST-approved algorithms.
- The 2027 date covers new signatures and new key establishment. Verifying signatures made earlier stays allowed as legacy use.
- These curves are common defaults. The list that follows is this file's, not NIST's: TLS certificate keys, JWT signing keys, SSH keys, passkeys, and package and commit signing keys.

## If you are affected

1. List the systems that create signatures or establish keys with P-256, Ed25519 or another curve under 384 bits. Separate them from systems that only verify.
2. Remove the Diffie-Hellman and MQV parameters the page disallows now. The Hacker News reports that DSA signing is already disallowed and is in the joint statement's immediate group.
3. For each system, check whether its library, cloud KMS, certificate authority and clients support ML-KEM for key exchange and ML-DSA or SLH-DSA for signatures. Record the gaps.
4. Read [NIST's full timelines](https://csrc.nist.gov/projects/crypto-transitions/timelines) for the status of each algorithm by use before choosing an interim algorithm. Only the opening of that page was read here.

## Prevention

- Keep algorithm choices in configuration, not in code, so a change does not need a rewrite.
- Keep signing keys short-lived where the protocol allows it. See [credential hygiene](../prevention/credential-hygiene.md).

## Sources

- [NIST CSRC, Cryptographic Algorithm Transitions](https://csrc.nist.gov/projects/crypto-transitions), "Last Updated: December 30, 2026", read 2026-12-31
- [NIST CSRC, Transition Timelines](https://csrc.nist.gov/projects/crypto-transitions/timelines), read 2026-12-31. The status definitions were read. The per-algorithm tables were not
- [The Hacker News, 2026-12-31](https://thehackernews.com/2026/12/nsa-cisa-urge-immediate-action-on-3.html)
- Not opened: the joint statement on nsa.gov (HTTP 403), Executive Order 14412, the SecurityWeek and Reuters reports
