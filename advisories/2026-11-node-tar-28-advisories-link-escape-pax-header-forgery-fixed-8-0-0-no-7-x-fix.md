---
id: 2026-11-node-tar-28-advisories-link-escape-pax-header-forgery-fixed-8-0-0-no-7-x-fix
title: "node-tar: 28 advisories on 2026-11-28, link escapes and forged headers; fixed in 8.0.x, and npm still bundles 7.x"
date_disclosed: 2026-11-28
last_updated: 2026-12-06
severity: high
status: mitigated
ecosystems: [npm, nodejs]
tools_affected: ["tar (node-tar) before 8.0.0", "npm 12.2.3, which bundles tar ^7.5.22", "pacote 22.0.1 (tar ^7.4.3)", "node-gyp 13.1.0 (tar ^7.5.7)", "@mapbox/node-pre-gyp 2.0.3 (tar ^7.4.0)", "applications that extract untrusted tar archives with node-tar"]
tags: [node-tar, tar, npm, archive-extraction, symlink, path-traversal, pax-header, denial-of-service, transitive-dependency, no-fix-on-7x]
---

## TL;DR
`tar` (node-tar) before 8.0.0 lets a crafted archive create links that point outside the extraction directory, forge entry paths, or hang the process, per [the maintainer's advisories](https://github.com/isaacs/node-tar/security/advisories). The fixes are in 8.0.0 and 8.0.2. The 7.x line has a fix for one of the 18 advisories in the database. npm 12.2.3, pacote, node-gyp and node-pre-gyp all pin 7.x. Upgrade direct uses to 8.0.5, which needs Node 22.

## What happened

The four pages read of the maintainer's six-page advisory tab show 28 advisories dated 2026-11-28, all labelled Moderate. They show two more dated 2026-11-30 and three dated 2026-12-02, all Low.

The GitHub Advisory Database listed 18 of the 28 on 2026-12-01 and 2026-12-02. It labels 17 High and one Moderate, with CVSS 4.0 vectors. The other ten advisories of 2026-11-28 and the five Low ones had no database entry when read on 2026-12-02.

The 18 database rows, from [OSV](https://api.osv.dev/v1/vulns/GHSA-mpg7-vg3p-wc3m):

| GHSA | CVE | Kind | Affected | Fixed |
|---|---|---|---|---|
| GHSA-3wwj-8j6r-q339 | CVE-2026-140250 | Link target outside the extraction directory | from 7.5.5 | 8.0.0 |
| GHSA-4pf9-5fpx-xmr6 | CVE-2026-140249 | Link target outside the extraction directory | from 7.5.5 | 8.0.0 |
| GHSA-6wwr-g865-f46r | CVE-2026-140248 | Link target outside the extraction directory | from 7.5.22 | 8.0.0 |
| GHSA-gvrf-jx37-rjv5 | CVE-2026-140247 | Link target outside the extraction directory | all versions | 8.0.0 |
| GHSA-hqgx-p3r3-2cfg | CVE-2026-140246 | Link target outside the extraction directory | all versions | 8.0.0 |
| GHSA-jmj2-9c5q-vw73 | CVE-2026-140245 | Link target outside the extraction directory | from 7.5.5 | 8.0.0 |
| GHSA-mhqm-9wj8-w7r4 | CVE-2026-140244 | Link target outside the extraction directory | all versions | 8.0.0 |
| GHSA-ffhw-4r4q-5cwv | CVE-2026-140239 | Header read differently from other tar programs, or forged entry fields | all versions | 8.0.0 |
| GHSA-mpg7-vg3p-wc3m | CVE-2026-140238 | Header read differently from other tar programs, or forged entry fields | all versions | 8.0.0 |
| GHSA-p96f-8xj2-g85p | CVE-2026-140237 | Header read differently from other tar programs, or forged entry fields | from 7.0.0 | 8.0.0 |
| GHSA-ph3c-p786-j4rp | CVE-2026-140242 | Header read differently from other tar programs, or forged entry fields | from 7.0.0 | 7.5.24 |
| GHSA-qv2w-fc3h-pm27 | CVE-2026-140236 | Header read differently from other tar programs, or forged entry fields | all versions | 8.0.0 |
| GHSA-rgjp-p5j7-w36x | CVE-2026-140235 | Header read differently from other tar programs, or forged entry fields | from 7.5.0 | 8.0.0 |
| GHSA-wpwg-r92p-fjjh | CVE-2026-140234 | Header read differently from other tar programs, or forged entry fields | all versions | 8.0.0 |
| GHSA-25mm-r35j-6hgm | CVE-2026-140252 | Hang, crash or resource exhaustion | from 7.5.22 | 8.0.0 |
| GHSA-72fp-85cc-g945 | CVE-2026-140241 | Hang, crash or resource exhaustion | from 7.5.22 | 8.0.0 |
| GHSA-7c32-79xj-j3jp | CVE-2026-140240 | Hang, crash or resource exhaustion | all versions | 8.0.2 |
| GHSA-98v3-7xjr-fg83 | CVE-2026-140251 | Hang, crash or resource exhaustion | from 7.5.22 | 8.0.0 |

The Kind column groups the advisory titles. Seven rows are link escapes, seven are header rows and four are hangs or crashes.

[GHSA-mpg7-vg3p-wc3m](https://github.com/isaacs/node-tar/security/advisories/GHSA-mpg7-vg3p-wc3m) is the one that names npm. Its impact text says "Windows users installing a malicious npm package, are impacted" and names "arbitrary code execution during `npm install`". It also says "POSIX+npm is incidentally safe; direct node-tar use without `strip` is not."

Version facts, from [the npm registry](https://registry.npmjs.org/tar) on 2026-12-02:

- 7.5.24 was published on 2026-11-26 and is the newest 7.x. Every range above that ends at 8.0.0 or 8.0.2 includes it.
- 8.0.0 was published on 2026-11-28. `latest` is 8.0.5, published on 2026-12-02.
- [The 8.0.0 release notes](https://github.com/isaacs/node-tar/releases) drop support for Node below 22, remove callbacks and Node streams, and remove the `sync` option. The registry manifest for 8.0.0 gives `engines.node` as `>=22`, and 7.5.24 gives `>=18`. The releases page says nothing about support or backports for 7.x.

Packages that pin 7.x, from the registry's `latest` manifests on 2026-12-02:

| Package | Version | `dependencies.tar` |
|---|---|---|
| npm | 12.2.3 | `^7.5.22`, bundled |
| pacote | 22.0.1 | `^7.4.3` |
| node-gyp | 13.1.0 | `^7.5.7` |
| @mapbox/node-pre-gyp | 2.0.3 | `^7.4.0` |

None of the four ranges accepts 8.x. No npm, pacote or node-gyp statement on these advisories was read.

## Am I affected?

```bash
npm ls tar --all 2>/dev/null | grep 'tar@'
grep -n '"node_modules/tar"' -A2 package-lock.json
```

Any `tar` below 8.0.0 is inside the ranges. Exposure needs the process to extract an archive someone else controls. That covers upload handlers, plugin or template installers, backup restore and agents that unpack downloaded archives.

For the npm case, the maintainer's advisory names Windows and installing a malicious package. npm carries its own copy of `tar` inside its install directory, so `npm ls` in a project does not show it. `npm --version` gives the npm release, and the table above gives the pin for 12.2.3.

## If you are affected

1. Direct dependency: upgrade to `tar` 8.0.5. It needs Node 22 and the promise-based API. The release notes point to a migration section in the README.
2. Stuck on 7.x: move to 7.5.24, which fixes CVE-2026-140242 only. Stop extracting untrusted archives with it, or extract in a sandbox with no credentials and a throwaway directory. The advisories read give no workaround, so this step and the next are cautions, not the maintainer's.
3. Transitive copy under npm, pacote or node-gyp: an `overrides` entry to 8.x is not safe to assume, because 8.0.0 removed the callback and stream API. Wait for those packages to release, and watch their changelogs.
4. On Windows, install only packages you already trust until npm ships a `tar` outside the range. This step is this file's caution. The advisory gives no workaround.
5. If an untrusted archive was extracted, look for links in the output directory that resolve outside it: `find <dir> -type l -exec realpath {} \;`

## Prevention

- Extract untrusted archives in a container or temporary directory with no secrets mounted. See [agent sandboxing](../prevention/agent-sandboxing.md).
- Vet packages before install. See [the package vetting checklist](../prevention/package-vetting-checklist.md) and [npm hardening](../prevention/npm-hardening.md).

## Update 2026-12-03

The GitHub Advisory Database listed two more of the advisories on 2026-12-02, which makes 20 rows, per [OSV's package query](https://api.osv.dev/v1/vulns/GHSA-xm6h-2993-3ch9). Both are labelled High and fixed in 8.0.0.

| GHSA | CVE | Kind | Affected | Fixed |
|---|---|---|---|---|
| GHSA-xm6h-2993-3ch9 | CVE-2026-140230 | Hang, crash or resource exhaustion | all versions | 8.0.0 |
| GHSA-9hmx-4f52-v64x | CVE-2026-140231 | Hang, crash or resource exhaustion | all versions | 8.0.0 |

The pins had not moved on 2026-12-03. The registry's `latest` manifests gave npm 12.2.3 `^7.5.22`, pacote 22.0.2 `^7.4.3` and node-gyp 13.1.0 `^7.5.7`. `tar` `latest` was 8.1.0, published on 2026-12-02.

## Update 2026-12-06

The GitHub Advisory Database listed one more of the advisories on 2026-12-05: GHSA-9239-v992-p74f, [CVE-2026-140229](https://cveawg.mitre.org/api/cve/CVE-2026-140229). The record is dated 2026-12-01 and scores it 7.1 (CVSS 4.0). It says compressed input can exhaust memory despite the `maxDecompressionRatio` limit, and that 8.0.0 fixes it.

The pins had not moved on 2026-12-06. The registry's `latest` manifests gave npm 12.2.3 `^7.5.22`, pacote 22.0.2 `^7.4.3` and node-gyp 13.1.0 `^7.5.7`. `tar` `latest` was 8.1.3, published on 2026-12-05.

## Sources

- [isaacs/node-tar advisory tab](https://github.com/isaacs/node-tar/security/advisories): pages 1 to 4 of 6 read on 2026-12-02 for id, label and date.
- [GHSA-mpg7-vg3p-wc3m, vendor page](https://github.com/isaacs/node-tar/security/advisories/GHSA-mpg7-vg3p-wc3m): label, range, the npm and Windows sentences.
- [OSV copy of GHSA-mpg7-vg3p-wc3m](https://api.osv.dev/v1/vulns/GHSA-mpg7-vg3p-wc3m). The other 17 rows were read through the OSV package query for npm `tar`.
- [GitHub Advisory Database, reviewed npm listing](https://github.com/advisories?query=type%3Areviewed+ecosystem%3Anpm+sort%3Apublished-desc): the database dates and labels.
- [node-tar releases](https://github.com/isaacs/node-tar/releases): 8.0.0 to 8.0.5 notes.
- [npm registry, tar](https://registry.npmjs.org/tar): publish times and dist-tags. The `latest` manifests of npm, pacote, node-gyp and @mapbox/node-pre-gyp gave the pins.
- Not opened: the other 27 vendor pages of 2026-11-28, tab pages 5 and 6, and any npm CLI statement.
- [CVE-2026-140229](https://cveawg.mitre.org/api/cve/CVE-2026-140229), GitHub CNA, read 2026-12-06. npm registry `latest` manifests for `npm`, `pacote`, `node-gyp` and `tar`, read 2026-12-06.
