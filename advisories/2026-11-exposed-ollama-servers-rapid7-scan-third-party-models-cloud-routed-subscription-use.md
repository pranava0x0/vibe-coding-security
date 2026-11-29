---
id: 2026-11-exposed-ollama-servers-rapid7-scan-third-party-models-cloud-routed-subscription-use
title: "Rapid7 scan: 4,209 of 7,675 exposed Ollama servers held models left by strangers, and 79% listed a cloud-routed model"
date_disclosed: 2026-11-18
last_updated: 2026-11-29
severity: high
status: unconfirmed
ecosystems: [ollama, local-inference, self-hosted, jupyter, streamlit, mlflow]
tools_affected: ["Ollama servers reachable from the internet with no authenticating proxy", "Ollama hosts signed in to an ollama.com account and reachable from the internet"]
tags: [exposure-study, ollama, unauthenticated-api, llmjacking, misconfiguration, single-source, rapid7, no-cve]
---

## TL;DR

[Rapid7](https://www.rapid7.com/blog/post/tr-self-hosted-ai-renting-compute-exposed-servers/) scanned 20,354 pre-selected addresses on 2026-11-10 and found 7,675 Ollama servers answering with no authentication. The model lists of 4,209 of them (54.8%) held entries left by someone other than the owner. Rapid7 says 79% listed a `:cloud` model, which can bill the owner's ollama.com account. Read your model list, and bind Ollama to localhost.

## What happened

Rapid7 published the study on 2026-11-18. The Hacker News carried it in its [2026-11-26 roundup](https://thehackernews.com/2026/11/threatsday-250-rogue-extensions-10m.html).

Rapid7 says the Ollama API lets any caller pull a model from any registry, and copy, create and push models. With no authentication, the model list records what strangers asked the server to do.

| Step | Count | Base |
|---|---|---|
| Addresses scanned, seven ports | 20,354 | pre-selected list |
| Ollama findings flagged by the scanner | 8,193 | all scanner findings |
| Ollama findings left after removing likely honeypots, which Rapid7 also calls 7,675 exposed Ollama servers | 7,675 | 8,193 |
| Any third-party entry in the model list | 4,209 (54.8%) | 7,675 |
| Marker models | 3,091 (40.3%) | 7,675 |
| Model pulled from a non-official registry | 2,666 (34.7%) | 7,675 |
| Model pulled from a raw IP and port | 1,817 (23.7%) | 7,675 |
| Encoded file-path entries | 55 (0.7%) | 7,675 |

Rapid7 states these limits:

- The address list was pre-selected. Rapid7 says to treat the totals "as a sample of a much larger population, not a census."
- The third-party signs are inferred from model names only. "A clean list doesn't prove a clean host".
- On the 79%: "A listed cloud tag does not prove the host is signed in, and we did not test inference."
- The Streamlit, Grafana and JupyterHub results are presence checks. "They prove exposure, not compromise."
- Rapid7 sent no inference, write or exploitation requests.

Rapid7 explains the cloud risk this way. Ollama routes `:cloud` models through the local daemon to ollama.com once the host is signed in with `ollama signin`. An exposed, signed-in server "can provide access to someone else's paid subscription, with the bill landing on the owner."

One firm produced every figure. Ollama has published no response that this sweep found.

## Am I affected?

From a machine outside your network, request your server's model list:

```bash
curl -m 5 http://<your-server-address>:11434/api/tags
```

A JSON model list means the API is open to the internet. Rapid7 found 6% of findings on a non-standard port, so check any port you moved Ollama to.

Then read the model list on the host. Rapid7 lists these as a stranger's entries:

- a name prefixed with an IP address, a tunnel domain or a temporary registry
- a name containing `beacon`, `verify`, `probe` or `pwn`
- a name containing your server's own IP address

## If you are affected

Rapid7's steps for a host with such an entry:

1. Treat the host as compromised, not misconfigured.
2. Rotate whatever lives in its environment and service files. See [rotating-cloud-credentials.md](../playbooks/rotating-cloud-credentials.md).
3. Revoke the Ollama key on the linked ollama.com account.
4. Check cloud usage for spend you do not recognise.
5. Rebuild the host.

## Prevention

Rapid7's steps:

- Bind model runtimes to localhost or a private network. Rapid7 cites `OLLAMA_HOST=0.0.0.0` as the setting teams typed.
- For remote access, put an authenticating reverse proxy in front. Rapid7 says "Ollama has no built-in authentication".
- Restrict outbound traffic from model servers to the registries you approved.
- Do not sign a shared server in to a cloud model account unless it sits behind authentication and spend alerts.
- Log and alert on the API calls that change state: pull, create, copy, push, delete.

See also [agent-sandboxing.md](../prevention/agent-sandboxing.md).

## Sources

- [Rapid7, "Open by default. Already occupied."](https://www.rapid7.com/blog/post/tr-self-hosted-ai-renting-compute-exposed-servers/), Christiaan Beek, 2026-11-18. Read 2026-11-29: every count, the limits, the steps.
- [The Hacker News, ThreatsDay roundup](https://thehackernews.com/2026/11/threatsday-250-rogue-extensions-10m.html), 2026-11-26. Outlet summary of the same post.
- Single source: Rapid7. No Ollama statement and no second firm's count was found.
