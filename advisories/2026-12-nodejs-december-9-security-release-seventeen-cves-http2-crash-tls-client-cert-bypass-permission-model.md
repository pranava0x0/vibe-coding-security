---
id: 2026-12-nodejs-december-9-security-release-seventeen-cves-http2-crash-tls-client-cert-bypass-permission-model
title: "Node.js 26.15.0, 24.24.0 and 22.24.0 fix 17 CVEs: HTTP/2 remote crash, TLS client-certificate bypass, permission model race"
date_disclosed: 2026-12-09
last_updated: 2026-12-09
severity: high
status: patched
ecosystems: [nodejs, npm, javascript]
tools_affected: ["Node.js 26.x before 26.15.0", "Node.js 24.x before 24.24.0", "Node.js 22.x before 22.24.0", "end-of-life Node.js lines, which the project says are always affected", "agents, MCP servers and web frameworks that run on Node.js"]
tags: [cve, nodejs, runtime, http2, tls, mtls, client-certificate, denial-of-service, permission-model, incomplete-fix, proxy-credentials]
---

## TL;DR

[Node.js released 26.15.0, 24.24.0 and 22.24.0](https://nodejs.org/en/blog/vulnerability/december-2026-security-releases) to fix 17 CVEs, four rated high. A remote client can crash an HTTP/2 server that serves files with `respondWithFD()` (CVE-2026-143941). A TLS client can stay `authorized: true` after renegotiating to an untrusted certificate (CVE-2026-143942). The post describes seven of the 17 as incomplete fixes of earlier CVEs. Upgrade to the fixed release on your line.

## What happened

The post is titled "Wednesday, December 9, 2026 Security Releases". The Node.js release index dates all three versions 2026-12-07 and flags them as security releases. This file prints both dates.

The post lists 17 ids: four high, twelve medium and one low, counted from the post's text in code. Seven sections name an earlier CVE whose fix was incomplete: CVE-2026-106072, CVE-2026-123865, CVE-2026-123868, CVE-2026-123871, CVE-2026-123867, CVE-2026-58040 and CVE-2026-48934.

| CVE | Severity | Title, shortened |
|---|---|---|
| CVE-2026-143941 | high | HTTP/2: use-after-free of an in-flight file read when a `respondWithFD()` stream is reset (remote crash) |
| CVE-2026-143942 | high | TLS clients who renegotiate to switch their client certificate leave `authorized: true` even if unauthorized |
| CVE-2026-143943 | high | Incomplete fix for CVE-2026-106072: a bracketed IPv6 literal skips IP SAN matching |
| CVE-2026-143948 | high | crypto: a PEM public key with Proc-Type/DEK-Info headers makes OpenSSL read a pass phrase from stdin, blocking the event loop |
| CVE-2026-143884 | medium | `Http2Session::HasStreamsAbandonedByNghttp2` session hang and error bypasses. The text calls it an incomplete fix for CVE-2026-123865 |
| CVE-2026-143936 | medium | `Http2Session` `maxSessionMemory` bypasses |
| CVE-2026-144275 | medium | Potential incomplete remediation of CVE-2026-123871: proxy credential disclosure in `ERR_PROXY_INVALID_CONFIG` |
| CVE-2026-143937 | medium | PSK ticket crosses per-`TLSSocket` authentication realms after CVE-2026-123872 |
| CVE-2026-143938 | medium | `ca: []` SNI context inherits the default mTLS CA |
| CVE-2026-143940 | medium | mTLS resumption and SNI CRL revocation bypasses |
| CVE-2026-143946 | medium | Permission Model: `fs.readFile` and `fs.writeFile` check a second copy of a Buffer path, so a race reads or writes outside grants |
| CVE-2026-144276 | medium | Incomplete fix for CVE-2026-58040: the `checkServerIdentity` reuse exemption is skipped for `http.request()` with an `https.Agent` |
| CVE-2026-144277 | medium | TLS session resume skips hostname verification after a failed check |
| CVE-2026-143947 | medium | TLS external session cache resumes mTLS identities across SNI trust policies |
| CVE-2026-143949 | medium | `net.Server` `blockList` silently dropped on Worker transfer |
| CVE-2026-144283 | medium | A server that refuses a client with `socket.destroy()` in a `secureConnection` listener still runs that client's request handler |
| CVE-2026-123873 | low | Permission Model bypass: `v8.setHeapSnapshotNearHeapLimit()` writes heap snapshots outside `--allow-fs-write` |

The post scopes 14 of the 17 to all three lines. CVE-2026-143936 and CVE-2026-143949 are scoped to 26.x and 24.x, and CVE-2026-143946 to 26.x only.

The post says the HTTP/2 crash "works over TLS and cleartext HTTP/2 with default settings". It says the client-certificate bypass applies to a server configured with `requestCert`, a `ca` and `rejectUnauthorized` set to false, which checks `authorized` together with the certificate identity.

The releases also update the bundled llhttp, OpenSSL, undici and zstd "to address public vulnerabilities". The post does not list ids for those.

## Am I affected?

- Run `node --version` on every host, image and CI runner. Anything below 26.15.0, 24.24.0 or 22.24.0 on its line is affected.
- Lines other than 26.x, 24.x and 22.x get no fix in this release. The post says end-of-life versions "are always affected when a security release occurs".
- A tool that bundles its own Node.js has its own version. Desktop apps, IDEs and some coding agents do this.
- The two Permission Model ids concern code confined with `--allow-fs-read` and `--allow-fs-write`. The race, CVE-2026-143946, is scoped to 26.x.
- CVE-2026-143942 applies if your server requests client certificates with `rejectUnauthorized` set to false and decides access from `authorized`.

## If you are affected

- Upgrade Node.js to the fixed release on your line and rebuild container images.
- For a tool that bundles Node.js, install the vendor's next update and check its bundled version.
- No source read reports exploitation of any of the 17.

## Prevention

- Track the [Node.js security release page](https://nodejs.org/en/blog/vulnerability/), which announces release dates ahead of time.
- Do not use the Node.js permission model as the only boundary around untrusted code. See [agent sandboxing](../prevention/agent-sandboxing.md).

## Sources

- [Node.js: Wednesday, December 9, 2026 Security Releases](https://nodejs.org/en/blog/vulnerability/december-2026-security-releases), read 2026-12-09. Ids, severities, titles, scope sentences, dependency updates. Single source: the vendor.
- [Node.js release index](https://nodejs.org/dist/index.json), read 2026-12-09. Versions, dates and the security flag.
- Not opened: the three release posts and the CVE records.
