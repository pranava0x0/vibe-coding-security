---
id: 2026-12-claude-desktop-sift-script-chat-titles-account-id-sent-to-fraud-vendor
title: "Anthropic: chat, project and artifact titles went to fraud vendor Sift from June 2024 to December 2026; restart Claude Desktop, update mobile to 1.260709"
date_disclosed: 2026-12-31
last_updated: 2027-01-01
severity: medium
status: mitigated
ecosystems: [claude-desktop, anthropic, macos, web]
tools_affected: ["Claude on the web and Claude Desktop, all plans, June 2024 to December 2026 (per Anthropic)", "Claude Code on the web, January to May 2026 (per Anthropic)", "Claude Code on Claude Desktop, January to December 2026 (per Anthropic)", "Claude Duet on the web and in Claude Desktop, September to December 2026 (per Anthropic)", "Claude for iOS and Android before 1.260709 (location, apps released September 2025 to July 2026, per Anthropic)", "Claude Console (page addresses, per Anthropic)", "Claude Desktop for macOS (cache file from 2026-09-11, per David Bellamy)", "Claude Desktop 2.31226.1 for macOS (tested 2026-10-11 to 2026-10-20, per Kaamel)", "Claude Desktop 20.3155.2 (script address present, per Sulat)", "claude.ai in a browser (same code, per Sulat; not tested signed in)"]
tags: [privacy, telemetry, device-fingerprinting, third-party-script, subprocessor, chat-titles, vendor-shipped, vendor-statement, location-data, reverse-engineering-report]
---

## TL;DR

