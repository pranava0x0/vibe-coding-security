---
id: 2026-11-native-menace-native-messaging-local-app-claude-in-chrome-password-managers-no-cve
title: "Native Menace: researchers say a local app can take over browser Native Messaging used by Claude in Chrome and password managers; no CVE"
date_disclosed: 2026-11-14
last_updated: 2026-12-06
severity: medium
status: unconfirmed
ecosystems: [browser-extension, chrome, macos, claude]
tools_affected: ["Claude in Chrome", "1Password, Bitwarden and KeePassXC browser integrations", "Adobe Acrobat, Chrome Remote Desktop and other extensions that use Native Messaging"]
tags: [native-messaging, browser-extension, local-attacker, claude-in-chrome, password-manager, no-cve, unconfirmed, research]
---

## TL;DR

Researchers at the University of Illinois Chicago say an unprivileged app on the same machine can intercept or impersonate browser Native Messaging, the channel between an extension and its desktop app. Their [post](https://hades.cs.uic.edu/blog/native_menace/) lists Claude in Chrome with "Arbitrary JS execution and browser actions in the victim's logged-in session". It says Anthropic closed the report as a duplicate and that the attack still works. There is no CVE and no vendor statement was read. The attacker must already run code on the machine.

## What happened

The post is dated 2026-11-14 and the [paper](https://arxiv.org/abs/2611.04291) was submitted to arXiv on 2026-11-03. The authors are Jyotirmay Chauhan, Rownak Islam and Jason Polakis. The post says the paper is accepted at IEEE S&P 2027.

The post says a desktop app registers for Native Messaging with a manifest file, that "any app can write any manifest file", and that the protocol gives neither side a way to authenticate the other. It reports results on macOS.

| Product | What the post says an attacker gets |
|---|---|
| Claude in Chrome | "Arbitrary JS execution and browser actions in the victim's logged-in session" |
| 1Password | Account key material, even without the extension installed |
| Bitwarden | The vault decryption key |
| KeePassXC | Full credentials |
| Chrome Remote Desktop | Remote control of screen, keyboard and mouse |

Vendor responses, all as the researchers report them:

- Anthropic "duped our finding and closed the issue".
- 1Password reproduced it and closed it as informative because its threat model does not include local attackers. Bitwarden gave the same reason.
- Foxit shipped message integrity and replay protection.
- Adobe, KeePassXC, Opera and two signing products acknowledged the report and did not respond further.

No vendor page was opened for any of these. The post proposes two fixes: browsers look up the system-level manifest before the user-level one, and vendors share a key out of band.

The post reached this corpus through [Hacker News item 50776435](https://news.ycombinator.com/item?id=50776435).

## Am I affected?

- You are in scope if you use Claude in Chrome or one of the listed integrations on a machine where software you do not trust can run as your user.
- The post gives Chrome's user-level manifest folder on macOS as `~/Library/Application Support/Google/Chrome/NativeMessagingHosts/`. As this file's suggestion, open each manifest there and check that its `path` points into the application you expect.

## If you are affected

There is no fixed version to install. If a manifest points to a binary you do not recognise:

1. Treat the machine as compromised and follow [if your local AI agent was exploited](../playbooks/if-your-local-ai-agent-was-exploited.md).
2. Change the password manager's account password and secret key from a clean device, then rotate the credentials stored in it.
3. Sign out of web sessions that were open in the affected browser profile.

## Prevention

- The precondition is code running as your user. Package and extension vetting is the control. See the [package vetting checklist](../prevention/package-vetting-checklist.md).
- Run coding agents in a sandbox that cannot write to your browser profile folders. See [agent sandboxing](../prevention/agent-sandboxing.md).

## Sources

- [HADES Lab: The Native Menace](https://hades.cs.uic.edu/blog/native_menace/), 2026-11-14, read 2026-12-06.
- [arXiv 2611.04291](https://arxiv.org/abs/2611.04291), submitted 2026-11-03, abstract page read 2026-12-06 through a summarizing fetch.
- [Hacker News item 50776435](https://news.ycombinator.com/item?id=50776435), 2026-12-05, 2 points.
- Single research source. Every vendor response is the researchers' account.
