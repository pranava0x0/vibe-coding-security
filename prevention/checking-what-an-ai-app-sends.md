# Checking what an AI app sends

> Find out which services a desktop AI app or coding CLI talks to, and whether your code, prompts or titles are in the traffic.

## Why this matters

In 2026 several coding tools sent more than users expected, and a settings switch did not always stop it:

- [Grok Build uploaded whole repositories](../advisories/2026-07-grok-build-silent-full-repo-upload-xai-storage.md), including files the agent never read.
- [ZCode uploaded workspaces with Git history](../advisories/2026-09-zhipu-zcode-silent-workspace-git-history-upload.md).
- [Cursor read Claude Code and Codex history files](../advisories/2026-10-cursor-reads-claude-code-codex-history-files-prompt-length-session-id-analytics.md).
- [T3 Code sent hashed Codex and Claude account ids](../advisories/2026-11-t3-code-analytics-read-codex-claude-sign-in-files-hashed-account-ids.md).
- [The Codex app uploaded Git diffs](../advisories/2026-12-chatgpt-desktop-codex-app-uploads-git-diffs-with-analytics-off-feature-disabled.md) with analytics off.
- [Claude sent chat titles to a fraud vendor](../advisories/2026-12-claude-desktop-sift-script-chat-titles-account-id-sent-to-fraud-vendor.md) through an address on Anthropic's own domain.

## Three levels of proof

| Level | Shows | Does not show |
|---|---|---|
| 1. The app contains a tracker | the code is there | that it ran |
| 2. The app contacted it | a request was made | what was in it |
| 3. You captured the request | the actual content | what the server kept |

Do not report level 1 as level 3.

## Levels 1 and 2: scan this computer (2 minutes)

```bash
curl -sSfO https://raw.githubusercontent.com/pranava0x0/vibe-coding-security/main/tools/ai_app_trackers.py
python3 ai_app_trackers.py
```

It needs Python 3, reads local files and sends nothing. It looks for Claude Desktop, Claude Code CLI, ChatGPT and Codex Desktop, Codex CLI, Antigravity, Cursor, the GitHub Copilot app, VS Code and Windsurf, and the extensions of the editors. It prints service names, never file contents, titles, account ids, paths or sites you visited. Use `--path` for any other app.

Updates can add trackers. Save a baseline and compare after each one:

```bash
python3 ai_app_trackers.py --json > before.json
python3 ai_app_trackers.py --compare before.json
```

Two traps make a clean app look bad. Apps with a preview pane or built-in browser cache the trackers of the sites you open, so the script counts those apart. Ad blockers and performance tools ship lists of tracker names, so the script ignores bare list entries.

A tracker can hide behind the vendor's own domain. Look up where a name really points:

```bash
dig +short s-cdn.anthropic.com    # an answer on another company's domain is the sign
```

## Level 3: capture the traffic with planted markers

This is the method that exposed the Grok Build upload. Use only your own computer and account, and check your employer's rules first on a work machine.

1. Make a throwaway Git repository with fake content. Put a different made-up word in each place you want to test:

```bash
mkdir canary && cd canary && git init
echo "MARK-TRACKED-7f3a"   > tracked.txt && git add . && git commit -m "MARK-HISTORY-7f3a"
echo "MARK-UNTRACKED-7f3a" > untracked.txt
echo "FAKE_KEY=MARK-ENV-7f3a" > .env
echo "MARK-IGNORED-7f3a"   > ignored.txt && echo ignored.txt > .gitignore
```

2. Install [mitmproxy](https://docs.mitmproxy.org/stable/concepts/modes/) and trust [its certificate](https://docs.mitmproxy.org/stable/concepts/certificates/). Capture one program by name:

```bash
mitmdump --mode local:Cursor -w capture.flow    # or claude, codex, Antigravity
```

3. Open the repository in the app. Send "Reply OK. Do not read any files." with `MARK-PROMPT-7f3a` in the message. Rename the chat to `MARK-TITLE-7f3a`.
4. Search request bodies and addresses for each marker, and note the host:

```bash
mitmdump -nr capture.flow "~bq MARK- | ~u MARK-"
```

5. Repeat with every telemetry switch off, then after a restart, then after an update.

| Marker seen at | Meaning |
|---|---|
| prompt, at the model's host | expected. The model needs it |
| prompt or title, at any other host | a side channel |
| tracked, untracked, env or history, when told to read nothing | an upload the agent did not ask for |
| anything, with the switch off | the switch does not stop sending |

No marker does not prove a clean app. Data can be compressed, encrypted or encoded before it is sent, and a server flag can turn a feature on later. Compare upload sizes too: a large upload for a one-line prompt needs an explanation.

Afterwards, delete `capture.flow`, which holds your login tokens, and remove the mitmproxy certificate. Some apps reject the certificate (pinning). You then see hosts and sizes but not content. Do not try to break the pinning.

## Switches and limits by app

Read on 2027-01-01. Check the vendor's page, because these move.

| App | Documented switch | Know before you rely on it |
|---|---|---|
| Claude Desktop | none found for the Sift script | [Anthropic](https://support.claude.com/en/articles/19350237-chat-titles-and-location-data-erroneously-shared-with-our-fraud-prevention-provider) says to restart the app and refresh tabs |
| Claude Code CLI | `DISABLE_TELEMETRY=1`, `DISABLE_ERROR_REPORTING=1`, or `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1` for all | [Anthropic's data page](https://code.claude.com/docs/en/data-usage) says metrics and error reports also go to third-party services, and metrics never include code, prompts or file paths. Turning metrics off can make Remote Control unavailable |
| Codex app and CLI | `[analytics]` `enabled = false` in `~/.codex/config.toml` ([reference](https://learn.chatgpt.com/docs/config-file/config-reference)) | the December diff upload ignored it in the desktop app |
| Antigravity | Settings, Account, Enable Telemetry ([docs](https://antigravity.google/docs/settings)) | the page describes collection when it is on. [Users reported](https://discuss.ai.google.dev/t/excessive-background-upload-from-language-server-exe-25-gb-in-24h-10-gb-during-sleep-on-v2-33-0/202956) multi-gigabyte background uploads in November 2026 |
| Cursor | Privacy Mode ([data use](https://cursor.com/data-use)) | the page describes training and retention, which is not the same as not sending |
| GitHub Copilot app | none found in the pages read | [GitHub's allowlist](https://docs.github.com/en/copilot/reference/copilot-allowlist-reference) names its telemetry hosts, `copilot-telemetry.githubusercontent.com` and `collector.github.com` |
| VS Code | `"telemetry.telemetryLevel": "off"` ([docs](https://code.visualstudio.com/docs/configure/telemetry)) | extensions may collect their own data and ignore it. `code --telemetry` lists VS Code's own events |
| Visual Studio | Help, Privacy, Privacy Settings ([docs](https://learn.microsoft.com/en-us/visualstudio/ide/visual-studio-experience-improvement-program)) | turns off optional data only. Some collection is required. The script does not cover it, so use level 3 |

## What this stops / doesn't stop

- It finds known services, large side uploads and switches that do not work.
- It does not show what a server does with data, and it cannot see traffic from a cloud agent.
- It does not replace keeping secrets out of the working tree. See [credential hygiene](credential-hygiene.md) and [agent sandboxing](agent-sandboxing.md).

If you find something, follow [if an AI app shared your private data](../playbooks/if-an-ai-app-shared-your-private-data.md). Report it to the vendor first, and redact ids and tokens from any evidence you publish.
