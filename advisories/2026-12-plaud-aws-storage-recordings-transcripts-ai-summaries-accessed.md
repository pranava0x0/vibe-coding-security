---
id: 2026-12-plaud-aws-storage-recordings-transcripts-ai-summaries-accessed
title: "Plaud: recordings, transcripts and AI summaries of some customer workspaces accessed in its AWS storage; affected users emailed"
date_disclosed: 2026-12-31
last_updated: 2027-01-01
severity: medium
status: contained
ecosystems: [plaud, saas, ai-notetaker]
tools_affected: ["Plaud personal and Team workspaces named in Plaud's email"]
tags: [breach, vendor-incident, ai-notetaker, recordings, transcripts, cloud-storage, private-information]
---

## TL;DR

[Plaud says](https://security.plaud.ai/notice) an unauthorized actor accessed certain recordings, transcriptions and AI summaries belonging to a subset of customer workspaces in its AWS cloud storage. It found the activity on 2026-12-15 and identified the affected customers on 2026-12-31. Plaud is emailing them and cannot yet say which files were accessed. If you are notified, treat anything said in your recordings as disclosed, and rotate any credential spoken or shown in them.

## What happened

The notice was last updated on 2026-12-31.

| Point | Plaud's statement |
|---|---|
| Discovery | "On December 15, 2026, we discovered potential unauthorized activity in a limited portion of our AWS cloud storage." |
| Data | "certain recordings, transcriptions, and AI summaries belonging to a subset of our customers were accessed by the unauthorized actor" |
| Misuse | "we have no evidence that the affected data has been misused in any way" |
| Containment | its outside experts "confirmed that the unauthorized access to our AWS cloud storage has been remediated" |
| Which files | not yet available. Plaud expects to show it "within the Plaud application in the near future" |
| Notification | by email from `no-reply@plaud.ai`, in stages. Team workspace administrators are notified directly |

The notice gives no count of workspaces, no start date for the access and no cause. It describes the attacks it is defending against as "increasingly common AI-driven attacks" and says no more about the method.

## Am I affected?

- Plaud's email to you, or to your Team workspace administrator, says your information was identified as affected.
- The notice says a missing email "alone doesn't tell you whether your workspace was affected", because emails go out in stages.

## If you are affected

1. List what your recordings hold: meetings with customers, design reviews, credentials read aloud, screens described.
2. Rotate any secret that was spoken in a recorded meeting.
3. Tell the people you recorded if your duties to them require it.
4. Enable two-step verification on the Plaud account, as the notice suggests.
5. Ignore messages that ask for a password or code. The notice names `security.plaud.ai` and `web.plaud.ai` as its addresses.

Steps 1 to 3 are this file's advice.

## Prevention

- Keep secrets out of recorded meetings, and delete recordings you no longer need from any note-taking service.
- See [private information hygiene](../prevention/private-information-hygiene.md).

## Sources

- [Plaud, "Plaud Cybersecurity Incident: What You Need to Know"](https://security.plaud.ai/notice), last updated 2026-12-31, read 2027-01-01. Single source: the vendor
- [Hacker News item 51140232](https://news.ycombinator.com/item?id=51140232), 52 points when read. The thread was not read
