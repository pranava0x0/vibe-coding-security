---
id: 2026-12-claude-desktop-sift-script-chat-titles-account-id-sent-to-fraud-vendor
title: "Claude Desktop's Sift fraud script reports chat titles, chat addresses and account IDs, per a published request and a second test; no Anthropic statement"
date_disclosed: 2026-12-31
last_updated: 2026-12-31
severity: medium
status: active
ecosystems: [claude-desktop, anthropic, macos, web]
tools_affected: ["Claude Desktop for macOS (cache file from 2026-09-11, per David Bellamy)", "Claude Desktop 2.31226.1 for macOS (tested 2026-10-11 to 2026-10-20, per Kaamel)", "Claude Desktop 20.3155.2 (script address present, per Sulat)", "claude.ai in a browser (same code, per Sulat; not tested signed in)"]
tags: [privacy, telemetry, device-fingerprinting, third-party-script, subprocessor, chat-titles, vendor-shipped, no-vendor-statement, reverse-engineering-report]
---

## TL;DR

Claude Desktop loads a fingerprinting script from Sift, a fraud detection company, and the script's report carries the title of the open chat, the chat's address and the account ID. [David Bellamy published](https://github.com/DavidBellamy/claude-sift-beacon-evidence) a cached request from his Mac on 2026-12-31, and [Sulat](https://news.sulat.com/2026/12/31/claude-chat-titles-sift/) reproduced the title in a test. Message text was not in either. No Anthropic statement on Sift was found. No source read names a setting that stops the script.

## What happened

Bellamy's repository holds two files from the Claude Desktop cache on macOS. Its README says one is a response dated 2026-09-11 from an `s-cdn.anthropic.com` image address, with a chat title, a `/chat/<uuid>` path, account and session IDs and about 75 fingerprint values in the request. The README says "Message body text was **not** in this beacon."

> I had already stopped using Claude, but I just found a third-party fraud tracker that Claude installed unknown to me - Sift Science - disguised under an anthropic domain
>
> [@DavidRBellamy on X, 2026-12-31](https://x.com/DavidRBellamy/status/2138458339247833340)

Sulat checked the file and ran Sift's script on a test page with every outgoing request blocked.

| Claim | Bellamy | Sulat |
|---|---|---|
| Chat title in the report | yes, in the cached request | yes, in its own test |
| Message text in the report | no | no |
| Account ID in the report | yes | yes |
| Where the request goes | Sift, behind an Anthropic address | the server's certificate "was issued to Sift Science, Inc." |
| How often | "hundreds of background requests" | one report per page load in its test. Only the public file was checked |
| "Installed" | "installed unknown to me" | "Nothing separate gets installed. The script loads with Claude's web page" |

Sulat says Claude's settings blank search words and prompts out of web addresses before Sift's script reads them, and nothing covers the page title. It says the same code runs on claude.ai in a browser, and that it tested neither with a signed-in account.

[Kaamel](https://www.kaamel.com/blog/en-claude-desktop-privacy-audit) tested Claude Desktop 2.31226.1 for macOS between 2026-10-11 and 2026-10-20 and published on 2026-10-30. It found the script loaded "at most launches" before sign-in, and that its report carries "the page address and title". In its one opt-out run the script kept sending the account ID after an opt-out made inside the app.

The sources disagree on the destination. Kaamel says "The beacon goes to an Anthropic service, so whatever reaches Sift goes server to server." Sulat says the anthropic.com address is an alias for a Sift server.

[A Hacker News commenter](https://news.ycombinator.com/item?id=51131957) tested Claude Team in a browser on 2026-12-31. The commenter could not reproduce the title, and says Sift received the account ID and incognito status before anything was typed.

[Sulat's earlier post](https://news.sulat.com/2026/12/30/claude-desktop-sift/) says its test of the script produced one request with 77 fields. It says Anthropic names Sift on its public supplier list and not in its privacy policy, and that the cookie table lists Sift's `__ssid` cookie as "Security" without naming Sift. It says the script address was in a Linux build from late October 2026 and is in 20.3155.2.

[Anthropic's support page](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude) on the removed device check, read on 2026-12-31, does not mention Sift.

This file's `severity` is `medium`. A chat title can state a health, legal or work matter, and it is tied to an account ID. No source reports message text leaving.

## Am I affected?

- Bellamy's file is from Claude Desktop on macOS. Kaamel's test was on macOS. No source read tested Windows or Linux traffic.
- Kaamel saw the account ID sent on Free and Team accounts. No source says Team or Enterprise plans are excluded.
- The command below is the first part of the check in Bellamy's README. It searches the Claude Desktop cache folder for requests to the image address:

```bash
grep -a -r -l 's-cdn.anthropic.com/images/' ~/Library/"Application Support"/Claude/Cache/Cache_Data | head -n 1
```

A file name in the output means a cached request exists. The README warns to remove the `S`, `ui` and `uu` values before sharing any output.

## If you are affected

1. Treat chat titles in Claude Desktop as shared with a fraud vendor. Rename chats whose titles state something you would not share.
2. Updating Claude Desktop does not remove the script, per Sulat.
3. Anthropic's privacy pages describe how to request a copy or deletion of your data, per Sulat. Those pages were not opened by this sweep.

Step 1 is this file's advice. No source read gives a vendor instruction.

## Prevention

- When you build an app, set a fixed page title before any third-party script runs. Sulat's test sent only "Claude" when the title was set to that first.
- See [private information hygiene](../prevention/private-information-hygiene.md).

## Sources

- [David Bellamy, claude-sift-beacon-evidence](https://github.com/DavidBellamy/claude-sift-beacon-evidence), README read through `raw.githubusercontent.com` on 2026-12-31. The two cache files were not downloaded
- [@DavidRBellamy on X, 2026-12-31](https://x.com/DavidRBellamy/status/2138458339247833340), read through `api.fxtwitter.com`, which returned the post's opening
- [Sulat, "Claude sent a private chat title to a fraud detection company", 2026-12-31](https://news.sulat.com/2026/12/31/claude-chat-titles-sift/)
- [Sulat, "Claude Desktop's other two device checks: Sift explained", 2026-12-30, updated 2026-12-31](https://news.sulat.com/2026/12/30/claude-desktop-sift/)
- [Kaamel, Claude Desktop privacy audit, 2026-10-30](https://www.kaamel.com/blog/en-claude-desktop-privacy-audit). Only its Sift and opt-out sections were read
- [Hacker News item 51130170](https://news.ycombinator.com/item?id=51130170), 857 points when read, including comment 51131957, through the Algolia items API. The commenter's own submission, item 51131804, links a repository that was not opened
- [Anthropic support page on the removed device check](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude), read 2026-12-31
- Not opened: Anthropic's subprocessor list (the page did not render to `curl`), its privacy policy and cookie table, the LiteLoaderCC recording Sulat cites, Sift's documentation
- Related: [the Umber Finch device check](2026-12-claude-desktop-umber-finch-device-check-test-turned-off-file-removed-20-3155-2.md)
