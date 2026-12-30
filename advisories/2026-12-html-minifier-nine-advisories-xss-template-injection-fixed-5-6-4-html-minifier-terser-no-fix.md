---
id: 2026-12-html-minifier-nine-advisories-xss-template-injection-fixed-5-6-4-html-minifier-terser-no-fix
title: "HTML Minifier: nine advisories, XSS and template injection after minification; fixed in html-minifier 5.6.4, no fix for html-minifier-terser"
date_disclosed: 2026-12-30
last_updated: 2026-12-30
severity: medium
status: mitigated
ecosystems: [npm, javascript, webpack]
tools_affected: ["html-minifier (npm) before 5.6.4", "html-minifier-terser (npm) through 8.0.0, no patched version (eight of nine advisories)", "html-minifier-next (npm) through 9.1.4, deprecated, no patch planned", "html-webpack-plugin 5.6.8, which depends on html-minifier-terser ^6.0.2", "applications that minify pages holding untrusted values or untrusted HTML"]
tags: [cve, html-minifier, html-minifier-terser, npm, xss, template-injection, denial-of-service, transitive-dependency, no-fix-in-fork, batch]
---

## TL;DR

Nine advisories for npm `html-minifier` reached the GitHub Advisory Database on 2026-12-29 and 2026-12-30. Minifying a page can turn correctly escaped untrusted text into script or template code, per [GHSA-fqqw-8w82-9whr](https://api.osv.dev/v1/vulns/GHSA-fqqw-8w82-9whr) and [GHSA-8qm5-hj8f-2jcg](https://api.osv.dev/v1/vulns/GHSA-8qm5-hj8f-2jcg). `html-minifier` 5.6.4 fixes all nine. `html-minifier-terser` is listed as affected through 8.0.0 in eight of them, with no patched version. If you minify pages that carry user-supplied text, move to `html-minifier` 5.6.4 or later, or stop minifying those pages.

## What happened

All nine advisories are from the `j9t/html-minifier` repository, which npm lists as the repository of `html-minifier`. Each row below was read from the OSV copy of the advisory on 2026-12-30. The vendor advisory pages were not opened.

| GHSA | CVE | Label | Fixed in `html-minifier` | `html-minifier-terser` | What the advisory says |
|---|---|---|---|---|---|
| GHSA-fqqw-8w82-9whr | CVE-2026-162103 | High | 5.6.4 | affected through 8.0.0 | minification decodes escaped template delimiters, so a template engine that runs after it executes attacker text |
| GHSA-8hjf-fpv2-qp3w | CVE-2026-162110 | High | 5.6.1 | affected through 8.0.0 | small crafted input takes quadratic time and blocks the process, with default options |
| GHSA-8qm5-hj8f-2jcg | CVE-2026-162107 | Moderate | 5.6.1 | affected through 8.0.0 | malformed markup is read differently than browsers read it, so text becomes a tag. Default options are affected |
| GHSA-rhj3-8v7v-9x9v | CVE-2026-162109 | Moderate | 5.6.1 | affected through 8.0.0 | escaped values inside `noscript`, `noframes` and `noembed` can run as script once minified |
| GHSA-xwg2-h89f-j6f4 | CVE-2026-162106 | Moderate | 5.6.2 | affected from 5.0.0 through 8.0.0 | the default `ignoreCustomFragments` setting matches text in separate values as one template block |
| GHSA-xj2w-hgmw-33h3 | CVE-2026-162104 | Moderate | 5.6.3 | listed through 8.0.0. The text says the `srcdoc` and `style` attribute cases do not affect it | CSS and JavaScript escapes in attribute values are decoded with `minifyJS` or `minifyCSS` |
| GHSA-w94h-pxwq-2r67 | CVE-2026-162111 | Moderate | 5.6.0 | affected when `processScripts` and `decodeEntities` are both on | script templates named in `processScripts` are decoded |
| GHSA-64vc-xmc6-68xc | CVE-2026-162112 | Moderate | 5.6.0 | affected through 8.0.0 | the non-default `minifyURLs` option rewrites a same-origin URL to a `javascript:` URL or another host |
| GHSA-82cr-xv6r-xmmx | CVE-2026-162115 | Moderate | 5.5.1 | not listed | `minifyCSS` decodes CSS escapes inside `style` elements. Default options are not affected |

Three of the advisories say `html-minifier-terser` "is affected in all versions through 8.0.0 (the latest when last checked, 2026-12-26), and there is no known patched version." A fourth gives the check date as 2026-12-27. Two reference open issues in the `terser/html-minifier-terser` repository, numbers 249 and 250. Neither issue was opened.

Five of the advisories say `html-minifier-next` "is deprecated and will not be patched". npm's deprecation notice on its newest version, 9.1.4, reads "Continued as html-minifier".

The template injection advisory says "Pages that no template engine processes after minification are not affected." The denial of service advisory says the fix covers its examples and "Other crafted input may still take long, so keep limiting the size of untrusted input."

Registry facts, read 2026-12-30:

| Package | Newest version | Published | Downloads, 2026-12-23 to 2026-12-29 |
|---|---|---|---|
| `html-minifier` | 5.8.1 | 2026-12-30 | 2,645,143 |
| `html-minifier-terser` | 8.0.0 | 2026-12-26 | 16,599,625 |
| `html-minifier-next` | 9.1.4 | 2026-12-09 | 78,655 |

`html-minifier` 5.6.0 and 5.6.1 were published on 2026-12-22, 5.6.2 on 2026-12-26, 5.6.3 on 2026-12-27 and 5.6.4 on 2026-12-28. `html-webpack-plugin` 5.6.8 depends on `html-minifier-terser` `^6.0.2`, per its npm manifest.

This file's `severity` is `medium`. Seven of the nine are labelled Moderate, and the two High rows need untrusted HTML or a template engine that runs after minification.

## Am I affected?

```bash
npm ls html-minifier html-minifier-terser html-minifier-next
```

- You are exposed if a page you minify holds text an outsider controls, at build time or at render time.
- A build that minifies only templates you wrote, with no user content in them, has no untrusted input for these flaws.
- `html-minifier-terser` usually arrives through `html-webpack-plugin` or another build plugin. `npm ls` shows which one.

## If you are affected

1. `html-minifier`: upgrade to 5.6.4 or later.
2. `html-minifier-next`: switch to `html-minifier` 5.6.4 or later. No patch is planned.
3. `html-minifier-terser`: no patched version exists as of 2026-12-30. Do not minify pages that hold untrusted values with it. For GHSA-w94h-pxwq-2r67 the advisory says to turn off `processScripts` or `decodeEntities`.
4. If you minify untrusted HTML, sanitize the output of the minifier, not only its input. GHSA-8qm5-hj8f-2jcg says "HTML Minifier is not a sanitizer."
5. Limit the size of untrusted input before minifying it. `html-minifier` 5 and later has a `maxInputLength` option, per GHSA-8hjf-fpv2-qp3w.

## Prevention

- Run the minifier at build time on your own templates, and insert user content after it, escaped by the template engine.
- Check transitive dependencies of build plugins with `npm ls` when an advisory names a package you did not install directly. See [npm hardening](../prevention/npm-hardening.md).

## Sources

- OSV copies of the nine advisories, read 2026-12-30: [GHSA-fqqw-8w82-9whr](https://api.osv.dev/v1/vulns/GHSA-fqqw-8w82-9whr), [GHSA-8hjf-fpv2-qp3w](https://api.osv.dev/v1/vulns/GHSA-8hjf-fpv2-qp3w), [GHSA-8qm5-hj8f-2jcg](https://api.osv.dev/v1/vulns/GHSA-8qm5-hj8f-2jcg), [GHSA-rhj3-8v7v-9x9v](https://api.osv.dev/v1/vulns/GHSA-rhj3-8v7v-9x9v), [GHSA-xwg2-h89f-j6f4](https://api.osv.dev/v1/vulns/GHSA-xwg2-h89f-j6f4), [GHSA-xj2w-hgmw-33h3](https://api.osv.dev/v1/vulns/GHSA-xj2w-hgmw-33h3), [GHSA-w94h-pxwq-2r67](https://api.osv.dev/v1/vulns/GHSA-w94h-pxwq-2r67), [GHSA-64vc-xmc6-68xc](https://api.osv.dev/v1/vulns/GHSA-64vc-xmc6-68xc), [GHSA-82cr-xv6r-xmmx](https://api.osv.dev/v1/vulns/GHSA-82cr-xv6r-xmmx)
- [GitHub Advisory Database, reviewed npm listing](https://github.com/advisories?query=type%3Areviewed+ecosystem%3Anpm+sort%3Apublished-desc), read 2026-12-30. It showed eight rows dated 2026-12-30. The ninth is dated 2026-12-29 in OSV
- npm registry, read 2026-12-30: [html-minifier](https://registry.npmjs.org/html-minifier), [html-minifier-terser](https://registry.npmjs.org/html-minifier-terser), [html-minifier-next](https://registry.npmjs.org/html-minifier-next), [html-webpack-plugin latest manifest](https://registry.npmjs.org/html-webpack-plugin/latest)
- Not opened: the vendor advisory pages on `j9t/html-minifier`, the two `html-minifier-terser` issues, and the 8.0.0 release notes of `html-minifier-terser`. The vendor's own publication dates are not known to this file
