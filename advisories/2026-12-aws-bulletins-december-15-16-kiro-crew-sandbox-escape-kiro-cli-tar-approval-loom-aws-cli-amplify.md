---
id: 2026-12-aws-bulletins-december-15-16-kiro-crew-sandbox-escape-kiro-cli-tar-approval-loom-aws-cli-amplify
title: "AWS bulletins, 2026-12-15 and 2026-12-16: Kiro Crew sandbox escape (CVE-2026-149931), Kiro CLI `tar` approval gap, nine Loom for AWS flaws, AWS CLI and Amplify CLI"
date_disclosed: 2026-12-15
last_updated: 2026-12-17
severity: critical
status: patched
ecosystems: [aws, kiro, npm, pypi, windows, self-hosted]
tools_affected: ["Kiro Crew before 0.8.0", "Kiro CLI before 2.18.1", "Loom for AWS before 1.10.3", "AWS CLI v2 before 2.39.2 on Windows", "AWS CLI v1 before 1.46.3 on Windows", "`@aws-amplify/cli` from 14.4.0 before 14.6.0"]
tags: [cve, aws-bulletin, kiro, kiro-crew, agent-sandbox, approval-bypass, prompt-injection, loom-for-aws, aws-cli, amplify, cna-amazon]
---

## TL;DR

