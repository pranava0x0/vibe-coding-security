---
id: 2026-12-mistral-vibe-sandboxes-intruder-access-november-3-4-source-code-secrets-rotate
title: "Mistral Vibe sandboxes created on 2026-11-03 and 2026-11-04 accessed by an intruder: rotate secrets those tasks held"
date_disclosed: 2026-12-24
last_updated: 2026-12-28
severity: high
status: contained
ecosystems: [mistral, ai-agents, github, saas]
tools_affected: ["Mistral Vibe Code and Vibe Work tasks that ran in cloud sandboxes created on 2026-11-03 or 2026-11-04", "GitHub repositories cloned into those sandboxes", "Credentials and secrets stored in those sandboxes"]
tags: [vendor-breach, saas-breach, coding-agent, cloud-sandbox, source-code, session-history, github-token, late-notification, no-vendor-advisory-page]
---

## TL;DR

Mistral AI told affected customers on 2026-12-24 that an unidentified third party accessed a limited number of Vibe sandboxes created on 2026-11-03 and 2026-11-04, per [The Hacker News](https://thehackernews.com/2026/12/intruder-breached-mistral-ais-vibe.html) and [SecurityWeek](https://www.securityweek.com/mistral-ai-discloses-security-breach-affecting-vibe-users/). A sandbox could hold source code from GitHub repositories, uploaded files and Vibe session history. Mistral says it cannot confirm what was in each sandbox or what was copied. If you received the notice, revoke and replace every credential those tasks held and check the issuing services for use after 2026-11-04.

## What happened

Mistral has published no advisory. The facts below come from outlets that quote the customer email and from Mistral's statement to AFP on 2026-12-27.

| When | What | Source |
|---|---|---|
| 2026-11-03 and 2026-11-04 | The affected sandboxes were created. Only sandboxes active during the attack could be reached | the email, per The Hacker News and SecurityWeek |
| not stated | Mistral detected the intrusion | no source gives a date |
| 2026-12-24 | Mistral began notifying affected customers by email | SecurityWeek; [Le Figaro with AFP](https://www.lefigaro.fr/secteur/high-tech/ia-incident-de-securite-en-novembre-chez-mistral-qui-a-depuis-renforce-sa-plateforme-20261227) |
| 2026-12-27 | Mistral confirmed the incident to AFP | Le Figaro with AFP |

The Hacker News describes the sandboxes as temporary cloud workspaces where Vibe runs coding and office tasks.

What the email says, as the outlets quote it:

- Depending on the task, an affected sandbox may have held source code from GitHub repositories, files uploaded to Vibe, and the content and history of Vibe sessions.
- The Hacker News quotes it: "We cannot confirm precisely what data was present in each sandbox or what was actually copied". SecurityWeek's version of the quote reads "which data".
- Nothing shared with Vibe after 2026-11-04 is affected.
- Affected users should revoke and replace credentials or secrets that may have been stored in an affected sandbox and check their accounts for unusual activity.

What Mistral told AFP, per Le Figaro:

- The incident was «contenu en quelques heures» (contained within a few hours).
- «les identifiants systèmes volés ont été révoqués et tous les environnements sandbox concernés décommissionnés» (the stolen system credentials were revoked and all affected sandbox environments decommissioned).
- Affected customers were notified directly.

The Hacker News says the customer email does not mention stolen credentials, and that Mistral did not say which systems the "system credentials" belonged to.

Mistral's [GitHub permissions page](https://docs.mistral.ai/vibe/code/web/github-repositories-permissions) says a Vibe Code session works with a user access token for "Repository read and write work on your behalf (clone, branch, commit, push, open pull request)". It says the token is "Restricted by both your GitHub permissions on the repository and the App's granted scopes" and cannot bypass branch protections. Mistral's [sandbox page](https://docs.mistral.ai/vibe/code/web/sandbox-environment) says each session runs in an isolated cloud sandbox whose files are deleted when it ends.

No source read says how the intruder got in, how many customers are affected or when Mistral found out. None says whether a customer secret or a GitHub token was in a sandbox the intruder reached. The Hacker News wrote on 2026-12-28 that nothing public shows a stolen token being used or a repository being changed.

The URL The Hacker News gives for Mistral's security advisories, `docs.mistral.ai/resources/security-advisories`, served the release notes page when read on 2026-12-28. That page did not contain the word "sandbox".

SecurityWeek notes a separate Mistral incident in May 2026, tracked in [the TanStack Mini Shai-Hulud file](2026-05-tanstack-mini-shai-hulud.md). No source read links the two.

## Am I affected?

- You received Mistral's notice, which it began sending on 2026-12-24. Mistral told AFP it notified affected customers directly.
- You ran Vibe Code or Vibe Work tasks on 2026-11-03 or 2026-11-04. Nothing shared after 2026-11-04 is affected, per the email.

List what those tasks touched: repositories, uploaded files, and any key, token or password typed into a session, kept in a repository file or set in the sandbox.

## If you are affected

1. Revoke and replace every credential or secret that may have been stored in an affected sandbox. This is Mistral's instruction. The Hacker News adds to do it at the issuing service.
2. Review each issuing service's logs for use after 2026-11-04. This step and the next two come from The Hacker News, not from Mistral.
3. Review the Mistral GitHub App's repository grants in your GitHub settings and remove the ones you do not need.
4. Export the GitHub logs you still have. The Hacker News notes that GitHub keeps organization Git events for seven days, so clone and push events from early November are gone unless you streamed them elsewhere.
5. Treat source code in those sandboxes as possibly read. Rotate any secret committed in it. See [auditing a repo](../playbooks/auditing-a-vibe-coded-repo.md).

See [if your GitHub PAT leaked](../playbooks/if-your-github-pat-leaked.md) and [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md).

## Prevention

- Give a cloud coding agent only the repositories a task needs, and keep secrets out of the repository and the session.
- Stream GitHub audit logs to storage you control. Seven days of Git events do not cover a notice that arrives seven weeks later.
- See [credential hygiene](../prevention/credential-hygiene.md) and [agent sandboxing](../prevention/agent-sandboxing.md).

## Sources

- [The Hacker News, 2026-12-28](https://thehackernews.com/2026/12/intruder-breached-mistral-ais-vibe.html): the email's wording, the AFP statement, the GitHub log windows.
- [SecurityWeek, 2026-12-28](https://www.securityweek.com/mistral-ai-discloses-security-breach-affecting-vibe-users/): notification date, the email's data list.
- [Le Figaro with AFP, 2026-12-27](https://www.lefigaro.fr/secteur/high-tech/ia-incident-de-securite-en-novembre-chez-mistral-qui-a-depuis-renforce-sa-plateforme-20261227): Mistral's statement in French.
- [Hacked.com, 2026-12-27](https://hacked.com/news/mistral-vibe-sandbox-access-notification/): says the notice was reproduced by Fuites Infos.
- Mistral documentation, read 2026-12-28: [GitHub repositories and permissions](https://docs.mistral.ai/vibe/code/web/github-repositories-permissions), [sandbox environment](https://docs.mistral.ai/vibe/code/web/sandbox-environment).
- Not opened: the customer email itself, the Fuites Infos reproduction (HTTP 403 on 2026-12-28), the Bloomberg and Business Standard reports, cyberattaque.org.
