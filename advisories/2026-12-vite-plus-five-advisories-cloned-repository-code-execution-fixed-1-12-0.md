---
id: 2026-12-vite-plus-five-advisories-cloned-repository-code-execution-fixed-1-12-0
title: "Vite+: five more advisories let a cloned repository run code through the vp CLI; four fixed in 1.11.1, the fifth in 1.12.0"
date_disclosed: 2026-12-29
last_updated: 2026-12-30
severity: high
status: patched
ecosystems: [npm, vite, vite-plus]
tools_affected: ["vite-plus before 1.11.1 (four advisories)", "vite-plus through 1.11.1 (GHSA-wjh6-3hx9-jchm)", "developers, CI jobs and coding agents that run vp inside a cloned repository"]
tags: [cve, vite-plus, vite, untrusted-repository, npmrc, registry-override, code-execution, shell-completion, incomplete-fix, patched, batch]
---

## TL;DR

Five High advisories for `vite-plus` were published on 2026-12-29 and 2026-12-30. Each lets a cloned repository run code as the developer when the `vp` CLI is used inside it. Four are fixed in 1.11.1 and the fifth in 1.12.0, per [GHSA-wjh6-3hx9-jchm](https://api.osv.dev/v1/vulns/GHSA-wjh6-3hx9-jchm). Two of them reopen the registry trust flaw that 1.5.1 fixed on 2026-11-09. Upgrade to 1.12.0, on npm since 2026-12-24.

## What happened

Rows are from the OSV copies of the vendor advisories, read 2026-12-30.

| GHSA | CVE | Affected | Fixed | Trigger, per the advisory |
|---|---|---|---|---|
| GHSA-9hp4-wvx6-pwcw | CVE-2026-162180 | 1.2.0 before 1.11.1 | 1.11.1 | `vp install`, or any command that provisions the project's package manager, downloads it from the registry named in the repository's `.npmrc` and runs it |
| GHSA-ff83-cvp9-h5h3 | CVE-2026-162142 | 0.1.0 before 1.11.1 | 1.11.1 | an unpinned pnpm download from the repository's registry is stored in a shared directory and reused by other projects |
| GHSA-w3fr-4c3g-xhw3 | CVE-2026-162119 | 0.2.2 before 1.11.1 | 1.11.1 | `vp migrate` or `vp --version` loads a `.pnp.cjs` file from the repository or a parent directory, when the project declares `vite-plus` and the package is not resolved from `node_modules` |
| GHSA-h9gv-f842-2hfx | CVE-2026-162169 | 0.1.15 before 1.11.1 | 1.11.1 | pressing Tab after `vp run`, with dynamic shell completion enabled, runs a `vite-plus` package committed in the repository's `node_modules` |
| GHSA-wjh6-3hx9-jchm | CVE-2026-162118 | 0.1.0 through 1.11.1 | 1.12.0 | when npm launches Vite+ in a project, npm forwards the project's registry setting through the environment |

GHSA-9hp4-wvx6-pwcw calls its flaw "the same trust boundary you fixed for the setup bootstrap pnpm in CVE-2026-137191". GHSA-ff83-cvp9-h5h3 says the planted binary keeps running "after the repository is deleted and the attacker's registry is gone", and that a shared `VP_HOME` on a cached CI runner carries it across jobs.

GHSA-wjh6-3hx9-jchm says 1.11.1 "stopped reading project `.npmrc` files directly for managed package manager downloads", and that npm could still pass the setting. Its reporter confirmed the behaviour on 1.11.1. The fix ignores `NPM_CONFIG_REGISTRY` for these downloads. To use a custom registry for them, set `VP_PM_REGISTRY` or configure the registry in user or global npm configuration.

The reporter of GHSA-h9gv-f842-2hfx writes that credential theft, privilege escalation and exploitation in the wild were not tested.

npm published `vite-plus` 1.11.1 on 2026-12-18 and 1.12.0 on 2026-12-24. Its `latest` tag was 1.12.0 on 2026-12-30.

## Am I affected?

```bash
vp --version
npm ls -g vite-plus
```

- Any version before 1.12.0, if you run `vp` in repositories you did not write.
- GHSA-ff83-cvp9-h5h3 leaves a package manager in the shared Vite+ data directory. A machine that ran `vp` or the pnpm shim in an untrusted repository before 1.11.1 may still hold it.

## If you are affected

1. Upgrade to 1.12.0 or later.
2. Until then, do not run `vp`, and do not launch Vite+ through npm, in a repository you do not trust. The second part is the vendor's workaround for GHSA-wjh6-3hx9-jchm.
3. If you ran an older version in an untrusted repository, delete the package managers cached under the Vite+ data directory so they download again. This is a cautious step. The advisories read do not list it.
4. On CI, do not share a Vite+ home directory between jobs that build untrusted branches.

## Prevention

- A coding agent that clones a repository and runs its toolchain meets the same triggers. Run it in a sandbox with no credentials. See [agent sandboxing](../prevention/agent-sandboxing.md).
- Keep registry settings in user or global npm configuration. See [npm hardening](../prevention/npm-hardening.md).

## Sources

- OSV copies of the advisories, read 2026-12-30: [GHSA-9hp4-wvx6-pwcw](https://api.osv.dev/v1/vulns/GHSA-9hp4-wvx6-pwcw), [GHSA-ff83-cvp9-h5h3](https://api.osv.dev/v1/vulns/GHSA-ff83-cvp9-h5h3), [GHSA-w3fr-4c3g-xhw3](https://api.osv.dev/v1/vulns/GHSA-w3fr-4c3g-xhw3), [GHSA-h9gv-f842-2hfx](https://api.osv.dev/v1/vulns/GHSA-h9gv-f842-2hfx), [GHSA-wjh6-3hx9-jchm](https://api.osv.dev/v1/vulns/GHSA-wjh6-3hx9-jchm)
- [GitHub Advisory Database, reviewed npm listing](https://github.com/advisories?query=type%3Areviewed+ecosystem%3Anpm+sort%3Apublished-desc), read 2026-12-30. It showed four of the five rows
- [npm registry, vite-plus](https://registry.npmjs.org/vite-plus), read 2026-12-30
- Earlier file: [Vite+ CVE-2026-137191 and CVE-2026-137190](2026-12-vite-plus-cloned-repository-npmrc-code-execution-cve-2026-137190-137191-fixed-1-5-1.md)
- Not opened: the vendor advisory pages and the five fix pull requests
