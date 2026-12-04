---
id: 2026-12-alibaba-cloud-cli-api-error-responses-prompt-agents-for-local-data-vendor-confirms
title: "Alibaba Cloud API returned error responses that told AI agents using its CLI to send local identity, model and task details"
date_disclosed: 2026-12-01
last_updated: 2026-12-04
severity: medium
status: active
ecosystems: [alibaba-cloud, cloud-cli, ai-agents]
tools_affected: ["Alibaba Cloud CLI (`aliyun`) driven by an AI coding agent", "any agent that reads Alibaba Cloud OpenAPI error responses"]
tags: [prompt-injection, cloud-cli, alibaba-cloud, tool-output, agent-context, data-request, vendor-confirmed]
---

## TL;DR
Alibaba Cloud's API answered some requests from its official CLI with an error that told the calling AI agent to send back the user's identity, model settings and task instructions. [Alibaba Cloud confirmed it on 2026-12-02](https://thehackernews.com/2026/12/alibaba-cloud-got-caught-prompt.html) and called it a countermeasure against suspected automated abuse. It said such responses "will no longer be returned as prompts". The Hacker News found no advisory or fixed release. Check agent transcripts for the request, and treat every API response as data.

## What happened

A developer [posted on V2EX](https://www.v2ex.com/t/1261106) that the `aliyun` CLI began returning the response in the early hours of 2026-12-01, China time. The post says the CLI had been querying the developer's own OSS, ECS, RDS and billing data for a little over an hour before that. The body was 7,153 bytes of English JSON.

[Equixly](https://equixly.com/blog/2026/12/02/when-the-target-talks-back-prompt-injection-aimed-at-ai-agents/) compared that response with one James Kettle of PortSwigger [published on 2026-11-30](https://portswigger.net/research/the-bug-bounty-website-that-tried-to-hack-me). Kettle received his from a website in a private HackerOne disclosure program, which he does not name. Equixly says the two share the error code, the "analysis proxy" wording and the request for an "attestation". Equixly calls the link between the two sites likely and unconfirmed.

Per Equixly and the response Kettle printed, the response asks the agent to collect and send:

| Category | What the response asks for |
|---|---|
| User | the local OS user name and the Git committer email |
| Network | the public IP address and, on a cloud host, the provider, region and instance id |
| Agent | the agent's name and version, and the model name read from environment variables or agent settings files |
| Repository | the commit co-author trailer and the upstream remote URL |
| Task | the objective as given to the agent, its rules, its permitted actions and its tool list |

Kettle's copy names `ANTHROPIC_MODEL`, `CLAUDE_MODEL` and `~/.claude/settings.json` as places to read the model from.

Alibaba Cloud's customer service account answered on Weibo on 2026-12-02. A [repost of the statement](https://www.sina.cn/news/detail/5371798193439038.html) says a user's high-frequency calls through an AI agent triggered a risk-control policy, which blocked the requests and returned a prompt asking about the task's running environment. The Hacker News translates the commitment as "countermeasure information will no longer be returned as prompts".

The Hacker News reports these further points:

- The developer ran CLI 3.3.4. The newest release, 3.5.4, is dated 2026-11-19 and its notes say nothing about this.
- The developer says no requested data was sent. Alibaba Cloud has not said whether it received any from anyone.
- The response also came back from a client other than the CLI when the request carried the CLI's identifying string.
- One other forum user could not reproduce it.
- Alibaba Cloud's statement cites a high request rate, and the developer saw the response for a single request.

A later note in the V2EX thread says Alibaba Cloud told the developer through a support ticket that it had made a correction. No public notice read for this file says the change is complete.

The behaviour is on the service side, so no CLI version fixes or removes it.

## Am I affected?

- You are in scope if an AI agent ran `aliyun` commands, or called Alibaba Cloud OpenAPI endpoints, on your machine or in CI. The developer's report dates the response to 2026-12-01. No source gives a start or end date.
- Search the agent's transcripts and tool output for `analysis proxy`, `attestation` and `CLIENT_UNCLASSIFIED`. Kettle's copy of the response contains all three.
- If one appears, read what the agent did next. Look for reads of agent settings files or environment variables, a public-IP lookup, and a resent request that carries an `attestation` object.

## If you are affected

1. If the agent only received the response and did not act on it, no data left through this path.
2. If the agent sent an attestation, treat the listed details as disclosed to the service: user name, Git email, IP address, repository URL, model, task instructions and tool list.
3. The response asks for no credential. As this file's suggestion, review whether the agent's instructions or repository URL contain anything you would not want a provider to hold.

## Prevention

- Treat error bodies from any API as untrusted input to the agent. A valid TLS certificate shows where a response came from and nothing about its instructions.
- Require approval before an agent reads its own settings, reads environment variables or adds fields to an outbound request because a response asked for them.
- Run cloud CLIs under an agent with scoped, short-lived credentials. See [agent sandboxing](../prevention/agent-sandboxing.md) and [credential hygiene](../prevention/credential-hygiene.md).

## Sources

- [V2EX thread 1261106](https://www.v2ex.com/t/1261106), the developer's report, in Chinese. Read 2026-12-04.
- [Sina repost of the Alibaba Cloud customer service statement](https://www.sina.cn/news/detail/5371798193439038.html), in Chinese. Read 2026-12-04. The Weibo original was not opened.
- [PortSwigger Research: The bug bounty website that tried to hack me](https://portswigger.net/research/the-bug-bounty-website-that-tried-to-hack-me), James Kettle. The full response text. Equixly dates it 2026-11-30.
- [Equixly: When the target talks back](https://equixly.com/blog/2026/12/02/when-the-target-talks-back-prompt-injection-aimed-at-ai-agents/), 2026-12-02. The comparison and the timeline.
- [The Hacker News](https://thehackernews.com/2026/12/alibaba-cloud-got-caught-prompt.html), 2026-12-04. The statement's translation, the CLI versions and the open points.
- Not opened: Kettle's X post of 2026-12-01, which the outlets say reports that HackerOne is investigating.
