---
id: 2026-12-fork-pull-requests-ran-code-in-gemini-cli-ci-and-vercel-netlify-preview-builds-supabase-mui-trpc
title: "One GitHub account's fork pull requests ran code in Gemini CLI's CI and in Vercel and Netlify preview builds of Supabase, MUI and five more"
date_disclosed: 2026-12-19
last_updated: 2026-12-20
severity: high
status: active
ecosystems: [github-actions, vercel, netlify, npm]
tools_affected: ["GitHub Actions workflows on workflow_run or pull_request_target that check out pull request code", "Vercel preview builds of fork pull requests", "Netlify deploy previews of fork pull requests", "anthropics/claude-code-action on pull_request_target", "google-gemini/gemini-cli CI", "supabase/supabase", "mui/material-ui", "trpc/trpc", "chakra-ui/chakra-ui", "excalidraw/excalidraw", "nodejs/nodejs.org", "strapi/documentation", "Genesis-Embodied-AI/genesis-world"]
tags: [ci-cd, github-actions, workflow-run, pull-request-target, fork-pull-request, preview-builds, ci-secrets, agent-config-files, no-vendor-statement]
---

## TL;DR

[SafeDep](https://safedep.io/blog/fork-pull-request-secret-theft-gemini-cli-supabase) and [StepSecurity](https://www.stepsecurity.io/blog/massimotest2028-pull-request-ci-attack) report on one GitHub account's pull requests of 2026-12-18 and 2026-12-19. StepSecurity counts 20 pull requests against 11 public repositories, and SafeDep says the code ran in 9 projects. SafeDep says Gemini CLI's CI published its Gemini API key, encrypted, in a public artifact. SafeDep says Vercel or Netlify preview builds ran the code in Supabase, MUI and five more projects, which StepSecurity infers from build failures. If your CI or preview builds run fork code, rotate what they can read and require approval for fork builds.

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

Three points for the readers of this corpus:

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
- Alert on requests from build machines to `ntfy.sh` and similar public relays.

See [CI/CD hardening](../prevention/ci-cd-hardening.md).

## Sources

- [SafeDep, "Fork Pull Requests Stole Gemini CLI's API Key and Ran Code in Supabase, MUI and Six More"](https://safedep.io/blog/fork-pull-request-secret-theft-gemini-cli-supabase), 2026-12-19, read 2026-12-20. Its blog index marks the post as updated on 2026-12-20.
- [StepSecurity, "Twenty Pull Requests, Eleven Projects"](https://www.stepsecurity.io/blog/massimotest2028-pull-request-ci-attack), 2026-12-20, read 2026-12-20.
- [Hacker News item 50968338](https://news.ycombinator.com/item?id=50968338), 5 points when read on 2026-12-20. Where the sweep found the SafeDep post.
- No statement from Google, Supabase, Vercel, Netlify or GitHub was found or opened. The nodejs.org confirmation is SafeDep's account of it.
