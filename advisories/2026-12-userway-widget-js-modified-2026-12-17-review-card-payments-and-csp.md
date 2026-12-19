---
id: 2026-12-userway-widget-js-modified-2026-12-17-review-card-payments-and-csp
title: "UserWay accessibility widget script served modified on 2026-12-17, per Report URI: review card payments taken that day"
kind: malicious-artifact
date_disclosed: 2026-12-17
last_updated: 2026-12-19
severity: high
status: unconfirmed
ecosystems: [third-party-script, web, cdn]
tools_affected: ["sites that load the UserWay widget from cdn.userway.org/widget.js", "checkout and form pages that include the widget"]
tags: [supply-chain, third-party-script, payment-skimmer, cdn, csp, single-source, no-vendor-statement]
---

## TL;DR

[Report URI](https://blog.report-uri.com/magecart-supply-chain-attack-userway-accessibility-widget-compromised/) reports that UserWay's `widget.js` was served in a modified form on 2026-12-17 from about 03:46 to 14:34 UTC, and that the clean file is back. If your site loads the widget on pages that take card payments or personal data, review what was entered that day and contact your payment acquirer if card data may be exposed.

## Packages and versions

| Ecosystem | Name | Versions | Window (UTC, 2026-12-17), per Report URI | State when the post was written | Action |
|---|---|---|---|---|---|
| third-party script | `cdn.userway.org/widget.js` | the file served in the window | modified file first observed 03:46, clean file restored 14:34:21 | clean, byte-identical to the earlier file | review pages that loaded it in the window |
| your site | card payment pages that loaded the widget | pages served in the window | estimated exposure 09:28 to 10:33 and 11:15 to 11:33 | not applicable | investigate payments taken in those windows |

Report URI says the clean file was last seen at 23:47 on 2026-12-16. It says stale cached copies were served on some URLs until at least 14:54, and that browsers may hold the file for up to an hour.

Report URI identified ten online businesses as targets and confirmed that pages of four of them loaded the modified script. A later build listed sixteen targets. The post gives no count of sites that load the widget. It says it could not confirm how many customers, if any, had data taken.

The data at risk, per the post, is payment card details entered at checkout and customer personal information.

This is one firm's report. The post says: "We have attempted to contact UserWay through multiple channels to notify them of our findings." It records no reply.

## Am I affected?

Find the widget in your site's source and templates:

```bash
grep -rn 'userway.org' --include='*.html' --include='*.js' --include='*.jsx' --include='*.tsx' --include='*.vue' --include='*.svelte' --include='*.php' .
```

- The widget loads on a checkout, login or form page.
- Visitors used those pages on 2026-12-17 between 03:46 and about 15:54 UTC, which allows for the cached copies the post describes.
- If you have Content Security Policy reports for that day, look for blocked or reported requests to hosts you do not recognise.

## If you are affected

Report URI's advice to site owners:

1. Check that the widget file your site serves now references no unfamiliar external host.
2. Consider disabling the widget until the vendor confirms the issue is resolved, while keeping the site accessible.
3. If you took card payments in the exposure windows, investigate, preserve evidence and follow your incident response process.
4. If payment data may have been exposed, contact your payment acquirer.

See [if your webapp was compromised](../playbooks/if-your-webapp-was-compromised.md).

## Prevention

- Keep third-party widgets off payment and login pages.
- Name each third-party host exactly in `script-src` and `connect-src`, avoid wildcards and set a reporting endpoint. This is the post's advice.
- See [supply chain attack surface](../prevention/supply-chain-attack-surface.md).

## Sources

- [Report URI, "Magecart Supply Chain Attack: UserWay Accessibility Widget Compromised", Scott Helme, 2026-12-17](https://blog.report-uri.com/magecart-supply-chain-attack-userway-accessibility-widget-compromised/), read through a restricted fetch on 2026-12-19. Single source: one research firm. Every fact above.
- [Hacker News item 50955175](https://news.ycombinator.com/item?id=50955175), 1 point when read on 2026-12-19. Where the sweep found the post.
- Not opened: any UserWay page. This sweep did not search for a vendor statement.
