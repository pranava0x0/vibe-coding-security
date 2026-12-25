---
id: 2026-12-n8n-december-10-and-23-bulletins-fifteen-advisories-member-code-execution-fixed-1-123-112-2-50-19
title: "n8n December 2026 bulletins: 15 advisories, four let a workflow member run code on the host; fixed 1.123.112, 2.50.19, Docker 3.7.5, 3.8.1"
date_disclosed: 2026-12-23
last_updated: 2026-12-25
severity: high
status: patched
ecosystems: [npm, docker, n8n, workflow-automation]
tools_affected: ["n8n (npm) before 1.123.112 and 2.x before 2.50.19", "n8nio/n8n (Docker) before 1.123.112, 2.50.19, 3.7.5 and 3.8.1", "n8n LangChain nodes: NVIDIA, Azure AI Foundry, Custom Endpoint, Custom Model Endpoint (CVE-2026-159204)", "n8n Academy accounts on learn.n8n.io"]
tags: [n8n, workflow-automation, vendor-batch, code-execution, encryption-key, prototype-pollution, community-packages, stored-xss, padding-oracle, provider-headers, no-cve, docker-only-release-line, patched]
---

## TL;DR

n8n's bulletins of [2026-12-10](https://community.n8n.io/t/335101) and [2026-12-23](https://community.n8n.io/t/339735) list 15 advisories, seven of them High. Four High advisories let a member who can create and run workflows execute code on the n8n host, and a fifth lets that member read the instance encryption key from process memory. Upgrade to 1.123.112, 2.50.19, or Docker 3.7.5 or 3.8.1. The 3.x versions exist only as Docker image tags. n8n says cloud instances are patched.

## What happened

Eight of the 15 advisory pages were opened: the seven High and GHSA-3jgj-pgcx-f7g2. The seven Medium rows marked "not opened" carry only the bulletin's title.

### Bulletin of 2026-12-23: seven advisories

Fixed in 1.123.112, 2.50.19, 3.7.5 (stable) and 3.8.1 (beta).

| Advisory | Severity, score | What the page says |
|---|---|---|
| GHSA-grmv-q83v-hvpr | High, 8.7 | Edit Image node colour parameters let a member who can store a file and run workflows execute code on the host. Workaround: add `n8n-nodes-base.editImage` to `NODES_EXCLUDE` |
| GHSA-2mww-g3mx-q2gq | High, 8.7 | Code node HTTP request agent options make the n8n process load a native library from a path the member chooses. Workaround: add `n8n-nodes-base.code` to `NODES_EXCLUDE` |
| GHSA-74cg-w924-5fhq | High, 8.7 | The Onfleet node's Resource parameter lets a member "read the instance encryption key and execute code on the n8n host", including where the Execute Command node is disabled. Workaround: exclude `n8n-nodes-base.onfleet` and `n8n-nodes-base.notion` |
| GHSA-35pc-7m6h-6c56 | High, 7.1 | An expression that reads a small binary value copies the whole shared memory buffer into the sandbox. The page says the data includes the instance encryption key, decrypted credentials and other users' session data |
| GHSA-p92p-r46p-g8gw | High, 7.5 | `N8N_COMMUNITY_PACKAGES_ENABLED=false` did not stop installation or loading. An owner or admin session could install an npm package of its choice |
| GHSA-w8hp-vwfm-fppx | Medium | SQL injection in the MySQL node when `NO_BACKSLASH_ESCAPES` is enabled. Not opened |
| GHSA-73vr-6rfj-jg48 | Medium | External secrets project restrictions not enforced when testing or connecting credentials. Not opened |

The five High pages print "No known CVE" or no CVE id when read on 2026-12-25.

### Bulletin of 2026-12-10: eight advisories

Fixed in 1.123.106, 2.50.9, 3.5.6 (stable) and 3.6.1 (beta).

