---
id: 2026-12-ansible-galaxy-breach-offline-since-december-26-revoke-github-oauth-grant-check-collections
title: "Ansible Galaxy offline since 2026-12-26 after a breach two firms date to 2026-12-07: revoke its GitHub OAuth grant, check fetched collections"
date_disclosed: 2026-12-26
last_updated: 2026-12-29
severity: high
status: active
ecosystems: [ansible, ansible-galaxy, github, ci-cd, self-hosted]
tools_affected: ["Ansible Galaxy (galaxy.ansible.com), accounts that signed in with GitHub", "collections and roles fetched from Galaxy between 2026-12-07 and 2026-12-26, directly or through a mirror", "self-hosted galaxy_ng and Private Automation Hub instances that accept uploads", "Red Hat hosted Automation Hub (configuration changed 2026-12-27, per StepSecurity)"]
tags: [incident, registry-breach, ansible, oauth-tokens, api-tokens, no-root-cause-published, supply-chain, self-hosted-importer]
---

## TL;DR

Ansible Galaxy went offline on 2026-12-26, and the Ansible Community team [confirmed a security incident](https://forum.ansible.com/t/galaxy-ansible-com-currently-down/47041) there on 2026-12-28. [Lava](https://lava.security/blog/ansible-galaxy-compromise) and [StepSecurity](https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure) date the intrusion to 2026-12-07 and say it reached Galaxy's own credentials and its users' GitHub OAuth tokens. StepSecurity checked 1,026 collection versions published in that window and found no malicious change in what a public mirror kept. It says this is not an all-clear. If you ever signed in to Galaxy with GitHub, revoke the "Ansible Galaxy" grant in GitHub, replace your Galaxy API token, and compare collections fetched since 2026-12-07 with their git tags.

## What happened

The forum notice, updated at 14:20 UTC on 2026-12-28, says containment included "taking the site offline, credential rotation and invalidation of all Galaxy sessions". It gives no cause, no start date and no list of affected data. It says the site stays offline during the investigation.

Lava says it found the intrusion on 2026-12-26 and told Red Hat the same day. Its post says the attack took place on 2026-12-07 and that it is not known whether any existing collection was changed.

StepSecurity, published 2026-12-28, says code uploaded to Galaxy ran on Galaxy's import servers, not on users' machines. It says installing a collection did not run that code.

| Question | StepSecurity | Other sources |
|---|---|---|
| Collection versions published 2026-12-07 to 2026-12-26 | 1,026 across 318 collections, recovered from a public mirror | |
| Compared file for file with a git tag | 374, all matched apart from build-time files | |
| Compared with the previous version | 652. It calls 648 "ordinary maintenance". Three more come from a namespace that says it does security research, and the last is the row below | |
| Not traced to source | `os_migrate.vmware_migration_kit` 2.4.0 ships binaries built outside CI. Its previous version does too | |
| Same-version replacements logged from 2026-12-01 | 16 logged, 7 recovered, nine not recovered, including `artis3n.tailscale` 1.2.1 | |
| Tokens | The intruder's code selected users' GitHub OAuth tokens | [SecurityWeek](https://www.securityweek.com/red-hat-investigating-ansible-galaxy-hack/) reports Lava found 31 Galaxy API tokens and 62 GitHub user tokens in public import logs |
| Whether a token was used | Not stated | [The Hacker News](https://thehackernews.com/2026/12/hackers-breached-ansible-galaxy-and.html) says nothing published shows a token was used |

StepSecurity says its review covers what the mirror kept, not what every user received.

On the GitHub tokens, StepSecurity says the public galaxy_ng code requests no extra GitHub permissions, so the tokens are "probably limited to reading your public profile". It adds that Red Hat's production settings are not public.

StepSecurity says Red Hat committed `run_ansible_doc = False` to the galaxy_ng importer configuration on 2026-12-27, in the deployment file for Red Hat's hosted Automation Hub. Red Hat has not said whether that service was affected. SecurityWeek asked Red Hat for comment and had no reply when it published.

The forum notice does not say whether GitHub OAuth grants were revoked.

## Am I affected?

- You signed in to galaxy.ansible.com with GitHub at any time.
- You hold a Galaxy API token used to publish collections.
- A machine, CI job or mirror fetched collections or roles from Galaxy between 2026-12-07 and 2026-12-26. Re-downloads of pinned versions count.
- You run galaxy_ng or Private Automation Hub and let users upload collections.

```bash
grep -rn "galaxy.ansible.com" ansible.cfg requirements.yml .github/ 2>/dev/null
ansible-galaxy collection list
```

## If you are affected

1. In GitHub, open Settings, Applications, Authorized OAuth Apps and revoke "Ansible Galaxy". StepSecurity gives this step.
2. Replace any Galaxy API token used for publishing, and update the systems that store it.
3. List what was fetched from Galaxy since 2026-12-07. Keep CI caches and Artifactory, Nexus or Automation Hub mirrors as they are. StepSecurity says not to purge or re-sync them yet.
4. Compare installed collections with their git tags, release assets or a mirror's first copy, not with Galaxy. Lava notes that repackaging alone can change a checksum.
5. If a difference cannot be explained, StepSecurity says to treat every host that automation ran against as in scope and rotate the cloud, SSH, vault and network-device credentials it held.
6. Self-hosted galaxy_ng or Private Automation Hub: set `run_ansible_doc = False` in `/etc/galaxy-importer/galaxy-importer.cfg`, review imports since 2026-12-07 and rotate the import workers' credentials. This is StepSecurity's step. Red Hat has published none.
7. Review your GitHub security log for activity you do not recognise. See [if your GitHub PAT leaked](../playbooks/if-your-github-pat-leaked.md).

## Prevention

- Install collections from a mirror you control, pinned by checksum. See [CI/CD hardening](../prevention/ci-cd-hardening.md).
- Review the OAuth apps authorised on your GitHub account and remove those you no longer use. See [credential hygiene](../prevention/credential-hygiene.md).

## Sources

- [Ansible Community forum: "Galaxy.ansible.com currently down"](https://forum.ansible.com/t/galaxy-ansible-com-currently-down/47041), first post updated 14:20 UTC 2026-12-28, read through the topic JSON on 2026-12-29.
- [Lava: Ansible Galaxy compromise](https://lava.security/blog/ansible-galaxy-compromise), 2026-12-28, read through a summarizing fetch limited to dates, products and steps.
- [StepSecurity: what we verified across 1,026 collection versions](https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure), 2026-12-28.
- [The Hacker News](https://thehackernews.com/2026/12/hackers-breached-ansible-galaxy-and.html), 2026-12-29.
- [SecurityWeek](https://www.securityweek.com/red-hat-investigating-ansible-galaxy-hack/), 2026-12-29. The token counts are its account of a second Lava post that was not opened.
- No Red Hat page about the incident was found.
