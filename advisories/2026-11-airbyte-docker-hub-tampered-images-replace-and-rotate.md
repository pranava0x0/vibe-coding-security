---
id: 2026-11-airbyte-docker-hub-tampered-images-replace-and-rotate
title: "Tampered Airbyte images on Docker Hub, 2026-11-25: replace platform 2.5.0 and nine connector images, rotate connection credentials"
kind: malicious-artifact
date_disclosed: 2026-11-25
last_updated: 2026-12-02
severity: high
status: contained
ecosystems: [docker, airbyte]
tools_affected: ["Airbyte Core (open source) platform images tagged 2.5.0, pulled on 2026-11-25", "nine Airbyte connector images pulled on 2026-11-25", "private registries that mirror airbyte/* images"]
tags: [supply-chain, malicious-artifact, docker-hub, tampered-image, airbyte, credential-rotation, vendor-incident]
---

## TL;DR
Replace any Airbyte platform 2.5.0 image or listed connector image pulled from Docker Hub during the window on 2026-11-25 that [Airbyte's advisory](https://airbyte.com/blog/advisory-for-open-source) gives. Rotate the credentials of every connection that ran on one, and the environment variables available to the platform.

## Packages and versions

Times are Pacific on 2026-11-25, as the advisory prints them. A tampered image and its clean rebuild share a tag. The advisory lists both digests for each image.

| Ecosystem | Name | Bad versions | Clean version or action | Registry state (date checked) | Record |
|---|---|---|---|---|---|
| Docker Hub | `airbyte/server`, `airbyte/worker`, `airbyte/bootloader`, `airbyte/cron`, `airbyte/connector-sidecar`, `airbyte/container-orchestrator`, `airbyte/workload-api-server`, `airbyte/workload-init-container`, `airbyte/workload-launcher` | 2.5.0, pulled from 10:35 AM to 1:40 PM | 2.6.0 | tampered copies replaced, per the vendor (advisory read 2026-12-02) | vendor advisory, no CVE |
| Docker Hub | `airbyte/source-postgres` | 3.8.12, from 7:02 AM | 3.8.13 | same | same |
| Docker Hub | `airbyte/destination-postgres` | 3.0.24, from 10:20 AM | 3.0.26 | same | same |
| Docker Hub | `airbyte/destination-redshift` | 4.0.13, from 10:36 AM | 4.0.14 | same | same |
| Docker Hub | `airbyte/destination-bigquery` | 3.2.3, from 10:35 AM | 3.2.4 | same | same |
| Docker Hub | `airbyte/source-facebook-marketing` | 6.1.12, from 10:36 AM | 6.1.13 | same | same |
| Docker Hub | `airbyte/source-mssql` | 5.1.5, from 10:36 AM | 5.1.6 | same | same |
| Docker Hub | `airbyte/source-mysql` | 3.53.10, from 10:36 AM | 3.53.11 | same | same |
| Docker Hub | `airbyte/destination-snowflake` | 5.2.2, from 10:36 AM | 5.2.3 | same | same |
| Docker Hub | `airbyte/source-google-sheets` | 0.13.2, from 10:36 AM | 0.13.3 | same | same |

- The advisory says a copy of an affected version is safe if it was pulled before its "tampered from" time or after 1:40 PM.
- It says pulls from Docker Hub were stopped between 11:42 AM and 11:55 AM.
- Docker Hub's tag API was not queried for this file. The registry state is the vendor's statement.
- The intrusion that led to the images is in [the Airbyte Cloud file](2026-12-airbyte-cloud-intrusion-customer-connector-credentials-read-rotate.md).

## Am I affected?

- Platform: you deployed or upgraded Airbyte Core to 2.5.0 between 10:35 AM and 1:40 PM Pacific on 2026-11-25.
- Connector: your instance pulled a listed version after its "tampered from" time, and a sync using it ran before you upgraded.
- The advisory's check is in the Airbyte UI: Workspace settings, then Sources or Destinations, then the Default version column and the sync history.
- Mirror: your private registry holds one of the listed tags pulled in the window. Compare its digest with the two the advisory prints.

```bash
docker images --digests | grep -E '^airbyte/'
```

## If you are affected

1. Platform: upgrade to 2.6.0 and rotate the environment variables that were available to the platform.
2. Connector: upgrade to the replacement version or later, and rotate the credentials that connection used.
3. Mirror: replace the image in your registry with the clean one.
4. As a caution beyond the advisory, review access logs for each rotated credential from 2026-11-25. For cloud accounts, follow [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md).

## Prevention

- Pin images by digest, not tag. See [supply chain attack surface](../prevention/supply-chain-attack-surface.md) and [CI/CD hardening](../prevention/ci-cd-hardening.md).

## Sources

- [Airbyte, security advisory for open-source users](https://airbyte.com/blog/advisory-for-open-source): 2026-11-25, updated 2026-11-26. Image names, tags, times, replacement versions and steps. Single source: the vendor.
- [Airbyte, "What happened in November"](https://airbyte.com/blog/what-happened-in-november): 2026-12-01, the incident the images were part of.
