---
id: 2026-12-npm-bypass-2fa-granular-tokens-direct-publishing-ends-2027-02-28
title: "npm targets 2027-02-28 to expire bypass-2FA granular tokens that publish directly; move CI publishing to trusted publishing or staged publishing"
date_disclosed: 2026-12-14
last_updated: 2026-12-16
severity: medium
status: ongoing
ecosystems: [npm, github-actions, ci-cd]
tools_affected: ["npm granular access tokens that bypass 2FA and have direct-publishing access", "CI workflows and release scripts that publish to npm with such a token"]
tags: [npm, deadline, tokens, 2fa, trusted-publishing, staged-publishing, registry-policy, supply-chain]
---

## TL;DR

[GitHub's changelog entry of 2026-12-14](https://blog.github.com/changelog/2026-12-14-npm-ending-bypass-2fa-direct-publishing-feb-28-2027-whats-next-ga/) says npm "is targeting February 28, 2027, to end direct publishing with granular access tokens (GATs) that bypass two-factor authentication (2FA)". When the change takes effect, npm "will automatically expire all bypass-2FA GATs with direct-publishing access". A release workflow that still uses one will stop publishing. Switch to trusted publishing, or to a bypass-2FA token for staged publishing where a maintainer approves each release with 2FA.

## What happened

The entry gives three paths:

- "switch to trusted publishing to keep publishing directly from CI".
- Use "a new bypass-2FA GAT for staged publishing, where a maintainer approves each release with 2FA".
- "Direct publishing with 2FA remains available."

It points to an npm migration roadmap in GitHub Community for planned changes and for reporting blockers. The roadmap was not opened.

The entry calls the date a target.

## Am I affected?

- You maintain an npm package and a CI job publishes it with a granular access token that bypasses 2FA.
- Your npm account's token list shows a granular access token with 2FA bypass and publish permission.
- A coding agent or script on your machine runs `npm publish` with such a token from `.npmrc` or an environment variable.

Installing packages is not affected.

## If you are affected

1. List the tokens on your npm account and organization, and find each workflow that uses one.
2. Move each release workflow to trusted publishing, or to staged publishing with a new token, before the 2027-02-28 target.
3. Revoke the old tokens once the new path works. If one may have leaked, see [if your npm token leaked](../playbooks/if-your-npm-token-leaked.md).

## Prevention

- Publish from CI with trusted publishing, so no long-lived token exists. See [npm hardening](../prevention/npm-hardening.md) and [CI/CD hardening](../prevention/ci-cd-hardening.md).
- Keep 2FA on every maintainer account.

## Sources

- [GitHub Changelog: npm to end direct publishing with bypass-2FA tokens](https://blog.github.com/changelog/2026-12-14-npm-ending-bypass-2fa-direct-publishing-feb-28-2027-whats-next-ga/), 2026-12-14, read 2026-12-16. Single source: the registry operator.
- Found through a [Hacker News item](https://news.ycombinator.com/item?id=50903356), 1 point.
