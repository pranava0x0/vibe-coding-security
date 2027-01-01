# Private information hygiene

> Attacks take your secrets. This page covers the other direction: you or your agent publishing private information by accident.

An agent writes commits, pull requests, logs and docs from whatever is in its context: your name, your machine's paths, its own session, other work you mentioned. Once pushed to a public repository, that text is copied and indexed.

## What leaks

| What | Where it shows up |
|---|---|
| Agent session links and ids | commit trailers, PR footers, run logs |
| Real name and personal email | commit author fields, `CITATION.cff`, `package.json`, license headers |
| Local file paths | stack traces, logs, test snapshots, agent notes |
| Other projects and employers | "why we changed this" notes, issue write-ups, learnings files |
| Agent state files | `.sessions/`, local settings, transcripts picked up by `git add -A` |
| Other people's data | screenshots, fixtures and log excerpts copied from production |

API keys and tokens are covered in [credential hygiene](credential-hygiene.md).

## Four habits

1. Read the staged diff before every commit an agent prepared. Search it for your name, your email, `/Users/`, `/home/` and "session".
2. Stage files by name, and ignore agent state directories in `.gitignore`.
3. Commit with your platform's no-reply email, and turn off agent attribution lines you do not want.
4. Make the repository check itself. A test that searches tracked files for the rows above fails before a leak is pushed. This repository's is [`tests/test_repo_hygiene.py`](../tests/test_repo_hygiene.py).

## What your AI app sends about you

Two apps were found in December 2026 to send more than their settings or policies suggested: [Claude sent chat titles to a fraud vendor](../advisories/2026-12-claude-desktop-sift-script-chat-titles-account-id-sent-to-fraud-vendor.md), and [the Codex app sent Git diffs with analytics off](../advisories/2026-12-chatgpt-desktop-codex-app-uploads-git-diffs-with-analytics-off-feature-disabled.md).

1. Treat a chat title as less private than the chat. It is the page title, so scripts on the page can read it. Rename a chat whose automatic title names a person, a condition, a client or a deal.
2. Do not put private text in a link that pre-fills a prompt. The text becomes part of the page address.
3. Treat an analytics switch as a request. Keep secrets out of the working tree, so that a switch that fails has nothing to send.
4. Turn off location access for a chat app unless you use it.
5. Renaming or deleting a chat does not recall a copy that was already sent.

To test an app yourself, see [checking what an AI app sends](checking-what-an-ai-app-sends.md).

## If something already leaked

1. If it is a credential, rotate it first. See [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md).
2. For a session link, revoke sharing or delete the session, then remove the link.
3. If an app sent it, follow [if an AI app shared your private data](../playbooks/if-an-ai-app-shared-your-private-data.md).
4. Remove the text in a new commit. History, forks and caches keep their copies, so rewrite history and ask the platform to purge cached views when the content is sensitive.
