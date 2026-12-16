---
id: 2026-12-bex-co-bex-repository-main-branch-ci-scripts-remove-and-rotate
title: "`bex-co/bex` repository: unauthorized commits to `main` on 2026-12-15 changed CI scripts; update past the 2026-12-16 revert and rotate CI secrets"
kind: malicious-artifact
date_disclosed: 2026-12-15
last_updated: 2026-12-16
severity: high
status: active
ecosystems: [github, github-actions, kubernetes, self-hosted]
tools_affected: ["clones and forks of `bex-co/bex` taken from `main` between 2026-12-15 09:31 UTC and the 2026-12-16 revert", "forks that run the repository's GitHub Actions workflows with their own secrets", "users of the hosted bex platform, pending a statement from the maintainer"]
tags: [supply-chain, malicious-repository, ci-cd, github-actions, credential-theft, deployment-platform]
---

## TL;DR
If you cloned, forked or deployed from `bex-co/bex` `main` on or after 2026-12-15 09:31 UTC, move to a commit at or after `720b1be` and check the files listed by [StepSecurity](https://www.stepsecurity.io/blog/bex-co-bex-compromise). If a fork ran the repository's workflows in that window, rotate every secret those workflows could read and delete the affected run logs.

## Packages and versions

| Ecosystem | Name | Bad versions | Clean version or action | Registry state (date checked) | Record |
|---|---|---|---|---|---|
| GitHub repository | `bex-co/bex`, branch `main` | commits from `58f4566` (2026-12-15 09:31 UTC) | update to `720b1be` or later, titled "Revert attacker exfil hooks (incident 2026-12-15)" | revert on `main`, dated 2026-12-16 (2026-12-16) | StepSecurity, SafeDep |
| File in the repository | `scripts/fetch-app-kubeconfig.sh`, `scripts/restore-keyvalue.sh` | changed on 2026-12-15, each reverted within three minutes | compare with a copy from before 2026-12-15 | not checked per file | StepSecurity, SafeDep |
| File in the repository | `scripts/lib/ssh-hostkey.sh`, `scripts/cluster-diagnose.sh`, `scripts/restore-openbao.sh`, `scripts/lib/public_log.py` | changed by commit `64453c1` | compare with a copy from before 2026-12-15 | still changed at 20:10 UTC on 2026-12-15, per SafeDep | SafeDep |
| Workflow files | `i180-e2-exfil.yml` and other workflows on `ops/*` branches authored as `bex-co[bot]` | 2026-12-15 from 11:03 UTC | delete if present in a fork | branches no longer on the repository, per SafeDep | StepSecurity, SafeDep |
| GitHub repository | `bex-co/beancount-io` | branches pushed by `bex-co[bot]` on 2026-12-15 | review recent branches and runs | not checked | StepSecurity |

StepSecurity says no package or dependency was involved. The commits were made under the maintainer's account and the organization's GitHub App. The firms say the changes targeted the project's own production credentials through its workflows. StepSecurity says the changed scripts stay silent on a developer laptop, in a fork and in pull request builds where the project's secret is absent. No statement from the maintainer was found beyond the revert commit's title.

## Am I affected?

- Your clone or fork of `bex-co/bex` includes commits made on 2026-12-15 and does not include `720b1be`.
- Your fork ran any workflow from the repository on GitHub Actions between 2026-12-15 09:31 UTC and the time you pulled the revert, with your own secrets configured.
- Your run logs from that window contain lines starting with `EXFILB64::` or long unexplained encoded runs. [The Hacker News](https://thehackernews.com/2026/12/bex-supply-chain-attack-dumps.html) relays this check from Socket.
- You deploy apps on the hosted bex platform. The firms say the project's production credentials and Kubernetes Secrets were written to public logs. No source says what customer data those reach.

## If you are affected

1. Pull `main` at or after `720b1be`, and compare the six script files in the table with a copy from before 2026-12-15.
2. Pause scheduled and deploy workflows in a fork until the files are clean, per SafeDep.
3. Delete workflow runs and logs from the window, then rotate every secret those workflows could read. See [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md) and [if your GitHub PAT leaked](../playbooks/if-your-github-pat-leaked.md).
4. Hosted bex users: rotate the secrets and environment variables stored in your bex services, as a precaution this file adds, and watch for a notice from the maintainer.

## Prevention

- Require pull requests and review for changes to `main`, including changes to scripts that workflows run. See [CI/CD hardening](../prevention/ci-cd-hardening.md).
- Keep production secrets in protected environments with branch rules, and treat public build logs as a place secrets can leak.
- Pin a self-hosted platform to a reviewed commit, not to `main`. See [auditing a vibe-coded repo](../playbooks/auditing-a-vibe-coded-repo.md).

## Sources

- [StepSecurity: bex-co/bex compromise](https://www.stepsecurity.io/blog/bex-co-bex-compromise), read 2026-12-16 for dates, file names, identities and scope only.
- [SafeDep: bex CI Compromise](https://safedep.io/blog/bex-ci-compromise), read 2026-12-16 for commit ids, times, file names and remediation only.
- [The Hacker News, 2026-12-15](https://thehackernews.com/2026/12/bex-supply-chain-attack-dumps.html), which also relays Socket. Socket's post was not opened.
- [`bex-co/bex` commit list](https://github.com/bex-co/bex/commits/main/), read 2026-12-16: newest commit `720b1be`, "Revert attacker exfil hooks (incident 2026-12-15)".
