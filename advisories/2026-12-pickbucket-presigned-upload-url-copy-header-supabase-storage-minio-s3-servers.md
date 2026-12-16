---
id: 2026-12-pickbucket-presigned-upload-url-copy-header-supabase-storage-minio-s3-servers
title: "PickBucket: a presigned upload URL plus one unsigned header reads other objects on Supabase Storage, MinIO and other S3 servers; open-source MinIO has no fix"
date_disclosed: 2026-12-14
last_updated: 2026-12-16
severity: high
status: active
ecosystems: [supabase, s3, minio, docker, self-hosted]
tools_affected: ["Supabase Storage (`supabase/storage-api`) through 1.89.9", "open-source MinIO through commit 7aac2a2 (CVE-2026-97731), repository archived", "other S3-compatible servers in Act Security's table, including rclone serve s3, RustFS, S3Proxy, lakeFS and Appwrite", "apps that hand SigV4 presigned PUT URLs to users"]
tags: [cve, s3, presigned-url, object-storage, supabase, minio, data-exposure, no-fix, signature-verification]
---

## TL;DR

[Act Security](https://act.security/resources/pickbucket-s3-vulnerability) reported on 2026-12-14 that more than 30 S3-compatible storage implementations mishandle presigned upload URLs. The holder of one can add an unsigned header and copy any object the signing key can read into their own upload slot. [Supabase's advisory GHSA-3m3f-pjv4-x2fp](https://github.com/supabase/storage/security/advisories/GHSA-3m3f-pjv4-x2fp) rates it High and gives 1.89.10 as the patched Storage version. Act says open-source MinIO has no fix, because the repository is archived. Run `supabase/storage-api` v1.89.10 or later when self-hosting, and limit the key that signs upload URLs to the upload prefix.

## What happened

A presigned PUT URL is meant to allow one upload to one object. Act says the affected servers check only the headers the URL lists as signed. A request that adds `x-amz-copy-source` is then treated as a copy, run with the signer's permissions. Act: "AWS S3 rejects the same request."

The attacker needs a presigned PUT URL. The reach is whatever the signing key can read. Act: "In our test, restricting the signing key to one user's folder blocked the attack on the same vulnerable server."

**Supabase Storage.** The vendor advisory was published 2026-11-05, with CVSS 3.1 7.1 (`AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:L/A:N`) and "No known CVE" when read on 2026-12-16. It lists package npm `@supabase/storage-api`, affected through 1.89.9, patched 1.89.10. The npm registry returned "Not found" for that name on 2026-12-16. The fix ships as the Docker image `supabase/storage-api`: [Docker Hub](https://hub.docker.com/v2/repositories/supabase/storage-api/tags?page_size=100&name=v1.89) dates tag v1.89.10 2026-11-04, and the newest tag read was v1.111.1, 2026-12-16. Act says Supabase "shipped the bug in every hosted and self-hosted Supabase project" and that Supabase fixed it after Act's September report. No source read says when hosted projects received the fix.

**MinIO.** [CVE-2026-97731](https://cveawg.mitre.org/api/cve/CVE-2026-97731), published by MITRE on 2026-09-25 and scored 7.1, covers MinIO through commit 7aac2a2 and says the `minio/minio` repository was archived in April 2026. Act: "the open-source server gets no patch and the fix for its CVE lives in the forks."

Act's table, as printed on 2026-12-16. Only the Supabase and MinIO rows were checked against a second page.

| Implementation | Advisory or CVE | Fixed in, per Act |
|---|---|---|
| MinIO (open source) | CVE-2026-97731 | no fix; forks only |
| Supabase Storage | GHSA-3m3f-pjv4-x2fp | v1.89.10 |
| rclone serve s3 | GHSA-w3h7-jxxq-vfrp | v1.75.2 |
| RustFS | GHSA-xm99-m3gq-83g8 | 1.0.1 |
| S3Proxy | GHSA-966x-qw22-5rv3 | 4.1.1 |
| lakeFS | GHSA-96f7-c79c-crg8 | v1.88.0 |
| s3s (Rust library) | GHSA-94jf-pgr5-43m6 | 0.16.1 |
| Incus | CVE-2026-115374 | v7.5.1 |
| OpenStack Swift | CVE-2026-97149 | 2.38.2 |
| Chainguard's MinIO fork | CVE-2026-122267 | RELEASE.2026-09-22T19-25-18Z |
| Appwrite | pull request 14799 | 2.6.2 |
| Pydio Cells | no advisory | v5.0.3 |
| NooBaa (Red Hat OpenShift Data Foundation) | CVE-2026-94368 | fix pull request open |
| JuiceFS S3 gateway, CubeFS, libreFS, Samsung dss-minio | no advisory | no fix yet |

Act also names CoreWeave, Lambda and Gcore as having been vulnerable, and lists Ceph, Storj, pgsty Silo and otterio with fixes.

## Am I affected?

- You self-host Supabase and the `supabase/storage-api` image you run has a tag below v1.89.10.
- You run open-source MinIO, or another server from the table at a version below the one Act lists.
- Your app gives users SigV4 presigned PUT URLs, and the key that signs them can read objects those users should not see.
- You use AWS S3 itself: Act says S3 rejects the request.

No source read reports exploitation.

## If you are affected

1. Self-hosted Supabase: move the `supabase/storage-api` image to v1.89.10 or later.
2. Open-source MinIO: Act says a fixed fork is the upgrade. Until then, limit the signing key.
3. Limit the key that signs upload URLs to the bucket and prefix the upload flow needs. Act says this blocked the copy on an unpatched server.
4. If upload URLs were signed with a wide key, review storage access logs for copy requests on upload paths. If private objects held credentials, rotate them. See [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md).

## Prevention

- Sign upload URLs with a key scoped to one prefix, never with an admin or service key. See [credential hygiene](../prevention/credential-hygiene.md).
- Keep secrets and other tenants' files out of buckets that an upload key can read.

## Sources

- [Act Security: PickBucket](https://act.security/resources/pickbucket-s3-vulnerability), dated 2026-12-14, read 2026-12-16.
- [Supabase Storage advisory GHSA-3m3f-pjv4-x2fp](https://github.com/supabase/storage/security/advisories/GHSA-3m3f-pjv4-x2fp), read 2026-12-16 through a summarizing fetch. Published 2026-11-05. The fetch returned no Impact, Patches or Workarounds text.
- [CVE-2026-97731 CNA record (MITRE)](https://cveawg.mitre.org/api/cve/CVE-2026-97731), read 2026-12-16.
- [Docker Hub tags for `supabase/storage-api`](https://hub.docker.com/v2/repositories/supabase/storage-api/tags?page_size=100&name=v1.89), read 2026-12-16.
- npm registry lookup for `@supabase/storage-api` (`registry.npmjs.org`), read 2026-12-16: not found.
- Found through a [Hacker News item](https://news.ycombinator.com/item?id=50906943), 3 points.
