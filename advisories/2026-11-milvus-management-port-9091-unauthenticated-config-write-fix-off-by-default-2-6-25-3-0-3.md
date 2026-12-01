---
id: 2026-11-milvus-management-port-9091-unauthenticated-config-write-fix-off-by-default-2-6-25-3-0-3
title: "Milvus: unauthenticated management port 9091 can switch off authentication; the fix in 2.6.25 and 3.0.3 is off by default"
date_disclosed: 2026-11-24
last_updated: 2026-12-01
severity: critical
status: mitigated
ecosystems: [milvus, vector-database, rag, go, docker]
tools_affected: ["Milvus 2.6.16 to before 2.6.25", "Milvus 3.0.0 to before 3.0.3", "Milvus 2.6.25 and later with common.security.managementMetricsOnly left false", "Milvus 3.0.3 and later with common.security.adminAuthEnabled left false"]
tags: [milvus, vector-database, rag, missing-authentication, management-port, opt-in-fix, credential-disclosure, no-cve, mitigated]
---

## TL;DR
Anyone who can reach the management port of a Milvus MixCoord or standalone process, normally 9091, can rewrite cluster configuration and switch authentication off, per [the vendor advisory](https://github.com/milvus-io/milvus/security/advisories/GHSA-v48h-wg8v-4qxq). The fix shipped in 2.6.25 and 3.0.3 behind a setting that defaults to `false`. The advisory says: "Upgrading alone does not protect a deployment: operators must enable the setting." A second flaw on the same port leaked stored secrets and is fixed by default. Neither has a CVE.

## What happened

Milvus published two advisories on 2026-11-24. [Remedio](https://remedio.io/research/vulnerability-disclosures/remote-code-execution-in-milvus/) published its write-up on 2026-11-29. The vendor credits eight reporters on the first advisory, Remedio's researcher among them.

| GHSA | Vendor score | What it is | Affected | Fix |
|---|---|---|---|---|
| GHSA-v48h-wg8v-4qxq | 9.8 Critical | Management endpoints accept unauthenticated configuration changes | 2.6.16 to before 2.6.25, 3.0.0 to before 3.0.3 | 2.6.25 and 3.0.3, only with the setting below turned on |
| [GHSA-wmff-wfqp-j3gr](https://github.com/milvus-io/milvus/security/advisories/GHSA-wmff-wfqp-j3gr) | 7.5 High | An unauthenticated configuration read returns secrets when the key is spelled with extra separators | same | 2.6.25 and 3.0.3, on by default |

The first advisory says data-plane authentication (`common.security.authorizationEnabled`) does not protect the management endpoints. A caller can disable that authentication, change `superUsers`, and redirect access-log output and telemetry exporters.

Its stated preconditions:

- The caller reaches the management listener of a MixCoord or standalone process. A QueryNode or Proxy management port alone does not expose the handler.
- The deployment uses etcd-backed configuration, which the advisory calls the normal deployment.
- To use the disabled authentication, the caller must also reach the data-service port.

The opt-in settings, both default `false`:

| Line | Setting | Effect when `true` |
|---|---|---|
| 3.0.3 and later | `common.security.adminAuthEnabled` | management routes, log level, profiling and the web console require root credentials |
| 2.6.25 and later | `common.security.managementMetricsOnly` | the listener serves only metrics and probes. Set it on every process and restart |

The second advisory says the disclosed values can include object-storage keys and service passwords.

Remedio's post says the configuration change is stored in etcd and overrides the file on disk, so reading `milvus.yaml` does not show it. Remedio writes that both issues are "fixed in 2.6.25 and 3.0.3" and does not mention the settings.

Ids and versions:

- Both vendor pages print "No known CVE". OSV had no record for either id on 2026-12-01.
- Remedio's page prints each GHSA id in two spellings. The vendor tab's spellings are the ones in this file.
- Docker Hub shows `milvusdb/milvus` tag `v2.6.25` pushed 2026-09-28 and `v3.0.3` on 2026-10-13. The newest tags on 2026-12-01 were `v2.6.27` and `v3.0.7`.
- Remedio also cites CVE-2026-26190, an earlier flaw on the same port, and [CVE-2026-69111](https://cveawg.mitre.org/api/cve/CVE-2026-69111), a VulnCheck record for an unauthenticated stop route on it. This corpus has no file for either.

## Am I affected?

- Running 2.6.16 to 2.6.24, or 3.0.0 to 3.0.2: yes to both flaws.
- Running 2.6.25 or later, or 3.0.3 or later: the secret read is fixed. The configuration write is still open until you set the option for your line.
- Check who can reach port 9091 on MixCoord or standalone pods. A metrics scraper needs it. Nothing else should.

```bash
kubectl get svc -A | grep 9091
grep -nE 'adminAuthEnabled|managementMetricsOnly' milvus.yaml
```

## If you are affected

1. Upgrade to a current release on your line.
2. Set `common.security.adminAuthEnabled=true` on 3.0.x, or `common.security.managementMetricsOnly=true` on every 2.6.x process, and restart. Confirm that an anonymous management request is refused.
3. Restrict port 9091 to monitoring and administration hosts.
4. If the port was reachable by untrusted parties, the advisories say to inspect the configuration stored in etcd, restore trusted values, and rotate object-storage keys, etcd and message-queue credentials and the root password. See [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md).
5. The vendor notes that re-enabling authentication alone does not undo password changes, written files or altered destinations.

## Prevention

- Treat a metrics port as an administration port until the vendor documents otherwise, and keep it off shared networks.
- After a security upgrade, read the advisory's Patches section for settings that must be turned on.
- See [credential hygiene](../prevention/credential-hygiene.md) for keeping storage keys out of reach of one service's configuration.

## Sources

- [Milvus advisory tab](https://github.com/milvus-io/milvus/security/advisories): ids, severities and dates. Read 2026-12-01.
- [GHSA-v48h-wg8v-4qxq](https://github.com/milvus-io/milvus/security/advisories/GHSA-v48h-wg8v-4qxq): impact, preconditions, both settings and their defaults. Fetched twice.
- [GHSA-wmff-wfqp-j3gr](https://github.com/milvus-io/milvus/security/advisories/GHSA-wmff-wfqp-j3gr): the secret read and its default-on fix.
- [Remedio, 2026-11-29](https://remedio.io/research/vulnerability-disclosures/remote-code-execution-in-milvus/): the researcher's account and the etcd persistence point.
- [Docker Hub, milvusdb/milvus tags](https://hub.docker.com/v2/repositories/milvusdb/milvus/tags/v2.6.25): tag push dates.
