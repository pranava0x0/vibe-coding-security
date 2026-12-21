---
id: 2026-12-gemini-web-chat-titles-public-notification-feed-signed-out-koeck-fixed-2026-11-19
title: "Gemini web app: a signed-out client could receive other users' chat titles and IDs from a notification feed, researcher says fixed 2026-11-19"
date_disclosed: 2026-12-19
last_updated: 2026-12-21
severity: medium
status: unconfirmed
ecosystems: [google, gemini, ai-chat, web]
tools_affected: ["Gemini web app (gemini.google.com)"]
tags: [data-exposure, access-control, chat-titles, ai-chat, service-side-fix, single-source]
---

## TL;DR

Researcher [Paul Koeck](https://paul.koeck.dev/writeups/gemini-chat-titles) wrote on 2026-12-19 that a notification feed behind `gemini.google.com` sent chat titles and chat IDs across accounts to a client that was signed out. Each event also carried a stable pseudonymous user identifier, so titles from one user could be grouped. He says the events did not contain full prompts or Gemini's replies. He says Google marked the issue fixed on 2026-11-19 and confirmed a $31,337 reward. Google has published no statement that this sweep found, and users have no action to take.

## What happened

Every fact here is from Koeck's write-up, read on 2026-12-21.

Gemini streams task updates to the browser through a Google service the post calls Punctual. Koeck says the browser's subscription included his own user ID as a filter. He left the filter out and "updates started coming in for chats that weren't mine". He then repeated the test signed out, with "No cookies, no OAuth token", and got the "Same feed."

He says private objects were rejected for a signed-out client, but Gemini's per-user notifications "had their owner set to `is_public`".

What an event held, per the post:

- A stable pseudonymous user identifier.
- The chat ID and a turn ID.
- The chat title that Gemini generated from the prompt, present while the task was still `in_progress`.
- A status and timestamps.

What it did not hold: "the events didn't contain full prompts or Gemini's replies. I couldn't pull up someone's entire chat history from this feed."

Koeck says "I used a script to count incoming events. I didn't read through anyone else's titles or open their chats." The post does not say how long the feed had been open in this way, and it reports no abuse.

| Date | Koeck's timeline |
|---|---|
| 2026-09-07 | Reported to Google |
| 2026-09-10 | Google accepted the report |
| 2026-11-19 | Google marked the issue as fixed |
| 2026-11-28 | Koeck ran his original test again, signed out. The subscription was accepted and no conversation events arrived |
| 2026-12-03 | Google's Vulnerability Reward Program confirmed the reward |

Koeck says of the fix: "I don't know what Google changed internally."

The write-up's header reads "Google critical" beside the reward. The acceptance, the fix date and the reward are Koeck's account. No Google statement and no CVE were found.

## Am I affected?

- You used the Gemini web app before 2026-11-19 and a task produced a title update on that feed. The post says anyone whose chat did so "could show up in the same subscription".
- A chat title can carry what the prompt was about. The post's sample titles, which Koeck says he made up, are a salary question and a notice-period question.

No source says anyone other than the researcher read the feed.

## If you are affected

The fix is on Google's side, per the researcher. There is nothing to install or rotate.

If a Gemini chat title before 2026-11-19 could have held a secret, such as a key pasted as the first line of a prompt, rotate that secret.

## Prevention

For people who build chat or agent products:

- Check who receives a change notification, not only who can open the object it describes.
- Keep user content, such as generated titles, out of event paths and topic names.
- Test access control with the owner's session open beside the outsider's, so a silent feed is not mistaken for a blocked one.

See [auditing a vibe-coded repo](../playbooks/auditing-a-vibe-coded-repo.md).

## Sources

- [Paul Koeck, "How I Got a Live Feed of Everyone's Gemini Chat Titles"](https://paul.koeck.dev/writeups/gemini-chat-titles), 2026-12-19, read 2026-12-21. Single source: the researcher.
- [Hacker News item 50980867](https://news.ycombinator.com/item?id=50980867), 825 points when read on 2026-12-21. The thread was not read for Google-affiliated comments.
- No Google page was found or opened. X, Bluesky and Reddit were not covered.