| Advisory | Severity, score | What the page says |
|---|---|---|
| GHSA-wmc2-39vm-5q69 | High, 8.7 | Rename Keys, Aggregate, Edit Fields and Merge nodes let a member change members of built-in objects, which could "disrupt the entire instance or execute code on the n8n host". No CVE |
| GHSA-crff-57pm-j5ph | High, 8.6 | The page prints CVE-2026-154447. A member who can create or share a credential stores an expression that runs script in the browser of a user who opens it. Affected below 2.50.9 and Docker 3.5.6 and 3.6.1 |
| GHSA-3jgj-pgcx-f7g2 | Medium, 6.3 | The page prints CVE-2026-154448. The OAuth credential callback needs no login and answers differently on decryption errors. An attacker who holds a value encrypted with the instance key can recover its plaintext |
| GHSA-3gj2-h35g-8228 | Medium | n8n Assistant browser Wait tool runs agent-supplied JavaScript on approved sites. Not opened |
| GHSA-892g-7hjg-m9qv | Medium | Script execution in the n8n Assistant browser tools. Not opened |
| GHSA-fjj8-gr6h-jqvj | Medium | Node icon endpoint serves non-icon files from node packages. Not opened |
| GHSA-hgrm-32rp-xj83 | Medium | Chat Trigger node accepts unauthenticated messages to private chats in test mode. Not opened |
| GHSA-2hp6-wg77-qcr7 | Medium | Source Control pull follows repository symbolic links and writes files outside its folder. Not opened |

CVE Services had no record for CVE-2026-154447 or CVE-2026-154448 on 2026-12-25.

### A VulnCheck record with the same fixed versions

