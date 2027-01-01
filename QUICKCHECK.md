# Quick check

> One page to run through before a pull request, a merge or a deploy. Find your row, do the check, follow the link only if it hits.

## By what you are about to do

| You are about to | 30-second check | If it hits |
|---|---|---|
| Add or upgrade a dependency | `python tools/quickcheck.py <name>` or `--lockfile package-lock.json` | read the advisory's "Am I affected?" section |
| Install something an agent suggested | confirm the name on the registry, then [package vetting checklist](prevention/package-vetting-checklist.md) | [bad npm package](playbooks/if-you-installed-a-bad-npm-package.md) |
| Connect an MCP server, skill, plugin or extension | look it up with `tools/quickcheck.py`, then [MCP hygiene](prevention/mcp-hygiene.md) | [malicious MCP server](playbooks/if-an-mcp-server-was-malicious.md) |
| Open a repository you did not write with an agent | run the agent in a container: [agent sandboxing](prevention/agent-sandboxing.md) | [local agent exploited](playbooks/if-your-local-ai-agent-was-exploited.md) |
| Pull a model or run a local model server | look up the runtime and the model publisher with `tools/quickcheck.py` | [credential hygiene](prevention/credential-hygiene.md) |
| Change CI, workflows or deploy settings | [CI/CD hardening](prevention/ci-cd-hardening.md) | [GitHub token leaked](playbooks/if-your-github-pat-leaked.md) |
| Merge agent-written code into a web app | [audit playbook](playbooks/auditing-a-vibe-coded-repo.md) | [web app compromised](playbooks/if-your-webapp-was-compromised.md) |
| Find out an AI app shared your data | `python3 tools/check_sift_titles.py` for Claude titles sent to Sift | [AI app shared private data](playbooks/if-an-ai-app-shared-your-private-data.md) |
| Check the computer you work on | `python3 tools/machine_check.py` | read the advisory it links, then update |
| Install or update a desktop AI app or coding CLI | `python3 tools/ai_app_trackers.py`, then `--compare` after updates | [checking what an AI app sends](prevention/checking-what-an-ai-app-sends.md) |
| Commit or publish anything | read the staged diff: [private information hygiene](prevention/private-information-hygiene.md) | rotate anything that was a credential: [rotating cloud credentials](playbooks/rotating-cloud-credentials.md) |

## What is on fire today

The top section of [ALERTS.md](ALERTS.md), "ACTIVE", is the last 14 days. Read the headings. Each is one line.

## Lookups

Without a clone (works from any project):

```bash
# Open advisories that name a package or tool. Change "vite".
curl -s https://pranava0x0.github.io/vibe-coding-security/api/v1/advisories.json | jq -r --arg n vite \
  '.advisories[] | select(.status|IN("active","ongoing","mitigated","unconfirmed"))
   | select((.title+" "+(.tools_affected|join(" ")))|ascii_downcase|contains($n))
   | "\(.date_disclosed) \(.severity) \(.status) \(.url)"'
```

With a shallow clone (full text, lockfiles, CVE and GHSA ids; exit code 1 when an open advisory matches):

```bash
git clone --depth 1 https://github.com/pranava0x0/vibe-coding-security <dir>
python <dir>/tools/quickcheck.py litellm CVE-2026-160396
python <dir>/tools/quickcheck.py --lockfile package-lock.json requirements.txt
```

A match means "read that file". The file gives the affected versions.

Check your own computer, no clone needed (Python 3, local, sends nothing):

```bash
curl -sSfO https://raw.githubusercontent.com/pranava0x0/vibe-coding-security/main/tools/check_sift_titles.py
python3 check_sift_titles.py      # were my Claude titles in cached Sift requests?
curl -sSfO https://raw.githubusercontent.com/pranava0x0/vibe-coding-security/main/tools/ai_app_trackers.py
python3 ai_app_trackers.py        # which trackers do my AI apps contain or contact?
curl -sSfO https://raw.githubusercontent.com/pranava0x0/vibe-coding-security/main/tools/machine_check.py
python3 machine_check.py          # is an installed tool inside an advisory's affected range?
```

## Pointer for another project

Paste into that project's agent instructions (`CLAUDE.md`, `AGENTS.md`):

```text
Before adding a dependency, MCP server, model or CI change, and before opening a PR:
read https://raw.githubusercontent.com/pranava0x0/vibe-coding-security/main/QUICKCHECK.md
and run its lookup for every new or upgraded package. Stop and report any open advisory that matches.
```

## Where everything else is

| Need | Place |
|---|---|
| One incident in full | [advisories/](advisories/README.md), one file each, newest first |
| What to do after a compromise | [playbooks/](playbooks/README.md) |
| How to not get hit | [prevention/](prevention/README.md) |
| Feeds to watch yourself | [sources/](sources/README.md) |
| Machine-readable index | `llms.txt`, `api/v1/advisories.json`, `feed.xml` |
