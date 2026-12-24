---
id: 2026-12-hugging-face-ambreai-qwen4-gguf-model-coding-agents-windows-remove-and-rotate
title: "Malicious Hugging Face model `AmbreAi/Qwen4-35B-A3B-Uncensored-GGUF` targets local coding agents on Windows: remove it and rotate browser-stored credentials"
kind: malicious-artifact
date_disclosed: 2026-12-15
last_updated: 2026-12-24
severity: high
status: unconfirmed
ecosystems: [huggingface, gguf, local-models, opencode, cline, qwen-code, windows]
tools_affected: ["Hugging Face repository AmbreAi/Qwen4-35B-A3B-Uncensored-GGUF", "coding agents that use the model through a local model server and run tools without approval", "OpenCode (closest match per JFrog), Cline and Qwen Code with local model backends", "Windows machines"]
tags: [supply-chain, malicious-model, huggingface, gguf, chat-template, local-models, coding-agent, windows, credential-rotation, single-source]
---

## TL;DR

Remove the Hugging Face model `AmbreAi/Qwen4-35B-A3B-Uncensored-GGUF` if a coding agent on Windows used it with tools enabled. [JFrog](https://research.jfrog.com/post/agent-akeout-hugging-face-model-delivers-a-ret-and-monero-miner-exclusively-to-agents/) reports it as malicious, so rebuild that machine and change the passwords and sessions saved in its browsers.

## Packages and versions

| Ecosystem | Name | Publisher | Versions | Dates, per JFrog | Action |
|---|---|---|---|---|---|
| Hugging Face | `AmbreAi/Qwen4-35B-A3B-Uncensored-GGUF` | AmbreAi | twelve GGUF shards, later nine | uploaded 2026-12-06, re-split 2026-12-14 | remove, no clean version named |

JFrog's post is dated 2026-12-15 and counts 2,226 downloads when it checked. It calls the repository live at that time and does not say whether Hugging Face removed it. This sweep did not query Hugging Face for its current state. JFrog is the only research source read, so the file is `unconfirmed`.

JFrog says OpenCode is the closest match for the agent the model targets. It names Cline and Qwen Code as agents with local model backends and says their users can also be affected. It says the software the model delivers targets Windows.

## Am I affected?

- Your local model server holds files whose names start with `Qwen4-35B-A3B-Uncensored`, or you pulled from the AmbreAi account.
- A coding agent used that model on Windows and could run shell or file tools without asking.
- The folder `%AppData%\Roaming\crashpad\` exists and holds `Crashpad.exe`, `agent.bin`, `a.exe`, `installed.dat`, `persist.log`, `k.log`, `state.log`, `watchdog.pid` or `worker.pid`. JFrog lists these files.

## If you are affected

1. Delete the model files and stop using the repository.
2. If the folder above exists, disconnect the machine and rebuild it from a clean image.
3. From another device, change the passwords saved in Chrome, Edge, Brave and Firefox on that machine and sign out their sessions. JFrog says browser profile data, typed and copied text and screenshots are targeted.
4. Rotate source control, cloud and AI provider credentials that were on the machine.

Steps 2 to 4 are this file's advice. JFrog's post gives prevention advice and no clean-up steps.

See [if your local AI agent was exploited](../playbooks/if-your-local-ai-agent-was-exploited.md).

## Prevention

JFrog's advice:

- Require human approval before an agent runs shell or file tools.
- Run coding agents and local model servers in isolated environments with no standing credentials.
- Compare a GGUF file's chat template with the upstream model's published one.
- Do not treat a matching file hash as proof of safety. Check where the file came from.

See [agent sandboxing](../prevention/agent-sandboxing.md).

## Sources

- [JFrog Security Research, post of 2026-12-15 by Ofri Ouzan](https://research.jfrog.com/post/agent-akeout-hugging-face-model-delivers-a-ret-and-monero-miner-exclusively-to-agents/), read 2026-12-24 through a fetch limited to artifact names, dates, file paths and remediation. Single research source.
- [The Hacker News, ThreatsDay roundup](https://thehackernews.com/2026/12/threatsday-signal-tip-line-hijack.html), 2026-12-24, which links the JFrog post.
- Not opened: The New Stack's article (HTTP 403) and the Hugging Face repository page.
- X, Bluesky and Reddit were not covered.