[CVE-2026-159204](https://cveawg.mitre.org/api/cve/CVE-2026-159204), VulnCheck, 2026-12-24, 7.1 (CVSS 4.0). The NVIDIA, Azure AI Foundry, Custom Endpoint and Custom Model Endpoint nodes send the host's `OPENAI_CUSTOM_HEADERS` values and OpenAI organization and project identifiers to a base URL the user sets. It needs a user who can create credentials and run workflows. Affected: 2.22.0 to before 2.50.19, 3.x before 3.7.5, and 3.8.0 before 3.8.1. Neither bulletin lists it, and the record references no vendor advisory.

### Versions, by channel

Read on 2026-12-25.

| Version | npm | Docker Hub `n8nio/n8n` |
|---|---|---|
| 1.123.106 | 2026-12-10 | not checked |
| 2.50.9 | 2026-12-10 | not checked |
| 3.5.6 | absent | 2026-12-10 |
| 3.6.1 | absent | 2026-12-10 |
| 1.123.112 | 2026-12-23 | 2026-12-23 |
| 2.50.19 | 2026-12-23 | 2026-12-23 |
| 3.7.5 | absent | 2026-12-23 |
| 3.8.1 | absent | 2026-12-23 |

npm `latest` is 2.50.20, published 2026-12-24. The npm `stable` tag is 2.49.9 and the `beta` and `next` tags are 2.50.5. All three tags are below the fixed 2.x versions of the two bulletins.

### n8n Academy incident

[n8n's post of 2026-12-16](https://community.n8n.io/t/337282) says a misconfigured storage setting at the third-party provider that runs the n8n Academy gave an attacker access from 2026-10-25. On 2026-11-28 the attacker copied some Academy account information: usernames, email addresses, basic account details and, "for some accounts, passwords in hashed (scrambled) form". On 2026-12-10 and 2026-12-11 the attacker sent scam emails from the Academy's address. n8n says the Academy "doesn’t hold your n8n workflows or credentials". It reset the passwords of every learner account whose email address was copied.

## Am I affected?

- You self-host n8n below 1.123.112 or 2.50.19, or a 3.x image below 3.7.5 or 3.8.1.
- `npm view n8n dist-tags` shows your install follows `stable`, `beta` or `next`. Those tags were below the fixed versions when read.
- Anyone other than a fully trusted user can create or edit workflows or credentials on your instance.
- You set `OPENAI_CUSTOM_HEADERS` on the host and members can configure the four LangChain nodes named above.
- You have an n8n Academy account.

## If you are affected

1. Upgrade to 1.123.112, 2.50.19, or the Docker image 3.7.5 or 3.8.1, or later. Those versions are above the 2026-12-10 fixes.
2. Until then, n8n's workarounds are to restrict the instance to fully trusted users and remove workflow creation and editing rights from other users. Its pages also suggest excluding the Edit Image, Code, Onfleet and Notion nodes through `NODES_EXCLUDE` where they are not needed. Each of those pages says the workarounds "do not fully remediate the risk".
3. For the community packages advisory, n8n's workarounds are `N8N_UNVERIFIED_PACKAGES_ENABLED=false` and `N8N_COMMUNITY_PACKAGES_PREVENT_LOADING=true`.
4. Academy users: change the Academy password anywhere else you used it, and delete scam emails from the Academy address. If you entered a password after such an email, n8n says to change it. If you entered payment details, it says to contact your bank.

This step goes beyond the vendor's pages: if untrusted members could run workflows before you upgraded, rotate the instance encryption key and the credentials stored in n8n. GHSA-74cg-w924-5fhq and GHSA-35pc-7m6h-6c56 name the instance encryption key as readable.

See [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md).

## Prevention

- Give workflow creation rights only to users you would give shell access on the n8n host.
- Follow `latest` or a pinned fixed version, and check which npm dist-tag your deployment uses.
- See [agent sandboxing](../prevention/agent-sandboxing.md).

## Sources

- [n8n, "Security update — 23 December 2026"](https://community.n8n.io/t/339735), read as JSON on 2026-12-25.
- [n8n, "Security update — 10 December 2026"](https://community.n8n.io/t/335101), read as JSON on 2026-12-25.
- [n8n, "Update: security incident affecting the n8n Academy"](https://community.n8n.io/t/337282), 2026-12-16.
- n8n advisory pages opened through a summarizing fetch on 2026-12-25: [GHSA-grmv-q83v-hvpr](https://github.com/n8n-io/n8n/security/advisories/GHSA-grmv-q83v-hvpr), [GHSA-2mww-g3mx-q2gq](https://github.com/n8n-io/n8n/security/advisories/GHSA-2mww-g3mx-q2gq), [GHSA-74cg-w924-5fhq](https://github.com/n8n-io/n8n/security/advisories/GHSA-74cg-w924-5fhq), [GHSA-35pc-7m6h-6c56](https://github.com/n8n-io/n8n/security/advisories/GHSA-35pc-7m6h-6c56), [GHSA-p92p-r46p-g8gw](https://github.com/n8n-io/n8n/security/advisories/GHSA-p92p-r46p-g8gw), [GHSA-wmc2-39vm-5q69](https://github.com/n8n-io/n8n/security/advisories/GHSA-wmc2-39vm-5q69), [GHSA-crff-57pm-j5ph](https://github.com/n8n-io/n8n/security/advisories/GHSA-crff-57pm-j5ph), [GHSA-3jgj-pgcx-f7g2](https://github.com/n8n-io/n8n/security/advisories/GHSA-3jgj-pgcx-f7g2). Each was fetched once.
- [CVE-2026-159204](https://cveawg.mitre.org/api/cve/CVE-2026-159204), VulnCheck, read 2026-12-25.
- [npm registry record for n8n](https://registry.npmjs.org/n8n), `time` and `dist-tags`, and the Docker Hub tag API for `n8nio/n8n`, read 2026-12-25.
- Single source: the vendor, plus one research CNA record. `cveawg.mitre.org` returned `CVE_RECORD_DNE` for CVE-2026-154447 and CVE-2026-154448 on 2026-12-25.
