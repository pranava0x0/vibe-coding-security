---
id: 2026-12-milvus-docker-latest-images-december-22-31-remove-and-rotate
title: "Malicious `milvusdb` Docker images under the `latest` tag, 2026-12-22 to 2026-12-31: stop them, rotate credentials, redeploy from a version tag"
kind: malicious-artifact
date_disclosed: 2026-12-31
last_updated: 2027-01-01
severity: high
status: contained
ecosystems: [docker, docker-hub, milvus, vector-database, kubernetes]
tools_affected: ["milvusdb/milvus:latest", "milvusdb/milvus-operator:latest", "milvusdb/milvus-backup:latest", "milvusdb/milvus-config-tool:latest", "milvusdb/etcd:latest (reported, not confirmed)", "milvusdb/milvus-dev:latest (reported, not confirmed)", "images built on top of any of these in the window"]
tags: [supply-chain, malicious-image, docker-hub, latest-tag, credential-rotation, vector-database, vendor-advisory]
---

## TL;DR

Stop any container started from a `milvusdb` image pulled with the `latest` tag, or with no tag, between 09:08 UTC on 2026-12-22 and 02:52 UTC on 2026-12-31, per [Milvus's advisory](https://milvus.io/blog/milvus-docker-images-security-advisory.md). Rotate every credential the container could reach and redeploy from a version tag.

## Packages and versions

| Ecosystem | Name | Bad versions | Vendor's finding | Clean version or action |
|---|---|---|---|---|
| Docker Hub | `milvusdb/milvus` | `latest` or no tag, linux/amd64, in the window | "Malicious code confirmed" | a version tag such as `milvusdb/milvus:v3.0.8`, or a verified digest |
| Docker Hub | `milvusdb/milvus-operator` | same | "Malicious code confirmed" | a version tag. Treat every Secret its service account could read as exposed |
| Docker Hub | `milvusdb/milvus-backup` | same | "Malicious code confirmed" | a version tag |
| Docker Hub | `milvusdb/milvus-config-tool` | same | "Malicious code confirmed" | a version tag |
| Docker Hub | `milvusdb/etcd` | same | "Reported to us, not yet confirmed. Treat as affected" | a version tag |
| Docker Hub | `milvusdb/milvus-dev` | same | "Reported to us, not yet confirmed. Treat as affected" | a version tag |

The advisory is dated 2026-12-31 and says "Our investigation is ongoing." Milvus says it received the report at 01:09 UTC on 2026-12-31 and restored all six `latest` tags by 02:52:45 UTC.

Milvus says "We found no malicious code in the version-tagged images we checked", and that users of only official version tags need no action.

The advisory warns that restoring the tags does not change copies already pulled. Cached copies, internal mirrors, private tags made from `latest`, images built on top of it and running containers can still hold the bad image.

The advisory lists image digests and says the list may not be complete. It says "A digest that is not listed does not prove that an image is safe if it came from latest during the affected period." It also says not to pull the listed images to check them.

The same blog lists a separate advisory for [`pymilvus` 3.0.6](2026-12-pymilvus-3-0-6-pypi-malicious-release-remove-and-rotate.md). The Docker advisory, as read, does not say whether the two are linked.

Single source: the vendor. No OSV record or researcher post was looked for.

## Am I affected?

- A compose file, Helm values file, Dockerfile `FROM` line or CI job names a `milvusdb/` image with `:latest` or with no tag.
- On Kubernetes, the advisory gives this command to list the images in use. Compare the digests with the list on the vendor page:

```bash
kubectl get pods -A -o jsonpath='{range .items[*]}{.metadata.namespace}/{.metadata.name}{"\t"}{.status.initContainerStatuses[*].imageID} {.status.containerStatuses[*].imageID}{"\n"}{end}' | grep milvusdb
```

- The advisory says an empty result covers only what is there now. Check pull logs, CI records, registry mirrors and deployment history back to 2026-12-22.
- The vendor page also has a `docker image inspect` command for local images. It was not copied here because the page text read by this sweep cut it short.

## If you are affected

The advisory's steps:

1. Check images without running them.
2. Keep the image digest and logs for your investigation, then stop the affected containers. Remove an image that was only pulled from hosts, caches and mirrors.
3. Rotate everything the container could reach: "API keys, database and object storage passwords, cloud credentials and Kubernetes service account tokens".
4. Redeploy from a version tag. Rebuild any image that used an affected image as its base.

See [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md).

To report a match, the advisory gives `security@zilliz.com` and asks for the image name, digest and time of use, with no credentials in the email.

## Prevention

- Pin images to a version tag or a verified digest and avoid `latest`, as the advisory says.
- See [supply-chain attack surface](../prevention/supply-chain-attack-surface.md) and [CI/CD hardening](../prevention/ci-cd-hardening.md).

## Sources

- [Milvus, "Security Advisory: Milvus Docker Images Tagged latest (December 22–31, 2026)"](https://milvus.io/blog/milvus-docker-images-security-advisory.md), last updated 2026-12-31, read 2027-01-01 with addresses and hashes removed
- [Hacker News item 51134609](https://news.ycombinator.com/item?id=51134609), 3 points when read
- Not read: the Docker Hub tag API for the six repositories, and any researcher post
