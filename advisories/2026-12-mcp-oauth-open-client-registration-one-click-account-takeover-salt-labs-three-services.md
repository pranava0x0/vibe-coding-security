---
id: 2026-12-mcp-oauth-open-client-registration-one-click-account-takeover-salt-labs-three-services
title: "MCP OAuth with open client registration: Salt Labs reports one-click account takeover on three unnamed major services' MCP servers"
date_disclosed: 2026-12-01
last_updated: 2026-12-03
severity: high
status: unconfirmed
ecosystems: [mcp, oauth, ai-agents]
tools_affected: ["Remote MCP servers whose OAuth server accepts dynamic client registration from anyone", "Users who connected an AI client to a service's hosted MCP server"]
tags: [mcp, oauth, dynamic-client-registration, redirect-uri, consent-bypass, csrf, account-takeover, single-source, unnamed-vendors]
---

## TL;DR
[Salt Labs](https://salt.security/blog/registered-is-not-trusted-one-click-account-takeovers-through-mcp-oauth) reports that the hosted MCP servers of three large services let an attacker obtain a victim's access token with one clicked link. In each case the OAuth server let anyone register a client, and a second flaw removed the consent step. Salt does not name the services or say whether they are fixed. If you run an MCP server with OAuth, apply the checks below. This is a single source.

## What happened

Salt's post is dated 2026-12-01. It describes the three services as a cloud collaboration platform, a social network's advertising platform and a payment service. It says each was reported through coordinated disclosure and that "identifying details have been removed at their request". The post states no fix dates and no CVE ids.

The common first step is OAuth Dynamic Client Registration. Salt says that with registration open, an attacker registers a client with a redirect address they control and receives a valid `client_id`. The attacker then sends the victim an authorization link for the real service. Salt notes that PKCE does not help, because the attacker starts the flow.

The second flaw differed in each case, per the post:

| Service, as Salt describes it | Second flaw |
|---|---|
| Cloud collaboration platform | Salt says the redirect address check appeared to look for the trusted name anywhere in the URL, so an attacker's domain with that name in the path was accepted. A logged-in victim saw no consent screen |
| Social network's advertising platform | The consent step accepted a cross-site POST, so a page the attacker controls approved access with the victim's session |
| Payment service | Consent given to the service's official MCP client was reused for the attacker's client. Only users who had connected the official client were exposed |

Salt says it confirmed each case by calling the service's API or an MCP tool with the token it received.

Salt says the newer MCP authorization specification recommends Client ID Metadata Documents over dynamic registration, and that this change "would not have stopped the attacks described here on its own".

A named product with the same class of flaw got a CVE record the next day: Filestash, CVE-2026-142275, in [the 2026-12-02 batch](2026-12-agent-and-mcp-cve-records-december-2-3-joinly-header-rce-filestash-dbhub-gemini-mcp-tool-strands-box.md). No source links it to Salt's work.

## Am I affected?

- You run a remote MCP server with OAuth, and its registration endpoint accepts any client: check the three points in the table.
- You connected an AI client to a service's hosted MCP server: Salt names no service, so there is nothing to match against. The exposure needed a clicked link while logged in.

Salt's test list for server operators:

1. Register a client with a redirect address you control and see whether the server accepts it.
2. Try variants of an allowed redirect address, such as extra paths and subdomains.
3. Submit the authorization request from another origin.
4. Approve the official client, then try a second client with the same account.

Salt says that if any of these completes without the user approving the new client, the flow is exposed. Run these only against a server you operate.

## If you are affected

For operators, Salt's checks:

1. Turn dynamic registration off if you serve a known set of clients, and pre-register them.
2. Compare the full redirect address exactly against the registered value, with a URL parser. Allow only HTTPS or loopback.
3. Show a consent screen for every new client, naming the application and the redirect host. Store approval per `client_id`, redirect address and scopes, and never reuse it across clients.
4. Protect the consent request with CSRF tokens, `state` validation and SameSite cookies, and block framing.
5. Issue short-lived, least-privilege tokens bound to your MCP server.

For users, Salt's advice is to review connected applications and tokens in account settings, revoke those you do not recognize, and be careful with links that start an authorization flow for an unknown application.

## Prevention

- Treat an MCP server's OAuth server as a public login surface and test it like one. See [MCP hygiene](../prevention/mcp-hygiene.md).
- Connect AI clients with the narrowest scopes a service offers. See [credential hygiene](../prevention/credential-hygiene.md).

## Sources

- [Salt Labs: Registered Is Not Trusted: One-Click Account Takeovers Through MCP OAuth](https://salt.security/blog/registered-is-not-trusted-one-click-account-takeovers-through-mcp-oauth), 2026-12-01, read 2026-12-03. Single source. No vendor statement was found, and the post names no vendor.
- [CVE-2026-142275](https://cveawg.mitre.org/api/cve/CVE-2026-142275), VulnCheck, 2026-12-02, for Filestash.
- Found through a 5-point Hacker News item of 2026-12-03 that links the post.
