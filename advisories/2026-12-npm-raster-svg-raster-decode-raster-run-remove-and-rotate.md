---
id: 2026-12-npm-raster-svg-raster-decode-raster-run-remove-and-rotate
title: "Malicious `raster-svg`, `raster-decode` and `raster-run` npm packages: remove them and rotate browser-saved passwords on Windows"
kind: malicious-artifact
date_disclosed: 2026-12-18
last_updated: 2026-12-20
severity: high
status: active
ecosystems: [npm]
tools_affected: ["npm projects that depend on raster-svg, raster-decode or raster-run", "Windows developer machines"]
tags: [supply-chain, malicious-package, npm, windows, credential-rotation]
---

## TL;DR

Remove the npm packages `raster-svg`, `raster-decode` and `raster-run`, which [SafeDep](https://safedep.io/blog/raster-svg-npm-svg-dropper) reported as malicious on 2026-12-18. If the installer they carry ran on a Windows machine, rebuild it and rotate browser-saved passwords, sessions and Discord credentials from a clean device.

## Packages and versions

| Ecosystem | Name | Bad versions | Clean version or action | Registry state (2026-12-20) | Record |
|---|---|---|---|---|---|
| npm | `raster-svg` | 0.0.0-stage, 1.0.0 | remove, no clean release | still served, `latest` is 1.0.0 | MAL-2026-22073 |
| npm | `raster-decode` | 0.0.0-stage, 1.0.0 | remove, no clean release | still served, `latest` is 1.0.0 | MAL-2026-22071 |
| npm | `raster-run` | 0.0.0-stage | remove, no clean release | still served, `latest` is 0.0.0-stage | MAL-2026-22072 |

The registry `time` field dates every version 2026-12-18, between 03:52 and 03:57 UTC. The maintainer on all three is `lofy0001`. The OSV records list no version numbers, so this table takes them from the registry.

## Am I affected?

```bash
npm ls raster-svg raster-decode raster-run
grep -nE '"(raster-svg|raster-decode|raster-run)"' package.json package-lock.json
```

SafeDep lists these paths on an affected Windows machine:

- `%LOCALAPPDATA%\Microsoft\Windows\Caches\advapi32.dll`
- `%LOCALAPPDATA%\Microsoft\Windows\Caches\advapi32_orig.dll`
- `%APPDATA%\Microsoft\Crypto\Keys\xd.txt`

It also lists a current-user Run value named `SecurityHealthSystray` and a `UserInitMprLogonScript` value under the current user's Environment key.

SafeDep says the payload targets Windows.

## If you are affected

SafeDep's steps:

1. Remove the packages from every project and check for other projects that depend on them.
2. Delete any installer file the packages wrote to disk.
3. If the installer or `raster-run` ran, treat the Windows host as compromised. Remove the paths and registry values above, or rebuild the machine.
4. From a clean device, change the Discord password and two-factor backup codes, change browser-saved passwords, sign out of browser sessions everywhere, and move cryptocurrency funds to a new wallet.

A developer's browser often holds sessions for GitHub, npm and cloud consoles. Revoke those sessions and tokens too. See [if you installed a bad npm package](../playbooks/if-you-installed-a-bad-npm-package.md).

## Prevention

- See [package vetting checklist](../prevention/package-vetting-checklist.md) and [npm hardening](../prevention/npm-hardening.md).

## Sources

- [SafeDep, "CryRaster: A Four-Stage npm Attack That Drops a Windows RAT"](https://safedep.io/blog/raster-svg-npm-svg-dropper), 2026-12-18, read through a summarizing fetch on 2026-12-20. Single researcher source.
- OSV records MAL-2026-22071, MAL-2026-22072 and MAL-2026-22073, published 2026-12-18, read through `api.osv.dev/v1/query` on 2026-12-20. Registry-side confirmation.
- `registry.npmjs.org` for each package, read 2026-12-20: versions, times, `dist-tags` and maintainer.