AWS published six bulletins on 2026-12-15 and 2026-12-16 that cover 14 CVEs in tools this audience runs. The highest is [CVE-2026-149931](https://aws.amazon.com/security/security-bulletins/2026-223-aws/): content an agent processes could run commands as the Kiro Crew gateway account, outside the agent sandbox, before 0.8.0. [CVE-2026-152905](https://aws.amazon.com/security/security-bulletins/2026-221-aws/) let Kiro CLI before 2.18.1 run programs without a prompt when `tar` was trusted. Upgrade each tool to the version in the table, and follow the Kiro Crew and Loom steps after upgrading.

## What happened

| Bulletin | Product | CVE | CNA score (CVSS 4.0) | Affected | Fixed |
|---|---|---|---|---|---|
| [2026-223-AWS](https://aws.amazon.com/security/security-bulletins/2026-223-aws/), 2026-12-16 | Kiro Crew | CVE-2026-149931 | 9.4 | before 0.8.0 | 0.8.0 |
| [2026-221-AWS](https://aws.amazon.com/security/security-bulletins/2026-221-aws/), 2026-12-16 | Kiro CLI | CVE-2026-152905 | 7.3 | before 2.18.1 | 2.18.1 |
| [2026-224-AWS](https://aws.amazon.com/security/security-bulletins/2026-224-aws/), 2026-12-16 | AWS CLI on Windows | CVE-2026-149930 | 7.3 | v1 before 1.46.3, v2 before 2.39.2 | 1.46.3, 2.39.2 |
| [2026-220-AWS](https://aws.amazon.com/security/security-bulletins/2026-220-aws/), 2026-12-15 | AWS CLI v2 on Windows | CVE-2026-151629 | 8.5 | 2.36.0 before 2.39.1 | 2.39.1 |
| [2026-219-AWS](https://aws.amazon.com/security/security-bulletins/2026-219-aws/), 2026-12-15 | AWS Amplify CLI | CVE-2026-151630 | 8.7 | 14.4.0 before 14.6.0 | 14.6.0 |
| [2026-218-AWS](https://aws.amazon.com/security/security-bulletins/2026-218-aws/), 2026-12-15 | Loom for AWS | CVE-2026-150476 to CVE-2026-150484, nine ids | 8.2 and 7.6 for the two records read | before 1.10.3 | 1.10.3 for all nine |

**Kiro Crew.** The bulletin says a crafted workflow script "could reach functionality the sandbox is meant to block". This "might allow a remote unauthenticated actor, through crafted content processed by an agent, to run arbitrary commands as the account running the Kiro Crew gateway".

**Kiro CLI.** Kiro CLI keeps a list of command options that always need approval. The bulletin says "the entry for the tar command omitted options that run an external program". It applies "When a user has trusted tar". The [2.18 changelog page](https://kiro.dev/changelog/cli/2-18/) dates patch 2.18.1 to 2026-08-14 and lists the change: `tar --use-compress-program` and `tar --to-command` "now require approval". The CVE record was published on 2026-12-16.

**AWS CLI on Windows.** CVE-2026-149930 is in external alias argument handling and "might allow a context-dependent actor to execute arbitrary commands with the privileges of the local user". CVE-2026-151629 is in `aws update`: a crafted file in the directory the command runs from "might execute with the privileges of the user running it".

**Amplify CLI.** The Gen1 to Gen2 migration generator "did not keep the per-user scoping of Gen1 private and protected storage paths". In a migrated application any signed-in user might act on other users' private and protected files.

**Loom for AWS.** Nine flaws, most in authorization between resource groups. Five of them:

- CVE-2026-150478: a signed-in user could read other groups' agent conversations, logs and traces.
- CVE-2026-150479: an administrator could make Loom send the LiteLLM proxy administrative key to a host they choose.
- CVE-2026-150477: a signed-in user could approve or reject another user's pending tool call.
- CVE-2026-150481: tool-approval policies were not enforced for Google ADK agents.
- CVE-2026-150484: the agent WebSocket accepted connections without checking session, permission or group.

Registry dates: npm lists `@aws-amplify/cli` 14.6.0 on 2026-11-10, and PyPI lists `awscli` 1.46.3 on 2026-11-05. The AWS CLI v2 and Kiro release channels were not read for dates beyond the Kiro changelog page.

## Am I affected?

- Kiro Crew: the gateway runs a version before 0.8.0 and any agent processes outside content.
- Kiro CLI: the version is before 2.18.1 and `allowedCommands` trusts `tar`, for example with the pattern `^tar .*`.
- AWS CLI: you run it on Windows, v1 before 1.46.3 or v2 before 2.39.2.
- Amplify: you migrated a Gen1 application to Gen2 with `@aws-amplify/cli` from 14.4.0 before 14.6.0 and it has private or protected storage paths. Open `amplify/storage/resource.ts` and look for `allow.authenticated` on `private/{entity_id}/*` or `protected/{entity_id}/*`.
- Loom for AWS: your deployment is before 1.10.3, most of all if it has more than one resource group.

## If you are affected

1. **Kiro Crew:** upgrade to 0.8.0 or later. The bulletin then says to stop the gateway (`kirocrew stop`), delete `token_signing.key` from the data directory (default `~/.kiro/crew/`), start it again and sign in with `kirocrew token`. It says `kirocrew logout` alone is not enough. Rotate every credential the gateway account can reach: stored secrets, messaging tokens, model provider keys, cloud credentials, source control tokens, SSH keys and MCP server credentials. Check the host for unexpected processes, files, scheduled jobs and outbound network connections from the gateway account.
2. **Kiro CLI:** upgrade to 2.18.1 or later. Until then, remove broad `tar` patterns from `allowedCommands`.
3. **AWS CLI on Windows:** upgrade to 2.39.2 or 1.46.3. The bulletin for CVE-2026-149930 lists no workaround. For CVE-2026-151629, run `aws update` only from a trusted directory.
4. **Amplify:** upgrade to 14.6.0 or later. If you already migrated, the bulletin says to edit `amplify/storage/resource.ts` and redeploy. On `private/{entity_id}/*`, replace `allow.authenticated` with `allow.entity('identity')`, keeping the same actions. On `protected/{entity_id}/*`, use `allow.entity('identity')` for the owner's actions and limit `allow.authenticated` to read.
5. **Loom for AWS:** upgrade. The bulletin says 1.10.3 resolves all nine and recommends 1.10.6 or later for the Google ADK approval flaw. Then follow its per-CVE steps. Rotate the LiteLLM proxy administrative key and redeploy agents that use approval policies. Check each agent's execution role and resource group. Rotate secrets that appeared in conversations or traces while more than one group shared the deployment.

For a host where an agent may have run commands you did not approve, see [if your local AI agent was exploited](../playbooks/if-your-local-ai-agent-was-exploited.md) and [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md).

## Prevention

- Trust exact commands in an agent's allow list, not a base command with any arguments.
- Run agent gateways under an account that holds only what the gateway needs. See [agent sandboxing](../prevention/agent-sandboxing.md).

## Sources

- AWS security bulletins [2026-218-AWS](https://aws.amazon.com/security/security-bulletins/2026-218-aws/), [2026-219-AWS](https://aws.amazon.com/security/security-bulletins/2026-219-aws/), [2026-220-AWS](https://aws.amazon.com/security/security-bulletins/2026-220-aws/), [2026-221-AWS](https://aws.amazon.com/security/security-bulletins/2026-221-aws/), [2026-223-AWS](https://aws.amazon.com/security/security-bulletins/2026-223-aws/) and [2026-224-AWS](https://aws.amazon.com/security/security-bulletins/2026-224-aws/), read 2026-12-17.
- CVE Services records for [CVE-2026-149931](https://cveawg.mitre.org/api/cve/CVE-2026-149931), [CVE-2026-152905](https://cveawg.mitre.org/api/cve/CVE-2026-152905), CVE-2026-149930, CVE-2026-151629, CVE-2026-151630, CVE-2026-150479 and CVE-2026-150484 (CNA: Amazon), read 2026-12-17. The other seven Loom records were not fetched.
- [Kiro CLI 2.18 changelog](https://kiro.dev/changelog/cli/2-18/), read 2026-12-17.
- npm registry `time` for `@aws-amplify/cli` and the PyPI simple index for `awscli`, read 2026-12-17.
- Single source: the vendor, as its own CNA.
- Bulletin 2026-222-AWS (OpenSearch Security plugin, CVE-2026-151802) is not covered here.
- Earlier files: [Loom for AWS, October](2026-10-loom-for-aws-agent-control-plane-unauthenticated-super-admin.md), [Kiro IDE and CLI bulletin batch](2026-09-kiro-ide-cli-aws-bulletin-cve-batch.md), [Kiro Crew, October](2026-10-kiro-crew-whatsapp-group-member-controls-other-sessions-cve-2026-112380-fixed-0-7-2.md).
