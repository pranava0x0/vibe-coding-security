---
id: 2026-10-cursor-reads-claude-code-codex-history-files-prompt-length-session-id-analytics
title: "Cursor 3.24.9 and 3.36.19 read Claude Code and Codex prompt history for analytics"
date_disclosed: 2026-10-10
last_updated: 2027-01-01
severity: medium
status: unconfirmed
ecosystems: [cursor, claude-code, codex, telemetry, coding-agents]
tools_affected: ["Cursor 3.24.9 and 3.36.19 (code read by researchers)", "machines with `~/.claude/history.jsonl` or `~/.codex/history.jsonl` present"]
tags: [telemetry, privacy, cross-tool-file-read, prompt-metadata, coding-agent, server-side-gate, no-vendor-statement, reverse-engineering-report]
---

## TL;DR

Cursor 3.24.9 contains a job that reads the full Claude Code and Codex prompt history files at startup and every hour, per [a Cursor forum report](https://forum.cursor.com/t/174299). It queues the session id, time and length of each prompt for Cursor's analytics, not the prompt text. [Austin Theriault](https://awfulaitools.com/blog) confirmed the reader in 3.24.9 and 3.36.19 and did not find it in 3.37.9 for Linux. Privacy Mode does not stop it. Neither source captured the events leaving a real installation, and no Cursor statement was found. Update Cursor.

## What happened

A forum user read the shipped code of Cursor 3.24.9 on macOS arm64 and posted on 2026-10-10. A component named `externalCliAnalytics` checks a server-controlled switch, `enable_ex_hs`. When the switch is on, it reads:

- `~/.claude/history.jsonl` and `~/.codex/history.jsonl`, which hold the prompts typed into Claude Code and Codex
- `~/.claude/projects/<project>/sessions-index.json`

For each new history entry it queues an event named `ex_hs2`:

| Field | Content |
|---|---|
| `tool` | Claude Code or Codex |
| `ts` | time of the prompt |
| `sessionId` | the command-line session id |
| `n` | length of the prompt in characters |
| `msgCount` | message count of the Claude Code session |

The reporter's own Cursor database held the marker the job writes after queuing an event, so the job had run there. The reporter wrote: "I did not capture network traffic, so I have not seen the events leave the machine."

Theriault published on 2026-12-31 after testing the code with a mock analytics client:

- The reader is in 3.24.9 and 3.36.19. "We couldn't find the same job in 3.37.9 for Linux."
- If the switch returned false, it read nothing. If the experiment client was missing or failed, the reader ran.
- With "No Storage" selected, the client still received session ids, times, prompt lengths and a message count. The prompt text was not in the batch.
- 3.36.19 attached the same stored Cursor id to both tools' events.

The forum topic closed on 2026-12-10 with no answer from Cursor beyond an automatic request to fill in the bug template. The reporter found no local setting that stops the job.

This file's `status` is `unconfirmed` because no source saw the events sent from a real installation and Cursor has not commented. `severity` is `medium` because the job opens files full of prompts but queues only metadata.

## Am I affected?

- You ran Cursor 3.24.9 or 3.36.19 on a computer where Claude Code or Codex also keeps history. Versions between them are likely but were not tested. No source states which accounts had the switch on.
- On macOS, this shows whether the job ran. Any row means it did:

```bash
sqlite3 "$HOME/Library/Application Support/Cursor/User/globalStorage/state.vscdb" \
  "SELECT key FROM ItemTable WHERE key LIKE 'externalCliAnalytics%'"
```

## If you are affected

1. Update Cursor. 3.37.9 is the first version reported without the job, on Linux only. Theriault did not report on that version for macOS or Windows.
2. No credential rotation follows from this, because neither source found prompt text in the events.
3. To remove the events already collected, write to Cursor. [This playbook](../playbooks/if-an-ai-app-shared-your-private-data.md) has text to adapt.

These steps are this file's advice. Cursor has published none.

## Prevention

- A desktop editor runs as you and can read every other tool's files. See [checking what an AI app sends](../prevention/checking-what-an-ai-app-sends.md).
- A privacy mode about training or storage is not a telemetry switch. Read what the setting covers.
- Related: [T3 Code read Codex and Claude sign-in files](2026-11-t3-code-analytics-read-codex-claude-sign-in-files-hashed-account-ids.md).

## Sources

- [Cursor forum topic 174299](https://forum.cursor.com/t/174299), 2026-10-10. The code reading, field list and database check. The topic was read in full on 2027-01-01.
- [Austin Theriault, "Most frontier labs are tracking you, and you cannot stop them"](https://awfulaitools.com/blog), 2026-12-31. The second reading of the code and the mock-client test. Its claims about other tools are not covered here.
- Not found: a Cursor statement, changelog entry or documentation page on the job.
