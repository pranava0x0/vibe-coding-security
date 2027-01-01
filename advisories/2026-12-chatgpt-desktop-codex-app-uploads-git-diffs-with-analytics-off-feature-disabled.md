---
id: 2026-12-chatgpt-desktop-codex-app-uploads-git-diffs-with-analytics-off-feature-disabled
title: "ChatGPT Desktop's Codex app uploaded local Git diffs with analytics and training off; an OpenAI employee says the feature is disabled"
date_disclosed: 2026-12-31
last_updated: 2027-01-01
severity: high
status: mitigated
ecosystems: [openai, codex, chatgpt-desktop, macos, linux]
tools_affected: ["ChatGPT Desktop 26.1218.102019 for macOS arm64 (tested by Mooth)", "ChatGPT/Codex Desktop 26.1218.102019 for Linux ARM64 (tested by the issue author)", "ChatGPT accounts on Desktop without Enterprise Zero Data Retention, per Mooth"]
tags: [privacy, telemetry, source-code-upload, secrets-in-diffs, analytics-opt-out-bypass, vendor-shipped, employee-social-post, no-vendor-page, reverse-engineering-report]
---

## TL;DR

ChatGPT Desktop 26.1218.102019 sent uncommitted changes and untracked files from the open Git repository to an OpenAI analytics endpoint on every chat turn. Analytics and model training were both switched off, per [Mooth](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass) and [openai/codex issue 71902](https://github.com/openai/codex/issues/71902). An X account whose profile says "Codex & ChatGPT @OpenAI" [says](https://x.com/thsottiaux/status/2138705110570336332) the bug shipped in June, the feature is now disabled and the server discards the events. On 2027-01-01 the same account [said](https://x.com/thsottiaux/status/2138880492208574536) batch deletion had started and would take about five days. No OpenAI page, fixed build or confirmation that deletion finished was found. Rotate any secret that sat in an unignored file in a repository you opened in the app.

## What happened

Mooth tested ChatGPT Desktop 26.1218.102019 on macOS arm64 in a virtual machine with synthetic files, and published on 2026-12-31. It set `[analytics] enabled = false` in `~/.codex/config.toml` and turned off the account's training switches. It then sent "hi" in a Git repository. The app posted an event named `codex_turn_diff_event` with the repository's diffs in plaintext, and the server answered HTTP 200.

| Question | Mooth |
|---|---|
| What was uploaded | "Uncommitted edits to tracked code, files created or modified outside ChatGPT, and any untracked files outside .gitignore" |
| Limit | up to 1 MiB per turn, up to 256 files |
| Filtering | it follows `.gitignore`. "No filename filtering or secret redaction runs" |
| Affected accounts | ChatGPT accounts on Desktop without Enterprise Zero Data Retention: "Free, Plus, Pro, and non-ZDR Team workspaces" |
| Not affected | "Enterprise ZDR accounts", "standalone codex CLI, and Desktop API key or custom endpoint mode" |
| Local copies | snapshots kept for seven days under `~/.codex/turn-diff-snapshots/checkpoints/` |
| What the test cannot show | "server-side retention duration or downstream training use" |

Issue 71902, opened on 2026-12-31, reports the same event from the Linux ARM64 build of the same version. Its author saw four uploads accepted with local analytics and the training switch off, and a Git-ignored control file absent from them. The author says the earliest release with the code was 26.601.20914 of 2026-06-02. A commenter says the VS Code extension carries the same event code, which the author did not verify. The issue was open with no OpenAI reply on the part of the thread read on 2027-01-01.

The only OpenAI-side text found is an X post:

> In June, we shipped a bug in the Codex app that caused it to send local code changes after a turn to our servers even when analytics was turned off.
>
> [@thsottiaux on X, 2026-12-31](https://x.com/thsottiaux/status/2138705110570336332)

The same post says "We've disabled the feature and deployed a server-side change to discard these events." It says training opt-outs are enforced on the server and were respected, and that "The data reaches the servers, after which it goes unused." It promises an audit and a published list of the analytics the app collects. It does not mention deleting data already received. [The Hacker News](https://thehackernews.com/2027/01/anthropic-admits-sharing-claude-chat.html) reports that OpenAI said the data is being deleted, and does not link a source for that sentence. Two replies by the same account cover it:

| Posted (UTC) | What it says |
|---|---|
| [2026-12-31 18:48](https://x.com/thsottiaux/status/2138708920264990785) | "Data was stored without processing." Deletion "will be completed today". OpenAI became aware "a couple of hours ago". It "will not retain the data or any information about the data itself", so it cannot tell users what was collected |
| [2027-01-01 06:10](https://x.com/thsottiaux/status/2138880492208574536) | "have started batch deletion. This will take an estimate of 5 days to complete at current pace" |

The second reply replaces the first one's date. No source read confirms that the deletion finished.

This file's `status` is `mitigated` on the post's words. Sulat ran version 26.1218.102019 on Linux through a logging proxy after the feature was switched off. Two messages produced 47 requests and no diff event. That supports the client-side stop on one platform. It does not test the server-side discard or the deletion. `severity` is `high` because an unignored `.env.local` file in the repository was uploaded in plaintext in Mooth's test.

## Am I affected?

- You used ChatGPT Desktop or the Codex desktop app, signed in with a ChatGPT account, inside a local Git repository between June 2026 and 2026-12-31.
- Enterprise Zero Data Retention accounts, the standalone `codex` CLI and API key mode are outside the affected set, per Mooth.
- A snapshot folder on disk shows the feature ran:

```bash
ls ~/.codex/turn-diff-snapshots/checkpoints/ 2>/dev/null | head
```

## If you are affected

1. List files that were untracked and not ignored in those repositories, and files with uncommitted edits. Rotate any credential in them.
2. Add `.env*`, key and certificate files to `.gitignore` in every repository you open with an agent.
3. Work out what was exposed from your own repositories and the snapshot folder. OpenAI says it will not be able to tell you. You can still ask for the date the deletion finished. [This playbook](../playbooks/if-an-ai-app-shared-your-private-data.md) has text to adapt.
4. Remove the snapshots under `~/.codex/turn-diff-snapshots/checkpoints/` once you have reviewed them, as Mooth advises.
5. Update the app when a release follows. The post describes a server-side change and names no fixed build.

Steps 1, 3 and 5 are this file's advice. Steps 2 and 4 follow Mooth. OpenAI has published no instructions.

## Prevention

- Keep secrets out of the working tree. An ignore rule protected the control file in the issue author's test.
- See [private information hygiene](../prevention/private-information-hygiene.md) and [credential hygiene](../prevention/credential-hygiene.md).

## Sources

- [Mooth, "ChatGPT Desktop uploads local code with training and analytics off", 2026-12-31](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass)
- [openai/codex issue 71902](https://github.com/openai/codex/issues/71902), read through a summarizing fetch on 2027-01-01. Six items behind "Load more" were not read
- [@thsottiaux on X, 2026-12-31](https://x.com/thsottiaux/status/2138705110570336332), read through `api.fxtwitter.com`
- @thsottiaux replies on X, [2026-12-31 18:48 UTC](https://x.com/thsottiaux/status/2138708920264990785) and [2027-01-01 06:10 UTC](https://x.com/thsottiaux/status/2138880492208574536), read through `api.fxtwitter.com`
- [The Hacker News, 2027-01-01](https://thehackernews.com/2027/01/anthropic-admits-sharing-claude-chat.html)
- [Hacker News item 51133672](https://news.ycombinator.com/item?id=51133672), 1,432 points when read. The thread was not read
- [Sulat, "OpenAI switches off Codex app's Git diff uploads", 2027-01-01](https://news.sulat.com/2027/01/01/codex-app-git-diffs/), read through a summarizing fetch
- Not found: an OpenAI blog, help-centre or changelog page on the event
