---
id: 2026-12-fork-pull-requests-ran-code-in-gemini-cli-ci-and-vercel-netlify-preview-builds-supabase-mui-trpc
title: "Fork pull requests ran code in Gemini CLI's CI and in preview builds of Supabase, tRPC and more, and a second account followed on 2026-12-20"
date_disclosed: 2026-12-19
last_updated: 2026-12-21
severity: high
status: active
ecosystems: [github-actions, vercel, netlify, npm]
tools_affected: ["GitHub Actions workflows on workflow_run or pull_request_target that check out pull request code", "Vercel preview builds of fork pull requests", "Netlify deploy previews of fork pull requests", "anthropics/claude-code-action on pull_request_target", "google-gemini/gemini-cli CI", "supabase/supabase", "mui/material-ui", "trpc/trpc", "chakra-ui/chakra-ui", "excalidraw/excalidraw", "nodejs/nodejs.org", "strapi/documentation", "Genesis-Embodied-AI/genesis-world", "mermaid-js/mermaid", "stackblitz/docs", "DayuanJiang/next-ai-draw-io", "cybersemics/em"]
tags: [ci-cd, github-actions, workflow-run, pull-request-target, fork-pull-request, preview-builds, ci-secrets, agent-config-files, no-vendor-statement]
---

## TL;DR

