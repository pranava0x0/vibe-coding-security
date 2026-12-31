---
id: 2026-12-claude-desktop-umber-finch-device-check-test-turned-off-file-removed-20-3155-2
title: "Claude Desktop ran a device check, Umber Finch, on under 10% of personal accounts from 2026-12-15 to 2026-12-27; Anthropic removed it in 20.3155.2"
date_disclosed: 2026-12-27
last_updated: 2026-12-31
severity: medium
status: mitigated
ecosystems: [claude-desktop, anthropic, windows, macos, linux]
tools_affected: ["Claude Desktop 20.3155.1 (file present, per two analyses)", "Claude Desktop 19.39161.4 (file present, per LiteLoaderCC)", "Claude Desktop 20.3155.2 (file absent, per Sulat and LiteLoaderCC)", "Claude Desktop 19.39161.8 (file absent, per Sulat)"]
tags: [vendor-statement, vendor-shipped, device-fingerprinting, privacy, telemetry, abuse-prevention, undisclosed-collection, reverse-engineering-report]
---

## TL;DR

[Anthropic says](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude) Claude Desktop ran a fraud prevention test from 2026-12-15 to 2026-12-27 on fewer than 10% of Free, Pro, Max and Ultra accounts, and that the test is off for all users. The check sent hashed machine identifiers, hardware models, operating system, disk encryption, antivirus, VPN and remote-management status. Anthropic says it did not read chats, documents or typed text, and that it is deleting the data. Update Claude Desktop to 20.3155.2 (stable), 20.9373.0 (latest) or 19.39161.8 (staggered) to remove the inactive code. The mobile apps still carry related code until an update ships.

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

No Anthropic page about the check was found on 2026-12-28. One was published by 2026-12-29, per the Update below. [TNW](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic) says the posts do not give the number of accounts, the data collected or how long it is kept.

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

`status` is `mitigated`. On 2026-12-28 the statement that the test is off was one employee's post, and the file's removal was the two analysts' finding. Anthropic published both on its support page by 2026-12-29.

## Am I affected?

- You ran Claude Desktop signed in to a Claude account on a build that carries the file. Sulat first found it in a Linux release of 2026-12-15. Anthropic says the test reached fewer than 10% of Free, Pro, Max and Ultra accounts using the app.
- Your installed build still carries the file. Sulat gives this check for a Mac with Node.js. It prints a line if the file is there:

```bash
npx @electron/asar list "/Applications/Claude.app/Contents/Resources/app.asar" | grep umber
```

No source read gives a way to tell whether the check ran for your account. Anthropic's page of 2026-12-29 says the test never ran on Team, Enterprise or API accounts.

## If you are affected

1. Update Claude Desktop to 20.3155.2 (stable), 20.9373.0 (latest) or 19.39161.8 (staggered), the builds Anthropic names.
2. If people used personal accounts on work machines, Sulat suggests asking Anthropic in writing whether those accounts were in the test. Anthropic says Team and Enterprise accounts were not.
3. Do not install plugins that claim to block or fake the check. Sulat notes that the one it examined runs with deep access to the machine.

## Prevention

- A desktop agent app can read more of the machine than a browser tab. Use the web client on machines where that matters.
- See [agent sandboxing](../prevention/agent-sandboxing.md).

## Update 2026-12-29: Anthropic's support page gives the dates, the share of accounts, the data and the fixed builds

Anthropic published ["Removing a fraud prevention test from Claude"](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude). The sections above this Update describe what was known on 2026-12-28, before the page existed.

What the page states:

- The test ran in Claude Desktop "from December 15 to 27" and reached "fewer than 10% of Free, Pro, Max and Ultra accounts using the app".
- It "never ran on Team or Enterprise plans, API accounts, or Claude Code in the terminal". A personal account on a work device may have been included.
- Data collected, which "varied by device": machine IDs, hardware serial numbers and TPM public keys, hashed on the computer before sending, except a public key the app created, which Anthropic says it hashed before storing. Processor, memory, graphics card and disk model. Operating system version, disk encryption status and antivirus status. Connection type, including whether a VPN or proxy was in use. Time zone, language and country. Whether the computer was accessed remotely or managed by an employer or school. Whether certain tools were present, "such as ones used to disguise a device".
- The code was "broader than the test required, and could have allowed for access to data that we did not collect".
- Anthropic is deleting the data, "except in limited circumstances where we're legally required to keep it".
- Builds with the code removed: 20.3155.2 on the stable channel, 20.9373.0 or higher on the latest channel, 19.39161.8 or higher on the staggered channel.
- The iOS and Android apps "also included code related to a similar test". It is turned off, and coming app updates will remove it.
- A file named Umber Finch on the computer "does not mean that the device check ran or that any data was collected". The page says Claude Desktop created it when asking the server for permission to run the check. The page does not say whether this is the bundled `umber-finch.bin` the analysts list.
- The test "never ran on third-party Claude nor Claude for Government".

LiteLoaderCC's offline run built a 136-field report. Neither account lists which fields were sent for an account in the test.

