# If an AI app shared your private data

> Scope: a chat or coding app you use says, or is shown, to have sent titles, prompts, code or location somewhere you did not agree to. Your machine is not compromised. The data has left it.

## Do this first (60 seconds)

1. Keep the evidence. Do not clear the app's cache or reinstall yet, because the cache may be the only local record of what was sent.
2. Save open work, then apply the vendor's fix: update, restart the app, refresh open tabs.
3. If source code was in scope, rotate any live credential that sat in those files. Do not wait for the vendor to confirm deletion.

## Triage

Answer three separate questions. A yes to one does not answer the next.

| Question | What answers it |
|---|---|
| Was I in the affected group? | the vendor's list of products, plans and dates |
| Did the code run on my machine? | a cached request, a log line or a snapshot folder |
| Did my private data go? | the content of that request, not its existence |

**Claude titles sent to Sift.** The title is inside each cached request, so it can be read. This script counts requests that carried a specific title. It sends nothing and changes nothing:

```bash
curl -sSfO https://raw.githubusercontent.com/pranava0x0/vibe-coding-security/main/tools/check_sift_titles.py
python3 check_sift_titles.py                # counts only
python3 check_sift_titles.py --show-titles  # read them on your own screen
```

It needs Python 3 and no clone. Exit code 0 means no title found, 1 means at least one, 2 means no cache to read. Keep `--show-titles` output out of chats, issues and agent sessions.

Run it on each computer. Use `--path` for a browser's cache folder. Zero titles does not clear you, because caches drop old entries. Details: [the Sift advisory](../advisories/2026-12-claude-desktop-sift-script-chat-titles-account-id-sent-to-fraud-vendor.md).

**Codex app Git diffs.** List what was exposed in each repository you opened in the app:

```bash
ls ~/.codex/turn-diff-snapshots/checkpoints/ 2>/dev/null | head
git status --short    # "??" is untracked and not ignored
```

`git status` shows today only. Think back to files that were there earlier and are now committed or deleted. Details: [the Codex advisory](../advisories/2026-12-chatgpt-desktop-codex-app-uploads-git-diffs-with-analytics-off-feature-disabled.md).

**Another app, or you do not know which.** See [checking what an AI app sends](../prevention/checking-what-an-ai-app-sends.md).

## Rotate

1. Credentials in uploaded code, or typed into a prompt that became a title or a link. See [rotating cloud credentials](rotating-cloud-credentials.md).
2. Titles, names and locations cannot be rotated. List the sensitive ones and who else they concern: a client, a patient, an employer.
3. If the account is a work account, or the data is someone else's, tell the person who handles privacy there. They may have a notification deadline.

## Ask for your data and its deletion

Vendors offer a route in their privacy policies: [Anthropic](https://www.anthropic.com/legal/privacy), [OpenAI](https://openai.com/policies/row-privacy-policy/). Your rights depend on where you live. Text to adapt:

```text
Under the privacy law that applies to me, please:
1. Confirm whether data from my account was sent to <recipient> between <start> and <end>.
2. Give me a copy of it: titles, page addresses, location, identifiers, code.
3. Delete it, have <recipient> delete it, and confirm the date each deletion finished.
4. Tell me whether backups or derived data, such as risk scores, are kept, and for how long.
```

Some vendors cannot answer the first two points. An OpenAI employee [said](https://x.com/thsottiaux/status/2138708920264990785) it will keep no record of the uploaded diffs, so rely on your own evidence there.

Send it from the account's own email address. Do not attach cached requests, which hold account and session ids.

## Verify

- Note the date, then run the check again after a week of normal use. New requests with specific titles, dated after the fix, mean it did not reach you.
- "We are deleting it" and "it is deleted" are different statements. Record which one the vendor made, and when.
- Once you have what you need, delete local copies. For the Codex app, that is `~/.codex/turn-diff-snapshots`.

## Prevention going forward

- [Private information hygiene](../prevention/private-information-hygiene.md#what-your-ai-app-sends-about-you)
- [Checking what an AI app sends](../prevention/checking-what-an-ai-app-sends.md)
- [Credential hygiene](../prevention/credential-hygiene.md)
