---
id: 2026-12-claude-desktop-umber-finch-device-check-test-turned-off-file-removed-20-3155-2
title: "Claude Desktop shipped an encrypted device check, Umber Finch: test turned off per an Anthropic engineer, file absent from 20.3155.2 and 19.39161.8"
date_disclosed: 2026-12-27
last_updated: 2026-12-28
severity: medium
status: mitigated
ecosystems: [claude-desktop, anthropic, windows, macos, linux]
tools_affected: ["Claude Desktop 20.3155.1 (file present, per two analyses)", "Claude Desktop 19.39161.4 (file present, per LiteLoaderCC)", "Claude Desktop 20.3155.2 (file absent, per Sulat and LiteLoaderCC)", "Claude Desktop 19.39161.8 (file absent, per Sulat)"]
tags: [vendor-shipped, device-fingerprinting, privacy, telemetry, abuse-prevention, undisclosed-collection, no-vendor-advisory, social-post-statement, reverse-engineering-report]
---

## TL;DR

Claude Desktop 20.3155.1 carries an encrypted module, `umber-finch.bin`, that Anthropic's server can unlock to report details of the computer, per [LiteLoaderCC's analysis](https://github.com/LiteLoaderCC/LiteloaderCC/blob/main/docs/device-check-umber-finch-conclusions.md) and [Sulat](https://news.sulat.com/2026/12/28/claude-desktop-device-check/). An offline Windows run made 153 system queries and built a 136-field report. The analysts found no query for chat text. An X account whose profile says it works on Claude Code at Anthropic wrote that it was a test on some accounts and is turned off. Update to 20.3155.2 or 19.39161.8. Sulat says both lack the file, and LiteLoaderCC confirms 20.3155.2.

## What happened

LiteLoaderCC, an unofficial plugin project for Claude Desktop, dated its report 2026-12-25. A list drawn from it spread on X on 2026-12-27:

> Claude Desktop 内置了一个名为 Umber Finch 的设备检查模块。
>
> [@WildVariable01 on X, 2026-12-27](https://x.com/WildVariable01/status/2137028909870858703)

The reply came the same day from an account whose profile reads "Claude Code @anthropicai":

> This was a test on some Claude Desktop accounts to help us catch account farms and people who resell access to Claude, which is against our policy.
>
> It didn’t read your chats and we’ve turned off the test. We’ll share more about how it works if we decide to make this part of our abuse prevention.
>
> [@addyosmani on X, 2026-12-27](https://x.com/addyosmani/status/2137276318526148657)

A second reply followed on 2026-12-28:

> I was not involved in the set of changes here being made, but did push for them to be turned off as soon as I learned about them today. I've asked that we hold a higher bar in the future.
>
> [@addyosmani on X, 2026-12-28](https://x.com/addyosmani/status/2137377593381032216)

No Anthropic page about the check was found. [TNW](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic) says the posts do not give the number of accounts, the data collected or how long it is kept.

What the LiteLoaderCC report says, for Windows builds 19.39161.4 (static analysis) and 20.3155.1 (live capture and offline run):

- The check runs only when the app is signed in to a first-party Claude account. A remote switch gates it. The authors found no user setting for it.
- The server's first reply carries the key that decrypts the module, and names the checks to run.
- In the one live session the authors captured, on 2026-12-25, the server's reply named 26 checks.
- Run offline, the decrypted module made 153 native queries and produced 136 fields. The report says this output describes the test process with some placeholder inputs and is not what a real client sent.
- Categories queried: machine identifiers (Windows MachineGuid, TPM keys), hardware and firmware, network interfaces, proxy and DNS settings, listening ports, loaded modules, security software state, virtual machine signs, user names, session type.
- The wrapper counts key and mouse events for five seconds. It does not record which keys.
- The 153 queries include none that reads chat text. Some native commands were not decoded, so the authors do not rule out other branches.

The X list has 128 numbered items. Items 110 to 128 are headed as a separate Claude Code CLI collection, not the Desktop module.

Which builds carry the file:

| Build | `umber-finch.bin` | Source |
|---|---|---|
| Linux release of 2026-12-15 | first present | Sulat |
| 19.39161.4 | present | LiteLoaderCC |
| 20.3155.1, 2026-12-24 | present on Mac, Windows and Linux | Sulat; LiteLoaderCC for Windows |
| 19.39161.8, 2026-12-28 | absent | Sulat |
| 20.3155.2, 2026-12-28 | absent on Mac, Windows and Linux per Sulat; absent on macOS arm64 and Windows x64 per [LiteLoaderCC's second report](https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md) | both |

LiteLoaderCC's second report says other reporting channels in 20.3155.2 "were not re-audited". Sulat says that turning off the app's analytics setting did not stop the check, citing a separate audit.

The Hacker News thread about the reply is titled "Anthropic engineer confirms putting a trojan in Claude Desktop" (2,013 points when read). The reply and both analyses describe a device check for abuse prevention. Neither analysis reports the module reading chats. LiteLoaderCC reports it checking the hosts file for a fixed list of domains.

`status` is `mitigated`. The statement that the test is off is one employee's post, and the file's removal is the two analysts' finding. Anthropic has published neither.

## Am I affected?

- You ran Claude Desktop signed in to a Claude account on a build that carries the file. Sulat first found it in a Linux release of 2026-12-15. The reply says the test covered "some" accounts and does not say which.
- Your installed build still carries the file. Sulat gives this check for a Mac with Node.js. It prints a line if the file is there:

```bash
npx @electron/asar list "/Applications/Claude.app/Contents/Resources/app.asar" | grep umber
```

No source read gives a way to tell whether the check ran for your account.

## If you are affected

1. Update Claude Desktop to 20.3155.2 or 19.39161.8.
2. If you manage work machines, ask Anthropic in writing whether your accounts were in the test, which fields were collected and how long they are kept. This step is Sulat's suggestion.
3. Do not install plugins that claim to block or fake the check. Sulat notes that the one it examined runs with deep access to the machine.

## Prevention

- A desktop agent app can read more of the machine than a browser tab. Use the web client on machines where that matters.
- See [agent sandboxing](../prevention/agent-sandboxing.md).

## Sources

- [LiteLoaderCC, device check analysis, dated 2026-12-25](https://github.com/LiteLoaderCC/LiteloaderCC/blob/main/docs/device-check-umber-finch-conclusions.md) (in Chinese), read through `raw.githubusercontent.com` on 2026-12-28.
- [LiteLoaderCC, risk-control report, update of 2026-12-28](https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md): the 20.3155.2 check. Only its opening sections were read.
- [Sulat, 2026-12-28](https://news.sulat.com/2026/12/28/claude-desktop-device-check/): the per-build file check and the `asar` command.
- [TNW, 2026-12-28](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic). The URL returned 200 when read and 404 to the link checker later on 2026-12-28. A Wayback snapshot of 2026-12-28 exists.
- The three X posts, read through `api.fxtwitter.com` on 2026-12-28.
- [Hacker News item 51080837](https://news.ycombinator.com/item?id=51080837), read through the Algolia items API.
- Not opened: the B1anYu audit and the BlockBeats report Sulat cites, Anthropic's privacy policy, any Claude Desktop release notes. No build was downloaded or inspected by this sweep.