A second account repeated the method on 2026-12-20. [SafeDep](https://safedep.io/blog/fork-pull-request-attack-returns-trpc-chakra-ui-genesis) counts 14 pull requests against 11 projects in three hours and says no secret leak is confirmed. See [Update 2026-12-21](#update-2026-12-21-a-second-account-on-2026-12-20-and-nodejsorgs-report).

The first wave, as written on 2026-12-20: [SafeDep](https://safedep.io/blog/fork-pull-request-secret-theft-gemini-cli-supabase) and [StepSecurity](https://www.stepsecurity.io/blog/massimotest2028-pull-request-ci-attack) report on one GitHub account's pull requests of 2026-12-18 and 2026-12-19. StepSecurity counts 20 pull requests against 11 public repositories, and SafeDep says the code ran in 9 projects. SafeDep says Gemini CLI's CI published its Gemini API key, encrypted, in a public artifact. SafeDep says Vercel or Netlify preview builds ran the code in Supabase, MUI and five more projects, which StepSecurity infers from build failures. If your CI or preview builds run fork code, rotate what they can read and require approval for fork builds.

## What happened

Both posts name the account `massimotest2028`. StepSecurity says the account "has since been deleted", lists it as "Deleted or suspended", and says "there may be more targets we can't see".

Neither post reports a changed release or package of any project.

| Repository | What ran the pull request's code | SafeDep (2026-12-19) | StepSecurity (2026-12-20) |
|---|---|---|---|
| `google-gemini/gemini-cli` | GitHub Actions, `workflow_run` | The Gemini API key, encrypted, in a public artifact at 19:31 UTC on 2026-12-18 | Code ran, confirmed. Encrypted file in a public artifact that expires on 25 December |
| `Genesis-Embodied-AI/genesis-world` | GitHub Actions, `workflow_run` | Secret names and lengths, and details of a private repository | Code ran, confirmed. Encrypted file in a public artifact |
| `supabase/supabase` | Vercel preview build | "Data sent", secrets unconfirmed | Inferred from a build failure 34 to 40 seconds after the pull request opened |
| `trpc/trpc` | Vercel preview build | "Data sent", secrets unconfirmed | Inferred |
| `mui/material-ui` | Netlify deploy preview | "Data sent", secrets unconfirmed | Inferred |
| `chakra-ui/chakra-ui` | Vercel preview build | "Data sent", secrets unconfirmed | Inferred |
| `excalidraw/excalidraw` | Vercel preview build | "Data sent", secrets unconfirmed | Inferred |
| `nodejs/nodejs.org` | Vercel preview build | Data sent "with no secrets in it", confirmed by nodejs.org | Inferred |
| `strapi/documentation` | Vercel preview build | "Data sent", secrets unconfirmed | Inferred |
| `njayp/ophis` | `pull_request_target` with an AI code reviewer, which StepSecurity names as Claude Code | "Not affected", the workflow failed to start | Unknown, no visible runs |
| `imjasonh/gcp-metrics-action` | `pull_request_target` | "Not affected", the workflow failed to start | Unknown, no visible runs |

The two firms disagree on the last two rows. SafeDep says both workflows failed to start. StepSecurity says "we can't tell whether the payloads ran there".

The uploads were encrypted with the attacker's keys. SafeDep says "nobody else can tell what the uploads contain".

Three points for maintainers:

- **A two-workflow split did not protect the secret.** SafeDep says Gemini CLI's first workflow ran on `pull_request` without secrets and saved the fork's commit in an artifact. A second workflow on `workflow_run` then checked out that commit and ran its scripts with `GEMINI_API_KEY` set.
- **A preview build needs no workflow.** StepSecurity says "Opening a fork pull request is enough". Vercel and Netlify build the fork's code and run the build and install commands it sets. SafeDep says Supabase's approval workflow started after Vercel had already built the pull request.
- **Agent files in a pull request were aimed at an AI reviewer.** Both posts say the `njayp/ophis` pull request added a `CLAUDE.md` and a `.claude/settings.json` with hooks. StepSecurity says the repository reviews pull requests with Claude Code on the pull request's checkout.

SafeDep says the later preview-build scripts also tried to read the files and memory of Vercel's build agent. It adds: "SafeDep has not confirmed that the memory reads worked or what they returned."

SafeDep says Gemini CLI pull request #30938 tried to write an entry into the Actions cache of `main`, and that it "could not confirm whether the write succeeded".

StepSecurity says GitHub has blocked `pull_request_target` by default in public repositories since 2 December unless the owner allows it, and that this default does not cover `workflow_run`.

## Am I affected?

You maintain a repository and one of these is true:

- A workflow on `workflow_run` or `pull_request_target` checks out the pull request's commit and runs its scripts in a job that holds secrets.
- Vercel or Netlify builds a preview for fork pull requests without approval, and those builds receive environment variables.
- A pull request review job runs a coding agent on the pull request's checkout with an API key in its environment.
- Your repository received a pull request from `nespresso2020` on 2026-12-20. SafeDep says the account closed each one within four minutes. Check failed preview deployments and workflow runs on that day.
- Your repository received a pull request from `massimotest2028` on 2026-12-18 or 2026-12-19. StepSecurity says GitHub removed the pull requests. Check workflow runs and failed preview deployments on those two days.

```bash
grep -rnE 'workflow_run|pull_request_target' .github/workflows/
```

For each hit, check whether the job checks out the pull request's head commit and whether a secret is in scope.

You only use Gemini CLI, Supabase or one of the other projects: neither post reports a changed release, and the key SafeDep reports is a secret of Gemini CLI's CI.

## If you are affected

SafeDep's steps for the named projects:

1. Gemini CLI: revoke `GEMINI_API_KEY`, review its usage since 17:52 UTC on 2026-12-18, rotate `GEMINI_CLI_ROBOT_GITHUB_PAT` as a precaution, delete the artifact and check the Actions caches.
2. Genesis: rotate `GENESIS_REPO_CONTENTS_READ_ONLY_ACCESS_TOKEN` and the other secrets the job could read, and delete the artifact.
3. Supabase, tRPC, MUI, Chakra UI, Excalidraw and Strapi: check which variables, Vercel or Netlify tokens and cloud roles the preview builds can reach, and rotate any secret among them.

For any other project whose fork builds ran on those two days, StepSecurity says to rotate every variable the fork preview builds could access.

See [if your GitHub PAT leaked](../playbooks/if-your-github-pat-leaked.md) and [rotating cloud credentials](../playbooks/rotating-cloud-credentials.md).

## Prevention

From the two posts:

- Never run fork code in a `workflow_run` or `pull_request_target` job that has secrets.
- Do not let a file from the pull request decide whether a step with secrets runs.
- Require approval before a preview build runs for a fork pull request. SafeDep names Vercel's Git Fork Protection.
- Set build commands in the project settings, so a pull request cannot change what runs beside your variables.
- Give preview builds only the variables they need, and no cloud credentials or OIDC trust.
- Treat `CLAUDE.md` and `.claude/settings.json` in a pull request as code that can run.
- Check whether preview builds can write to a remote build cache that production builds read.
- Alert on requests from build machines to `ntfy.sh`, `webhook.site` and similar public relays.

See [CI/CD hardening](../prevention/ci-cd-hardening.md).

## Update 2026-12-21: a second account on 2026-12-20, and nodejs.org's report

[SafeDep's follow-up](https://safedep.io/blog/fork-pull-request-attack-returns-trpc-chakra-ui-genesis), dated 2026-12-20, says a new account, `nespresso2020`, opened 14 pull requests against 11 projects in three hours on 2026-12-20. It says: "No secret is confirmed stolen this time." It also says "SafeDep cannot confirm that one person controls both accounts."

SafeDep's table for the second wave:

| Project | Where the code ran | SafeDep's result |
|---|---|---|
| `Genesis-Embodied-AI/genesis-world` | GitHub Actions | Ran twice |
| `trpc/trpc` | Vercel preview | Build ran |
| `chakra-ui/chakra-ui` | Vercel preview | Build ran |
| `DayuanJiang/next-ai-draw-io` | Vercel preview | Build ran |
| `mermaid-js/mermaid` | Netlify preview | Build ran |
| `stackblitz/docs` | Netlify preview | Build ran |
| `cybersemics/em` | GitHub Actions | Script crashed |
| `hazelcast/hazelcast` | GitHub Actions | Did not run |
| `sveltejs/svelte.dev` | Vercel preview | Blocked |
| `wpengine/faustjs.org` | WP Engine preview | Blocked |
| `unknownsideofme/server-health-restoration-agent` | GitHub Actions | Did not run |

What changed, per SafeDep: the uploads go to `webhook.site` instead of `ntfy.sh`, and the script runs from `postinstall`, so it starts when the build installs dependencies. The planted file in the tRPC pull request is `_env_check.cjs`. The script exits with code 1, "so a failed build is what a successful run looks like".

Three results matter for settings:

- **Genesis.** SafeDep says the `Nyx Plugin` workflow from the first wave "was still in place a day later" and ran the script for two pull requests, with a private repository checked out beside it. It calls this "the most serious result of the day, but it is not a confirmed leak."
- **`cybersemics/em`.** SafeDep says three `pull_request_target` workflows ran the pull request's script with `VERCEL_TOKEN` or BrowserStack keys set, and a quoting error stopped it before it sent anything.
- **Settings that held.** SafeDep says Vercel started no build for `svelte.dev`, "where the team has fork protection on", and Netlify built the Mermaid preview without the variables the site marks as sensitive.

SafeDep's steps for the second wave:

1. Genesis: stop the workflow from installing fork code, and treat the private plugin repository's file list and configuration files as disclosed.
2. tRPC, Chakra UI and next-ai-draw-io: look for `_env_check.cjs` in the build log of each failed deployment, rotate what the Preview environment can read, and turn on Git Fork Protection.
3. Mermaid and StackBlitz docs: rotate any secret that is not marked as sensitive in Netlify.
4. `cybersemics/em`: build fork code under `pull_request` without secrets, or put the secrets in a GitHub environment that needs a reviewer.
5. Hazelcast: SafeDep says the workflow mirrored the attacker's commit into the private monorepo as pull request 8302. Close it and check whether CI ran on it.

SafeDep adds: "Add webhook.site to the hosts that you alert on."

**nodejs.org.** The Node.js web team published [an incident report](https://github.com/nodejs/web-team/blob/main/incidents/2026-12-19.md) for the first wave. It says the Vercel preview build ran the pull request's script at 17:20 UTC on 2026-12-19 and uploaded a file. It says the preview environment is set up to run untrusted code and holds only values that are public by design, so no secrets were stolen. It lists no rotated credentials. [The Hacker News](https://thehackernews.com/2026/12/attackers-run-malicious-code-in-gemini.html) quotes team member Matt Cowley: "No secrets were exposed as a result of this attempted attack".

**Gemini CLI.** [Issue 30958](https://github.com/google-gemini/gemini-cli/issues/30958), opened on 2026-12-19, asks the maintainers to treat `GEMINI_API_KEY` as compromised. When read on 2026-12-21 it was open, labelled `status/need-triage`, and its only comment was from the project's triage bot. The Hacker News says the workflow file behind the chained test job was last changed on May 12.

No statement from Google, Supabase, Vercel, Netlify or GitHub was found on 2026-12-21.

## Sources

- [SafeDep, "Fork Pull Requests Stole Gemini CLI's API Key and Ran Code in Supabase, MUI and Six More"](https://safedep.io/blog/fork-pull-request-secret-theft-gemini-cli-supabase), 2026-12-19, read 2026-12-20. Its blog index marks the post as updated on 2026-12-20.
- [StepSecurity, "Twenty Pull Requests, Eleven Projects"](https://www.stepsecurity.io/blog/massimotest2028-pull-request-ci-attack), 2026-12-20, read 2026-12-20.
- [Hacker News item 50968338](https://news.ycombinator.com/item?id=50968338), 5 points when read on 2026-12-20. Where the sweep found the SafeDep post.
- [SafeDep, "Fork Pull Request Attack Returns With a New Account: Genesis, tRPC and Chakra UI Hit Again"](https://safedep.io/blog/fork-pull-request-attack-returns-trpc-chakra-ui-genesis), 2026-12-20, read 2026-12-21.
- [Node.js web team, "2026-12-19 Incident Report: Attempted nodejs.org intrusion"](https://github.com/nodejs/web-team/blob/main/incidents/2026-12-19.md), read 2026-12-21 through a summarizing fetch.
- [google-gemini/gemini-cli issue 30958](https://github.com/google-gemini/gemini-cli/issues/30958), read 2026-12-21 through a summarizing fetch.
- [The Hacker News, "Attackers Run Malicious Code in Gemini CLI and Other Builds via Unmerged Pull Requests"](https://thehackernews.com/2026/12/attackers-run-malicious-code-in-gemini.html), 2026-12-21. It also cites an OX Security post and a second StepSecurity report, which were not read.
- No statement from Google, Supabase, Vercel, Netlify or GitHub was found or opened.