[The Verge](https://www.theverge.com/ai-artificial-intelligence/1063167/anthropic-claude-umber-finch-module-device-scanner) reported the removal on 2026-12-29.

`status` stays `mitigated`: the desktop code is removed in the builds above, and the mobile apps still carry the related code until their updates ship.

What to do now:

1. Update Claude Desktop. On Linux with apt, Anthropic gives `sudo apt update && sudo apt upgrade`. On managed machines, ask IT to install the update.
2. Update the iOS and Android apps when the next versions arrive.
3. The page gives no way to check whether an account was in the test. Anthropic says no action is needed for deletion.

## Update 2026-12-30: a static analysis of the iOS app, and a second flag name in a forum thread

[Batuhan Saka](https://batuhan.sh/blog/claude-ios-t2003-and-duet/) inspected the Claude iOS app, version 1.261223.19, without running it. The post says the app ships an encrypted 3,447-byte table named `t2003.bin`, a native collector with 55 active probes, and a report path to `/device_check_token`. It says the Claude Duet app ships neither. The author did not capture traffic or decrypt the table, and writes "Code presence shows capability, not how often a personal account triggers it."

The post lists what it did not find in either app: background scheduled tasks, Bluetooth or local network probing, a screenshot observer and clipboard pattern scanning.

Anthropic's support page, read again on 2026-12-30, still says the iOS and Android code is "turned off and no longer collecting data" and that coming app updates will remove it.

A [Hacker News thread](https://news.ycombinator.com/item?id=51104907) of 2026-12-29, 218 points, is titled *What is "Glistening Summit"? Evidence of more fingerprinting inside Claude?* It links a Reddit post that was not opened. One commenter reports a `cai_glistening_summit.next` entry in the browser's local storage for claude.ai, and no `device_check_token` request in about four minutes of captured traffic on 2026-12-29. No analysis read describes what that flag controls, and Anthropic's page does not mention it.

Nothing here changes the steps above. `status` stays `mitigated` until the mobile updates ship.

## Update 2026-12-31: Glistening Summit is Anthropic's own sign-in check and is off in the bundled copy, per Sulat; a class action is filed

[Sulat](https://news.sulat.com/2026/12/30/claude-desktop-sift/) opened Claude Desktop and reports that Glistening Summit is Anthropic's code, in the web pages bundled with the app. A note in the file calls it an "Anti-fraud control for claude.ai sign-in". Sulat says part of it reads 23 details about the browser and device, and that its report is set up to go to the address Umber Finch used. In the bundled copy the function that decides whether to run "always answers no", in 20.3155.1 and in 20.3155.2. Sulat did not see a report sent and did not check the copy claude.ai serves. Its link text says the name is gone from 20.10192.1. That post was not opened.

A widely shared post describes the same code differently:

> 4 seconds after removing Umber, Claude downloaded code that can activate a second fingerprinter called Glistening Summit.
>
> [@omeragoldberg on X, 2026-12-29](https://x.com/omeragoldberg/status/2138060760173490359)

Sulat says the name was already in a build from 2026-12-01, before the Umber Finch test began. No source read shows Glistening Summit collecting or sending data.

A third check, a fingerprinting script from the fraud vendor Sift, sends chat titles and account IDs. It has [its own file](2026-12-claude-desktop-sift-script-chat-titles-account-id-sent-to-fraud-vendor.md).

[Hall Attorneys](https://www.hallattorneys.com/dockets/anthropic) announced a class action complaint over Claude Desktop, N.D. Cal. No. 3:26-cv-17205. Its page says the complaint "contains allegations only; no findings have been made and no class has been certified."

Anthropic's support page, read on 2026-12-31, mentions neither Glistening Summit nor Sift. The steps above are unchanged.

## Sources

- [Sulat, 2026-12-30, updated 2026-12-31](https://news.sulat.com/2026/12/30/claude-desktop-sift/): Glistening Summit and Sift
- [@omeragoldberg on X, 2026-12-29](https://x.com/omeragoldberg/status/2138060760173490359), read through `api.fxtwitter.com`. The attached image was not read
- [Hall Attorneys docket page](https://www.hallattorneys.com/dockets/anthropic), read 2026-12-31. The complaint was not read
- [Hacker News item 51127182](https://news.ycombinator.com/item?id=51127182), 566 points, linking a Reddit post that was not opened

- [Batuhan Saka, "Inside Claude on iOS: Device Checks, Telemetry, and Claude Duet"](https://batuhan.sh/blog/claude-ios-t2003-and-duet/), dated 2026-12-29, updated 2026-12-30, read 2026-12-30. Static analysis only
- [Hacker News item 51104907](https://news.ycombinator.com/item?id=51104907), 2026-12-29, read through the Algolia items API. The Reddit post it links was not opened

- [Anthropic support: Removing a fraud prevention test from Claude](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude), marked "Updated today" when read on 2026-12-29. The page prints no publication date.
- [The Verge, 2026-12-29](https://www.theverge.com/ai-artificial-intelligence/1063167/anthropic-claude-umber-finch-module-device-scanner).
- [LiteLoaderCC, device check analysis, dated 2026-12-25](https://github.com/LiteLoaderCC/LiteloaderCC/blob/main/docs/device-check-umber-finch-conclusions.md) (in Chinese), read through `raw.githubusercontent.com` on 2026-12-28.
- [LiteLoaderCC, risk-control report, update of 2026-12-28](https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md): the 20.3155.2 check. Only its opening sections were read.
- [Sulat, 2026-12-28](https://news.sulat.com/2026/12/28/claude-desktop-device-check/): the per-build file check and the `asar` command.
- [TNW, 2026-12-28](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic). The URL returned 200 when read and 404 to the link checker later on 2026-12-28. A Wayback snapshot of 2026-12-28 exists.
- The three X posts, read through `api.fxtwitter.com` on 2026-12-28.
- [Hacker News item 51080837](https://news.ycombinator.com/item?id=51080837), read through the Algolia items API.
- Not opened: the B1anYu audit and the BlockBeats report Sulat cites, Anthropic's privacy policy, any Claude Desktop release notes. No build was downloaded or inspected by this sweep.
