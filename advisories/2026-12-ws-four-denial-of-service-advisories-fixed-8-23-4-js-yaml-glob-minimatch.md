---
id: 2026-12-ws-four-denial-of-service-advisories-fixed-8-23-4-js-yaml-glob-minimatch
title: "ws: four High denial-of-service advisories, fixed in 8.23.4, 7.5.16, 6.2.9 and 5.2.10; js-yaml, glob and minimatch rows the same days"
date_disclosed: 2026-12-30
last_updated: 2026-12-31
severity: high
status: patched
ecosystems: [npm, nodejs]
tools_affected: ["ws before 5.2.10, 6.0.0 before 6.2.9, 7.0.0 before 7.5.16 and 8.0.0 before 8.23.4", "js-yaml 3.0.0 before 3.15.3 and 4.0.0 before 4.3.3", "glob 9.2.0 before 15.0.14", "minimatch 11.0.0 before 11.0.23"]
tags: [npm, denial-of-service, websocket, yaml, glob, primitive, advisory-batch, cve]
---

## TL;DR

A remote peer can stall or crash a Node.js process that uses `ws` before 8.23.4, per [GHSA-25qv-j4h4-x525](https://api.osv.dev/v1/vulns/GHSA-25qv-j4h4-x525) and three more advisories published on 2026-12-30 and 2026-12-31. Upgrade `ws` to 8.23.4, 7.5.16, 6.2.9 or 5.2.10. `js-yaml` 3.x before 3.15.3 and 4.x before 4.3.3 can be crashed by a YAML document of about 1 MB. Eight lower-rated `glob` and `minimatch` rows are in the table.

## What happened

Fourteen advisories for four packages reached the reviewed npm listing on 2026-12-30 and 2026-12-31. Thirteen are in the table below: five rated High, five Moderate and three Low. The fixed releases were already on npm.

| Package | CVE | Advisory | Label | Affected | Published |
|---|---|---|---|---|---|
| `ws` | CVE-2026-162253 | [GHSA-rx28-c24h-x234](https://api.osv.dev/v1/vulns/GHSA-rx28-c24h-x234) | High | before 5.2.9; 6.0.0 before 6.2.8; 7.0.0 before 7.5.15; 8.0.0 before 8.23.2 | 2026-12-30 |
| `ws` | CVE-2026-162252 | [GHSA-w7p6-25gg-jppr](https://api.osv.dev/v1/vulns/GHSA-w7p6-25gg-jppr) | High | 5.0.0 before 5.2.9; 6.0.0 before 6.2.8; 7.0.0 before 7.5.15; 8.0.0 before 8.23.2 | 2026-12-30 |
| `ws` | CVE-2026-162251 | [GHSA-25qv-j4h4-x525](https://api.osv.dev/v1/vulns/GHSA-25qv-j4h4-x525) | High | 2.0.0 before 5.2.10; 6.0.0 before 6.2.9; 7.0.0 before 7.5.16; 8.0.0 before 8.23.4 | 2026-12-31 |
| `ws` | CVE-2026-162250 | [GHSA-8862-65x6-997w](https://api.osv.dev/v1/vulns/GHSA-8862-65x6-997w) | High | 2.0.0 before 5.2.10; 6.0.0 before 6.2.9; 7.0.0 before 7.5.16; 8.0.0 before 8.23.4 | 2026-12-31 |
| `js-yaml` | CVE-2026-162278 | [GHSA-2xrw-5p2q-h55j](https://api.osv.dev/v1/vulns/GHSA-2xrw-5p2q-h55j) | High | 3.0.0 before 3.15.3; 4.0.0 before 4.3.3 | 2026-12-30 |
| `glob` | CVE-2026-162277 | [GHSA-hp5p-9wvv-f553](https://api.osv.dev/v1/vulns/GHSA-hp5p-9wvv-f553) | Moderate | 14.0.6 before 14.0.8; 15.0.0 before 15.0.1 | 2026-12-30 |
| `glob` | CVE-2026-162274 | [GHSA-c2rc-mfgr-7g6v](https://api.osv.dev/v1/vulns/GHSA-c2rc-mfgr-7g6v) | Moderate | 14.0.0 before 14.0.9; 15.0.0 before 15.0.3 | 2026-12-30 |
| `glob` | CVE-2026-162270 | [GHSA-ph72-6qx5-m2gq](https://api.osv.dev/v1/vulns/GHSA-ph72-6qx5-m2gq) | Moderate | 10.4.0 before 15.0.5 | 2026-12-30 |
| `glob` | CVE-2026-162268 | [GHSA-w4g8-mp59-hhc3](https://api.osv.dev/v1/vulns/GHSA-w4g8-mp59-hhc3) | Low | 9.2.0 before 15.0.14 | 2026-12-31 |
| `minimatch` | CVE-2026-162249 | [GHSA-2mvf-44v5-7m6v](https://api.osv.dev/v1/vulns/GHSA-2mvf-44v5-7m6v) | Low | 11.0.6 before 11.0.11 | 2026-12-30 |
| `minimatch` | CVE-2026-162211 | [GHSA-49wm-jrhm-7jr8](https://api.osv.dev/v1/vulns/GHSA-49wm-jrhm-7jr8) | Low | 11.0.3 before 11.0.12 | 2026-12-30 |
| `minimatch` | CVE-2026-162209 | [GHSA-x3pc-7mcg-p4r2](https://api.osv.dev/v1/vulns/GHSA-x3pc-7mcg-p4r2) | Moderate | 11.0.8 before 11.0.14 | 2026-12-31 |
| `minimatch` | CVE-2026-162208 | [GHSA-69rp-mmxg-f33g](https://api.osv.dev/v1/vulns/GHSA-69rp-mmxg-f33g) | Moderate | 11.0.0 before 11.0.23. Also `@isaacs/nonrecursive-glob-match` 1.0.1 before 1.1.11 | 2026-12-31 |

A fifth `minimatch` row from 2026-12-30, CVE-2026-162207, is in [the 2026-12-30 records file](2026-12-agent-and-stack-records-december-30-pulumi-mcp-needle-ragflow-hermes-agent-mission-control-mongoose-cube.md).

### ws

All four carry the vector `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H`. The conditions differ.

| CVE | What a peer can do, per the advisory | Condition or workaround the advisory states |
|---|---|---|
| CVE-2026-162253 | make the other side keep a large buffer for each fragment of an unfinished message, until memory runs out | "Use the `maxFragments` option when possible to limit message fragmentation. Do not set it to `0`" |
| CVE-2026-162252 | crash the process with an uncaught `TypeError` | outside 8.17.0 to 8.23.2, disabling `permessage-deflate` prevents it. The advisory says it "is already disabled by default on the server" |
| CVE-2026-162251 | block the event loop for seconds with many tiny chunks. The advisory says it is easier over TLS | lower `maxBufferedChunks`, "if available" |
| CVE-2026-162250 | make decompression continue past the size limit | needs `permessage-deflate` enabled. Disabling it prevents the issue |

npm dates the fixed releases well before the advisories.

| Line | First two fixed in | Last two fixed in |
|---|---|---|
| 8.x | 8.23.2, 2026-12-09 | 8.23.4, 2026-12-18 |
| 7.x | 7.5.15, 2026-12-09 | 7.5.16, 2026-12-18 |
| 6.x | 6.2.8, 2026-12-09 | 6.2.9, 2026-12-18 |
| 5.x | 5.2.9, 2026-12-09 | 5.2.10, 2026-12-18 |

The ranges of the last two start at 2.0.0, and the first row covers every version before 5.2.9. No fix is listed for a line below 5.x.

### js-yaml

The advisory says a document that repeats one alias inside a sequence used as a mapping key costs time and memory quadratic in its size. It reports a 1.2 MB input killing a 4.3.2 process through `load`, and a 5.2 MB input doing the same to 3.14.0 through `safeLoad`. `try`/`catch` cannot handle the heap error. It says "Availability only; no code execution, no data exposure" and "The v5 default configuration is unaffected."

npm dates 4.3.3 and 3.15.3 to 2026-12-06. The `latest` tag is 5.6.2.

### glob and minimatch

The four `glob` rows are cases where an `ignore` setting does not exclude what the caller asked it to. Two ranges start at 9.2.0 and 10.4.0 and list one fixed version each, on the 15.x line. The `minimatch` rows are memory retention and cache mix-ups on the 11.x line. Only the summaries of these eight were read.

npm's `latest` tags on 2026-12-31 were `glob` 15.0.20 and `minimatch` 11.0.31, both above every fixed version in the table.

## Am I affected?

```bash
npm ls ws js-yaml glob minimatch
```

- `ws`: a server or client that exchanges WebSocket frames with a peer it does not control. No dependent package's pin was checked here.
- `js-yaml`: any service that parses YAML from a user, a repository or an upload with 3.x or 4.x.
- `glob`: code that relies on `ignore` to keep files out of a result, on a path an attacker can name.

## If you are affected

1. `ws`: upgrade to 8.23.4, 7.5.16, 6.2.9 or 5.2.10. On any line below 5.x, move to a fixed line.
2. `js-yaml`: upgrade to 4.3.3 or 3.15.3. Cap the size of YAML you accept from outside.
3. `glob`: upgrade to 15.0.14 or later. On 14.x, 14.0.9 fixes two of the four rows.
4. `minimatch` 11.x: upgrade to 11.0.25 or later, which also covers CVE-2026-162207.
5. For a copy pulled in by another package, add an `overrides` entry and run `npm ls` again.

## Prevention

- Set message size and fragment limits on any WebSocket server that faces the internet.
- See [npm hardening](../prevention/npm-hardening.md).

## Sources

- OSV package queries for `ws`, `js-yaml`, `glob` and `minimatch` (`api.osv.dev/v1/query`), read 2026-12-31. Rows were filtered by publication date in code
- npm registry `time` and `dist-tags` for [ws](https://registry.npmjs.org/ws), [js-yaml](https://registry.npmjs.org/js-yaml), [glob](https://registry.npmjs.org/glob) and [minimatch](https://registry.npmjs.org/minimatch), read 2026-12-31
- [GitHub Advisory Database, reviewed npm listing](https://github.com/advisories?query=type%3Areviewed+ecosystem%3Anpm+sort%3Apublished-desc), read 2026-12-31
- Not opened: the vendor advisory pages, the fix commits, any dependent package's manifest. The full text of the eight `glob` and `minimatch` advisories was not read