[Anthropic says](https://support.claude.com/en/articles/19350237-chat-titles-and-location-data-erroneously-shared-with-our-fraud-prevention-provider) it unintentionally sent chat, project and artifact titles to Sift, its fraud vendor, from Claude on the web and Claude Desktop between June 2024 and December 2026. Page addresses that held a pre-filled prompt went too, and in limited cases the location of mobile app users. It says full conversations were not shared, and that titles were not shared from the Claude API, Bedrock, Vertex AI or the Claude Code CLI. Refresh open Claude tabs, restart Claude Desktop, and update the mobile app to 1.260709 or later.

## What happened

The account below is what researchers published on 2026-12-30 and 2026-12-31, before Anthropic's page. The vendor's account is under "Update 2027-01-01".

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

Sulat says Claude's settings blank search words and prompts out of web addresses before Sift's script reads them, and nothing covers the page title. Anthropic's later page says an address "may have included" a pre-filled prompt. Sulat says the same code runs on claude.ai in a browser, and that it tested neither with a signed-in account.

[Kaamel](https://www.kaamel.com/blog/en-claude-desktop-privacy-audit) tested Claude Desktop 2.31226.1 for macOS between 2026-10-11 and 2026-10-20 and published on 2026-10-30. It found the script loaded "at most launches" before sign-in, and that its report carries "the page address and title". In its one opt-out run the script kept sending the account ID after an opt-out made inside the app.

The sources disagree on the destination. Kaamel says "The beacon goes to an Anthropic service, so whatever reaches Sift goes server to server." Sulat says the anthropic.com address is an alias for a Sift server.

[A Hacker News commenter](https://news.ycombinator.com/item?id=51131957) tested Claude Team in a browser on 2026-12-31. The commenter could not reproduce the title, and says Sift received the account ID and incognito status before anything was typed.

[Sulat's earlier post](https://news.sulat.com/2026/12/30/claude-desktop-sift/) says its test of the script produced one request with 77 fields. It says Anthropic names Sift on its public supplier list and not in its privacy policy, and that the cookie table lists Sift's `__ssid` cookie as "Security" without naming Sift. It says the script address was in a Linux build from late October 2026 and is in 20.3155.2.

[Anthropic's support page](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude) on the removed device check, read on 2026-12-31, did not mention Sift. Anthropic had published a separate page on Sift by 2027-01-01.

This file's `severity` is `medium`. A chat title can state a health, legal or work matter, and it is tied to an account ID. Anthropic says full conversations were not shared. Titles and page addresses may carry prompt text.

## Am I affected?

- Anthropic's list, added 2027-01-01: Claude on the web and Claude Desktop on all plans, Claude Code on the web and on Claude Desktop, Claude Duet, and the mobile apps for location. The dates are in the Update below.
- The bullets below are the researchers' findings from before that page.
- Bellamy's file is from Claude Desktop on macOS. Kaamel's test was on macOS. No source read tested Windows or Linux traffic.
- Kaamel saw the account ID sent on Free and Team accounts. No source says Team or Enterprise plans are excluded.
- The command below is the first part of the check in Bellamy's README. It searches the Claude Desktop cache folder for requests to the image address:

```bash
grep -a -r -l 's-cdn.anthropic.com/images/' ~/Library/"Application Support"/Claude/Cache/Cache_Data | head -n 1
```

A file name in the output means a cached request exists. It does not show that a private title was in it. The README warns to remove the `S`, `ui` and `uu` values before sharing any output.

To see whether your titles were in those requests, run [`tools/check_sift_titles.py`](../tools/check_sift_titles.py) before clearing the cache. It reads the title field (`t`) and the page address (`u`) of each cached request, and prints counts only unless you pass `--show-titles`. It was checked against Bellamy's published file, where it finds the title and an HTTP 200 reply dated 2026-09-11. The default Windows and Linux folders in it are untested.

No titles found does not prove none were sent. The cache drops old entries, and Anthropic's dates start in June 2024.

## If you are affected

1. Refresh open Claude and Claude Duet tabs and restart Claude Desktop, as Anthropic asks. Update Claude for iOS or Android to 1.260709 or later.
2. Treat titles of chats, projects and artifacts from the affected dates as shared with Sift. Anthropic says Sift is working with it to delete them.
3. Sulat wrote on 2026-12-31 that updating Claude Desktop does not remove the script. Anthropic's page does not say the script is removed, only that the data sharing is being fixed.
4. [Anthropic's privacy policy](https://www.anthropic.com/legal/privacy) says you may submit a request to exercise your data rights. [This playbook](../playbooks/if-an-ai-app-shared-your-private-data.md) has text to adapt, including a request for the date deletion finished. As read on 2027-01-01, Anthropic's page says Sift is working on deletion and does not say it is complete.

Step 1 is Anthropic's instruction. Step 2 is this file's advice.

## Prevention

- When you build an app, set a fixed page title before any third-party script runs. Sulat's test sent only "Claude" when the title was set to that first.
- See [private information hygiene](../prevention/private-information-hygiene.md).

## Update 2027-01-01

Anthropic published [a support page](https://support.claude.com/en/articles/19350237-chat-titles-and-location-data-erroneously-shared-with-our-fraud-prevention-provider) that says "we unintentionally sent chat, project, and artifact titles to Sift" and "Sift doesn't need all this data, and we shouldn't have sent it."

| Data | Anthropic's statement |
|---|---|
| Chat titles | usually short summaries Claude writes. They "can also quote prompts word-for-word, and be edited by users directly" |
| Full conversations | "Full conversations were not shared." |
| Page addresses | a link with a pre-filled prompt "may have included that prompt". On Claude Console, addresses may have included search text, usage filters or the start of a prompt from a shared Playground link |
| API traffic | "API requests and responses were not shared." |
| Location | if the mobile app had location access, "Sift may have collected your device's location on apps released between September 2025 and July 2026" |
| Sift's use | "Sift has assured us it does not use this title data to train its models." |

| Surface | Dates Anthropic gives |
|---|---|
| Claude on the web and Claude Desktop, all plans | June 2024 to December 2026 |
| Claude Code on the web | January to May 2026 |
| Claude Code on Claude Desktop | January to December 2026 |
| Claude Duet on the web and in Claude Desktop | September to December 2026 |

The page says titles were not shared from the Claude API, Amazon Bedrock, Google Vertex AI, Microsoft Foundry, Claude Code in the terminal, Claude Desktop in third-party mode or Claude for Government. It says Anthropic is "fixing the issue for all users", that Sift is working with it to delete the data, and that it is auditing the data it shares with other vendors. It names no fixed Desktop build and does not mention the account ID the researchers saw.

> We're auditing all our vendor relationships right now, and will report any findings.
>
> [@AnthropicAI on X, 2027-01-01](https://x.com/anthropicai/status/2138823724597948788)

The post is signed by Rahul Patil, who writes that he leads engineering at Anthropic. It says the company "disclosed two privacy incidents in the past week" and was "too slow" in telling users.

`status` moved from `active` to `mitigated` on Anthropic's statement. The page also says "We're continuing to investigate and will update this page if we discover any further erroneous data sharing with Sift." No source read has re-tested the script since the page was published.

## Sources

- [Anthropic, "Chat titles and location data erroneously shared with our fraud prevention provider"](https://support.claude.com/en/articles/19350237-chat-titles-and-location-data-erroneously-shared-with-our-fraud-prevention-provider), read 2027-01-01
- [@AnthropicAI on X, 2027-01-01](https://x.com/anthropicai/status/2138823724597948788), read through `api.fxtwitter.com`
- [The Hacker News, 2027-01-01](https://thehackernews.com/2027/01/anthropic-admits-sharing-claude-chat.html)
- [David Bellamy, claude-sift-beacon-evidence](https://github.com/DavidBellamy/claude-sift-beacon-evidence), README read through `raw.githubusercontent.com` on 2026-12-31. The cached request file was downloaded on 2027-01-01, matched the README's SHA-256 and was decoded. The script file was not downloaded
- [@DavidRBellamy on X, 2026-12-31](https://x.com/DavidRBellamy/status/2138458339247833340), read through `api.fxtwitter.com`, which returned the post's opening
- [Sulat, "Claude sent a private chat title to a fraud detection company", 2026-12-31](https://news.sulat.com/2026/12/31/claude-chat-titles-sift/)
- [Sulat, "Claude Desktop's other two device checks: Sift explained", 2026-12-30, updated 2026-12-31](https://news.sulat.com/2026/12/30/claude-desktop-sift/)
- [Kaamel, Claude Desktop privacy audit, 2026-10-30](https://www.kaamel.com/blog/en-claude-desktop-privacy-audit). Only its Sift and opt-out sections were read
- [Hacker News item 51130170](https://news.ycombinator.com/item?id=51130170), 857 points when read, including comment 51131957, through the Algolia items API. The commenter's own submission, item 51131804, links a repository that was not opened
- [Anthropic support page on the removed device check](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude), read 2026-12-31
- [Anthropic privacy policy](https://www.anthropic.com/legal/privacy), the section on data rights, read 2027-01-01
- Not opened: Anthropic's subprocessor list (the page did not render to `curl`), its cookie table, the LiteLoaderCC recording Sulat cites, Sift's documentation
- Related: [the Umber Finch device check](2026-12-claude-desktop-umber-finch-device-check-test-turned-off-file-removed-20-3155-2.md)
