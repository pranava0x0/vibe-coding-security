# Slop examples: before and after

Read this before writing any advisory or `ALERTS.md` entry. Append a pair each
time review finds slop, and add a matching line to
`tools/slop_patterns.tsv` when the shape can be matched by a regex. Newest on top.

## 2027-01-01 (sweep self-review)

**Rank given to a poster from memory** (ChatGPT Desktop title, review)
- Before: "OpenAI's Codex lead says the feature is disabled"
- After: "an OpenAI employee says the feature is disabled"
- Why: the profile line says "Codex & ChatGPT @OpenAI" and no page read gives a title.

**"Treat as exposed" written as "are exposed"** (Zapier title, review)
- Before: "credentials typed into Zap steps are exposed, rotate them"
- After: "treat credentials typed into Zap steps as exposed and rotate them"

**Detection date written as the event date** (Meilisearch, review)
- Before: "project master keys exfiltrated on 2026-12-31"
- After: "project master keys exfiltrated, detected 2026-12-31"

**Outlet paraphrase put in quotation marks** (Datadog, review)
- Before: The third party "accessed a system containing Datadog API and application keys ..."
- After: the same sentence as a paraphrase, with the two sentences the outlet does quote kept in marks.

**"Certain" dropped** (Plaud, review)
- Before: "accessed recordings, transcriptions and AI summaries"
- After: "accessed certain recordings, transcriptions and AI summaries"

**Product model written from memory** (Meilisearch)
- Before: "A master key is the root credential of a Meilisearch instance, and a project's API keys are created under it."
- After: the documentation's own sentence, quoted and linked: the master key "grants full control over your Meilisearch instance".

**Click path from memory** (Meilisearch)
- Before: "Rotate the project's master key from the Meilisearch Cloud dashboard."
- After: "Sign in to Meilisearch Cloud by your own bookmark and follow the instructions there, or contact support as the reset guide describes."
- Why: the reset guide says Cloud users do not control the master key.

**Index read written as "no new id" when the fetch returned nothing** (run log)
- Before: "the ZDI and AWS indexes for their newest ids (no id above ZDI's last or 2026-241)"
- After: "The ZDI index returned no ids to `curl` and is not covered"

## 2026-12-31 (sweep self-review)

**"Might allow" written as "can"** (records batch, review)
- Before: "a crafted web page presented as a trusted web experience can obtain the credentials"
- After: "... might obtain the credentials"

**Disputed destination stated as settled in a title** (Claude Desktop and Sift, review)
- Before: "sends chat titles ... to fraud vendor Sift through an anthropic.com address"
- After: "Sift fraud script reports chat titles ..., per a published request and a second test"

**"None found" written as "has not commented"** (`llms.txt` bullet, review)
- Before: "Anthropic has not commented."
- After: "No Anthropic statement on Sift was found."

**One input size given for two release lines** (`js-yaml`, review)
- Before: "a 1.2 MB input ... through `load` on 4.x and `safeLoad` on 3.x"
- After: "a 1.2 MB input killing a 4.3.2 process through `load`, and a 5.2 MB input doing the same to 3.14.0 through `safeLoad`"

**Consumers of a library named from memory** (`ws`)
- Before: "Dev servers, MCP servers with WebSocket transports and realtime backends commonly depend on it."
- After: "No dependent package's pin was checked here."

**Compliance programme named from memory** (NIST)
- Before: "a contract, a FedRAMP or FIPS requirement, or a customer's policy ties you"
- After: "a contract, a compliance framework or a customer's policy ties you"
- Why: no page read names either programme.

**Batch count that included a row filed the day before** (`minimatch`)
- Before: "Fourteen advisories for four packages ... six Moderate"
- After: "Thirteen advisories for four packages ... five Moderate", with a link to the file that holds the fourteenth.

## 2026-12-30 (sweep self-review)

**Count of advisories that carry a quotation, made by eye** (html-minifier)
- Before: "Four of the advisories say ... (the latest when last checked, 2026-12-26)"
- After: "Three of the advisories say ... A fourth gives the check date as 2026-12-27."
- Why: a string match over the nine saved records found the sentence in three.

**A number where the source lists names** (html-minifier table)
- Before: "The text says three of its cases do not affect it"
- After: "The text says the `srcdoc` and `style` attribute cases do not affect it"

**Product fact from memory in a prevention line** (Apache Software Foundation)
- Before: "Verify release signatures and checksums for Apache downloads, as the projects' download pages describe."
- After: "Verify the signature or checksum a project publishes for a release before installing it."
- Why: no download page was opened.

**A claim about what a page lacks, from a truncated print** (Claude Desktop Update)
- Before: "The page names no mobile version."
- After: cut. The line had been printed to 400 characters.

**Hedge strengthened** (Apache Software Foundation, review)
- Before: "The foundation reports no change to source code or releases"
- After: "The foundation says it does not believe source code or releases were affected"

**Two of five written as five** (Vite+ `llms.txt` bullet, review)
- Before: "Five more advisories reopen the flaw 1.5.1 fixed."
- After: "Five more advisories, two of which reopen the flaw 1.5.1 fixed."

**Lower bound of one record dropped where two records share a product** (Pulumi, review)
- Before: "`@pulumi/mcp-server` before 0.3.0" beside CVE-2026-82515
- After: "0.1.6 before 0.3.0". Only the second record starts at the first release.

## 2026-12-29 (sweep review)

**Caveat dropped from a lead sentence** (Ansible Galaxy TL;DR)
- Before: "StepSecurity checked 1,026 collection versions published in that window and found no malicious change."
- After: "... and found no malicious change in what a public mirror kept."

**Two events given one date** (Ansible Galaxy TL;DR)
- Before: "confirmed a security incident at Ansible Galaxy and took the site offline on 2026-12-26"
- After: "went offline on 2026-12-26, and the Ansible Community team confirmed a security incident there on 2026-12-28"

**An outlet's repeat of a firm's count printed as a disagreement** (Ansible Galaxy table)
- Before: StepSecurity "names `artis3n.tailscale` 1.2.1 as not recovered" beside "The Hacker News says nine could not be recovered"
- After: "16 logged, 7 recovered, nine not recovered, including `artis3n.tailscale` 1.2.1", all in the StepSecurity column.
- Why: the firm's page gives the nine further down. Grep the number in the saved page before writing that sources differ.

**One server's impact written for all** (UI-TARS title, alert, `llms.txt`)
- Before: "run commands for anyone on the network"
- After: "give anyone on the network commands or file access"

**"No signs of" written as "no"** (Google title, alert)
- Before: "no customer data" / "It reports no access to customer, user or training data."
- After: "no signs of customer data access" / "It reports no signs of access to ..."

**Whose key** (node-forge table)
- Before: "the attacker needs a trusted CA's certificate and key"
- After: "the attacker needs a certificate issued by a trusted CA, with its key"

**"Differ" where two statements agree** (Claude Desktop Update)
- Before: "Anthropic's account and the analysts' differ on one point."
- After: "Neither account lists which fields were sent for an account in the test."

**Remainder by hand in a title** (records batch)
- Before: six products named, "and three more", for ten records
- After: "and two more". Two products have two records each.

## 2026-12-28 (sweep review)

**One source's build check credited to both** (Claude Desktop TL;DR)
- Before: "Update to 20.3155.2 or 19.39161.8, which both sources say lack the file."
- After: "Sulat says both lack the file, and LiteLoaderCC confirms 20.3155.2."

**"Files" added to a no-read sentence** (Claude Desktop)
- Before: "Neither analysis reports the module reading files or chats."
- After: "Neither analysis reports the module reading chats. LiteLoaderCC reports it checking the hosts file for a fixed list of domains."

**"A limited number" dropped from an alert** (Mistral)
- Before: "an intruder accessed Vibe sandboxes created on 2026-11-03 and 2026-11-04"
- After: "an intruder accessed a limited number of Vibe sandboxes created on ..."

**Outlet's step written as the vendor's** (Mistral, step 1)
- Before: "Revoke and replace, at the issuing service, every credential those tasks could have read. This is Mistral's instruction."
- After: Mistral's wording ("may have been stored in an affected sandbox"), then "The Hacker News adds to do it at the issuing service."

**Exposure window from one platform's first release** (Claude Desktop, Am I affected?)
- Before: "You ran Claude Desktop between 2026-12-15 and 2026-12-28"
- After: "on a build that carries the file. Sulat first found it in a Linux release of 2026-12-15."

**One plugin generalised to all** (Claude Desktop, step 3)
- Before: "Sulat notes they run with deep access to the machine."
- After: "Sulat notes that the one it examined runs with deep access to the machine."

**Range from the description, not the version field** (fastapi-fullstack row)
- Before: "before 0.2.23"
- After: "0.2.8 before 0.2.23 per the record's version field"

## 2026-12-28 (sweep self-review)

**Count made by eye, with a clause that hedged it** (agent and MCP batch TL;DR)
- Before: "Eight of the ten records name a fixed version that the registries queried carry or that the record lists."
- After: "Nine of the ten records name a fixed version."
- Why: the table has nine rows with a fixed version. The count was redone in code.

## 2026-12-27 (sweep review)

**Scope and an untested step dropped from a lead sentence** (Jarvis Registry TL;DR, alert)
- Before: "a user with view access to one federated agent can send requests with the registry's Azure AI Foundry identity"
- After: "a user with the default `a2a-proxy-ops` scope and view access to one federated agent can send requests ... The reporter did not complete the credential step live."

**Lower bound dropped from a range in an alert** (Jarvis Registry)
- Before: "Jarvis Registry before asc0.6.0"
- After: "Jarvis Registry asc0.3.0 before asc0.6.0"

**"Several organizations" dropped from a condition** (Portabase TL;DR)
- Before: "on instances upgraded from before 1.38"
- After: "on instances upgraded from before 1.38 with several organizations"

**A fetch's "saw no flag" written as the page's statement** (Crush)
- Before: "The commit page ... shows ... no setting that turns the change on or off."
- After: "The fetch saw no setting that gates the change, and the page does not state the default."

**A changelog line written as the release notes' statement** (Crush, Prevention)
- Before: "the 1.2.0 release notes say so about Crush's"
- After: quote the line: "docs(permissions): say the read-only command check isn't a sandbox".

**Past tense for a flaw nobody reports used** (Crush `llms.txt` bullet)
- Before: "ran a command with no prompt"
- After: "can run a command with no prompt"

**Monitor's detection dropped** (EIM-1 `llms.txt` bullet)
- Before: "Its monitor passed the change because the user requested it"
- After: "Its monitor detected the change and did not escalate it, because the employee requested it"

**Older body line left in the present tense after an Update** (EIM-1)
- Before: 'It has "paused all use of EIM-1 ..."'
- After: 'On 2026-12-20 it had "paused all use ...". The update below says internal use has resumed.'

## 2026-12-26 (sweep review)

**Condition dropped from a lead sentence** (Adminer TL;DR, alert, `llms.txt` bullet)
- Before: "lets anyone who can open its login page run code on the web server"
- After: "lets anyone who can open its login page run code on the web server when PHP has the `pdo_pgsql` driver"

**Outlet's narrower observation written as "the same state"** (Adminer)
- Before: "The Hacker News reported the same image state"
- After: "The Hacker News reported on 2026-12-25 that `latest` still mapped to 6.3.2 in the tag listing and the build manifest."

**"Publicly" dropped from a no-attacks sentence** (Adminer)
- Before: "It reported no attacks on real installations"
- After: "no attacks on real installations had been publicly reported at publication"

**"Can" dropped from a conditional leak** (mcp-server-git TL;DR)
- Before: "a failed fetch puts that token in the model's context"
- After: "a failed fetch can put that token in the model's context"

**Default-off condition dropped from a record's claim** (DeepTutor TL;DR, alert)
- Before: "a web page can call DeepTutor's admin API and run MCP server commands on the host through 1.7.7"
- After: "a web page a DeepTutor user visits can call its admin API ... when authentication is off, the default"

## 2026-12-26 (sweep self-review)

**Action the sweep did not take** (Adminer, step 2)
- Before: "Pulling `latest` on 2026-12-26 still gave 6.3.2."
- After: "The `latest` tag on 2026-12-26 was still 6.3.2."
- Why: the tag API was read. No image was pulled.

**Count and "none" from the rows printed** (Adminer, Prevention)
- Before: "This is the project's fifth Packagist advisory since 2026-11-20, and none has a CVE id."
- After: "Packagist's API lists five advisories for the package dated 2026-11-20 or later. The CVE field is empty on all five."
- Why: the first draft counted six printed rows of 29. The count was redone over the whole list.

**Command literal from memory** (mcp-server-git, Am I affected?)
- Before: "`pip show mcp-server-git` or `uvx mcp-server-git --version` shows"
- After: "`pip show mcp-server-git` shows 2026.12.18 or older, or your MCP configuration pins such a version."

## 2026-12-25 (sweep review)

**"Preliminary findings" dropped from a breach window** (ZeroTier TL;DR, alert)
- Before: "says an attacker had access to its internal network and databases between 2026-12-18 and 2026-12-22"
- After: "says its preliminary findings show an attacker had access ... between 2026-12-18 and 2026-12-22"

**Ambiguous "no evidence" resolved in one direction** (ZeroTier TL;DR, alert, `llms.txt` bullet)
- Before: "has no evidence the keys were used"
- After: "cannot confirm the keys were accessed and has no evidence of it"
- Why: the vendor's "this" has no clear referent. Keep the vendor's own pairing.

**"Some" dropped from a data list** (n8n Academy)
- Before: "the attacker copied usernames, email addresses"
- After: "the attacker copied some Academy account information: usernames, email addresses"

**One firm's word put in the other firm's row** (Adoptium timeline)
- Before: "the legacy `adoptopenjdk/centos7_build_image`", sourced to SafeDep
- After: the image name, with SafeDep's sentence that Temurin build configurations list it.

**"Neither says how" where one firm offers a reading** (Adoptium)
- Before: "Neither firm says how."
- After: "Neither firm says how the first account was taken. StepSecurity says the timing suggests the second was taken with a token from the first."

**Condition narrowed to one route** (one-mcp, Am I affected?)
- Before: "with self-registration open"
- After: "it has any non-administrator account, or self-registration is open"

**Sentence about how the file was made** (ZeroTier, n8n)
- Before: "Every fact here is from the status entry, read through the page's JSON" / "The counts are made in code from the two bulletin texts."
- After: cut. The Sources list says how each page was read.

**Duration attached to the wrong verb** (Adoptium TL;DR)
- Before: "was used to sign a changed download link for about four minutes"
- After: "was used to sign a changed download link that stayed in place for about four minutes"

## 2026-12-24 (sweep review)

**"We believe" dropped from a vendor's reading of the attacker** (Logz.io TL;DR)
- Before: "It says the attacker mainly searched logs for credentials"
- After: "It says it believes the attacker was mainly looking for credentials in logs"

**Date of first access to systems written as the date of data access** (Logz.io alert)
- Before: "had access to customer data from 2026-12-20"
- After: "had access to customer data, with first confirmed access to its systems on 2026-12-20"

**Permission level dropped from an escalation** (ContextForge TL;DR and alert)
- Before: "a team user becoming platform administrator"
- After: "a user with team-scoped user management permission becoming platform administrator"

**One party's post credited with another's link** (Forgejo TL;DR and alert)
- Before: "Codeberg says the flaw was used against the Forgejo organisation on 2026-12-22."
- After: "Codeberg said on 2026-12-22 that an exploit was used against the Forgejo organisation, and HOL ties that to this CVE."
- Why: the post names no CVE and gives no date of use.

**"Rotated or revoked" written as "revoked", and "a portion" dropped** (Anaconda title, TL;DR, alert)
- Before: "all anaconda.org API tokens revoked" / "internal records with user names and email addresses were accessed"
- After: "all anaconda.org user API tokens rotated or revoked" / "were accessed for a portion of users"

**Precondition dropped from a credential exposure** (Agent Mesh TL;DR and alert)
- Before: "a local process or in-cluster peer can read the upstream credentials the sidecar brokers"
- After: "a local process or in-cluster peer that holds a Biscuit for an egress destination can read the upstream credential the sidecar brokers for it"

**"Can run" written as "ran"** (records batch, step 1)
- Before: "ran that repository's code with your user's access"
- After: "may have run that repository's code with your user's access"

**Vendor step left out** (Logz.io steps)
- Before: three of the notice's four steps.
- After: all four, with "Replace credentials used in your alert notification endpoints" restored.
- Why: the steps were copied from the status entry, and the notice page has one more. Compare both lists in code.

## 2026-12-23 (sweep review)

**"Might" dropped from a vendor bulletin** (AWS Serverless MCP Server TL;DR, alert, `llms.txt` bullet)
- Before: "content an agent processes can make AWS Serverless MCP Server before 0.2.5 create IAM roles"
- After: "an actor who controls content the agent processes might create IAM roles"

**Scope word dropped in a title** (PopSQL)
- Before: "saved database credentials and AI provider API keys decrypted"
- After: "some saved database credentials and AI provider API keys decrypted"
- Why: the page says "certain" and "Some were decrypted". Check the title against the same scope words as the TL;DR.

**"Obtained credentials that let them copy" written as "copied"** (NocoDB TL;DR)
- Before: "The attacker read production configuration, copied private source code"
- After: "obtained credentials that let them copy private source code"

**One attacker written as several** (PromptLayer title)
- Before: "after attackers stole stored provider API keys"
- After: "after an attacker stole"

**Date range in a title the records do not share** (records batch)
- Before: "Agent and MCP records of 2026-12-21 to 2026-12-23" for seven records, three of them published on 2026-12-01 and 2026-12-11.
- After: "Seven agent and MCP records read on 2026-12-23", with the publication dates in the TL;DR.

**"Before X" range from a fixed-in statement** (VS Code forks `tools_affected`)
- Before: "Amazon Kiro before 1.7.25"
- After: "Amazon Kiro (1.7.25 includes the fixed component per Pluto, unconfirmed)"

## 2026-12-21 (sweep review)

**"Full" dropped from a negative** (Gemini TL;DR, alert, `llms.txt` bullet)
- Before: "the events did not contain prompts or replies"
- After: "the events did not contain full prompts or Gemini's replies"
- Why: the title in each event is generated from the prompt. Check every "did not contain" against the source's adjectives.

**"No evidence" written as "no effect"** (OpenAI alert)
- Before: "OpenAI halted them and found no effect outside the company."
- After: "found no evidence of any effect outside the company."

**One commenter written as two** (PromptLayer)
- Before: "A Hacker News commenter wrote at 23:26 UTC" and "A second commenter, `exdeusmachina`"
- After: the handle and time on both comments.
- Why: print the `author` field of every comment quoted.

**Reward "confirmed" written as "paid"** (Gemini TL;DR)
- Before: "and paid $31,337"
- After: "and confirmed a $31,337 reward"

**Vendor steps shortened** (fork pull requests Update)
- Before: four of SafeDep's five steps, without the Hazelcast step.
- After: all five in SafeDep's order, and its closing line quoted.

**Sentence about the corpus** (OpenAI, Am I affected?)
- Before: "The setup is one that readers of this corpus also build"
- After: "The setup had many agents, a shared message board, a multi-day run, and a sandbox with a bridge to a networked host."
- Pattern added: `readers-of-this-corpus-2026-12-21-openai`.

## 2026-12-20 (sweep review)

**Count credited to both firms** (fork pull requests, TL;DR and alert)
- Before: "SafeDep and StepSecurity report that one GitHub account opened 20 pull requests against 11 public repositories"
- After: "StepSecurity counts 20 pull requests against 11 public repositories, and SafeDep says the code ran in 9 projects."
- Why: only one post prints 20 and 11. Check each number against each post named in the sentence.

**Hedge dropped in a title** (PromptLayer)
- Before: "treat provider API keys stored in PromptLayer as exposed"
- After: "as potentially exposed"

**"Used against" for an attempt neither firm saw run** (fork pull requests)
- Before: "Agent files in a pull request were used against an AI reviewer."
- After: "Agent files in a pull request were aimed at an AI reviewer."

**Vendor's three steps printed as four** (PromptLayer)
- Before: a fourth numbered step made from the last sentence of the notice's step 1.
- After: the notice's three steps, each with all its sentences.

## 2026-12-19 (sweep review)

**"Every" where one of five differs** (AWS, Loom)
- Before: "Every Loom flaw needs an authenticated user."
- After: "Four of the five Loom flaws need an authenticated Loom user. CVE-2026-152996 needs a third party who controls a registered discovery document."
- Pattern added: `every-flaw-needs-2026-12-19-aws`.

**One workaround given for two flaws** (AWS, Lambda Deploy action)
- Before: "If you cannot upgrade, AWS says to deploy a build output directory that does not contain a Git checkout"
- After: one workaround per CVE id, as the bulletin lists them.

**Own advice inside the vendor's block** (ScyllaDB)
- Before: "Reach the portal by your own bookmark if in doubt." under the vendor's steps
- After: moved under "These steps go beyond the status page".

## 2026-12-19 (sweep self-review)

**Examples the source does not give** (alwaysdata, Am I affected?)
- Before: "held secrets: a `.env` file, a framework settings file, a database URL, a payment or email provider key, an LLM provider key, or a deploy key"
- After: "held secrets in plain text: configuration files, environment variables, third-party service keys or database credentials"
- Why: the second list is the bulletin's. No regex matches this shape.

**Title scopes a count wider than the records** (JetBrains)
- Before: "14 CVEs, nine give code execution from an untrusted project"
- After: "14 CVEs, five Safe Mode code-execution bypasses, plus MCP debugger tools and Claude Code hook migration"
- Why: one of the nine is a settings import. Filter the records in code for the phrase the count names.

**Command and product name no fetched page showed** (JetBrains)
- Before: "idea --version; pycharm --version" / "through the Toolbox App or the IDE's own updater"
- After: "Check the version in each IDE's About dialog." / "Update each JetBrains IDE to 2026.3.2."

## 2026-12-18 (sweep review)

**Counts made by eye in a TL;DR** (PgBouncer)
- Before: "Four let a client log in or run SQL as a user it should not be." / "scores six of the ten 8.4 or higher"
- After: "Five let a client" / "scores seven of the ten 8.4 or higher"
- Why: the table has five such rows and seven scores at 8.4 or above. Filter the saved rows in code.

**Workarounds in the CVE records left out** (PgBouncer, step 2)
- Before: only this file's suggestions.
- After: the four `workarounds` entries from the records, quoted, then the suggestions.
- Why: the print script showed title, range and score only. Print the `workarounds` field of every record.

**"One stopgap each" where one page has none** (LiteLLM)
- Before: "the advisories give one stopgap each"
- After: "four of the five advisories give a stopgap"

**Upgrade line that three of four versions contradict** (LiteLLM alert)
- Before: "Upgrade past 1.114.0 to 1.108.33, 1.112.9, 1.113.7 or 1.114.1."
- After: "Upgrade to 1.108.33, 1.112.9, 1.113.7 or 1.114.1, because 1.114.0 is still affected."

**Hedge dropped and list narrowed** (1Password TL;DR and Update)
- Before: "the attacker reached a corporate Linux device" / a data list with six of the post's ten items
- After: "1Password's investigation indicates the attacker then reached" / the full list

**Title noun stronger than the bulletin's** (AWS)
- Before: "default bucket takeover"
- After: "unverified default bucket ownership"

## 2026-12-18 (sweep self-review)

**Product names no fetched page showed** (Node.js, Am I affected?)
- Before: "A Next.js, Express, Fastify or other server on Node.js 26 that accepts JSON request bodies parses attacker-supplied JSON. That sentence is this file's reading of the post"
- After: 'A server on Node.js 26 that accepts JSON request bodies is in scope. The post says an application "that relies on a framework's JSON body parser, is still affected".'
- Pattern added: `framework-list-or-other-2026-12-18-node`.

**Two clauses joined by a semicolon to fit the alert's sentence limit** (LiteLLM and Node.js alerts)
- Before: "Upgrade to 1.108.33, 1.112.9, 1.113.7 or 1.114.1; 1.114.0 is still affected."
- After: "Upgrade past 1.114.0 to 1.108.33, 1.112.9, 1.113.7 or 1.114.1."
- Pattern added: `semicolon-still-affected-2026-12-18-litellm`.

**Earlier flaw described from memory** (PgBouncer)
- Before: "CVE-2025-2291 is the earlier flaw in which `auth_query` ignored password expiry."
- After: 'The changelog entry for 1.24.1 says that before the CVE-2025-2291 fix PgBouncer "did not take into account" the `VALID UNTIL` attribute.'

**Reporter claim written as the advisory's credit** (LiteLLM)
- Before: "Vero Security reported GHSA-6g5v-v6mm-qqfv"
- After: "Vero Security says it reported GHSA-6g5v-v6mm-qqfv ... The advisory credits the reporter as jakored1."

**Examples the source does not give** (Keycloak, Am I affected?)
- Before: "an external identity provider configured, such as a social login or a corporate IdP"
- After: "an external identity provider configured"

## 2026-12-17 (sweep review)

**"Only" from one record read** (PHP)
- Before: "CVE-2026-151113 is the one the record describes as reachable without an account"
- After: "Of the five critical records, only CVE-2026-151113 names an unauthenticated remote attacker."
- Why: four lower-scored records in the same release use the same phrase. Search every saved record for the phrase before writing "the one".

**Vendor hedge dropped from an index line** (Redis alert and `llms.txt` bullet)
- Before: "It found no tampered package or image."
- After: "It reports no confirmed tampering of packages or images in the records reviewed so far."

**Hedge cut out of a quotation** (Julia)
- Before: 'The post calls the attacker "an AI-assisted malicious threat actor"'
- After: 'taken "by what appears to be an AI-assisted malicious threat actor"'

**Old TL;DR left under a dated update line** (Redis)
- Before: an update paragraph above the 2026-12-16 paragraph, eleven sentences, the second still saying Redis "has not commented publicly".
- After: the update is the TL;DR. The old paragraph is quoted under "What happened" with its date.

**Fix date taken from the record's publication date** (Next.js)
- Before: "The fix shipped on 2025-03-21 in 15.2.3, 14.2.25, 13.5.9 and 12.3.5."
- After: "The fixed releases are 15.2.3, 14.2.25, 13.5.9 and 12.3.5, and the advisory is dated 2025-03-21."

## 2026-12-16 (sweep review)

**Action of one account credited to two** (Redis title and alert)
- Before: "two engineers' GitHub accounts pushed secret-dumping workflows to nine repositories"
- After: "an attacker used two engineers' GitHub accounts to push secret-dumping workflows to nine repositories". The body says one account pushed and the other only created branches.

**Open question misstated** (Redis TL;DR)
- Before: "neither can say whether the workflows ran"
- After: "neither could confirm that a secret was taken". One firm says runs were created and deleted.

**"Not referenced by any record" from a search window that started a day late** (mcp-atlassian)
- Before: "One page-1 row, GHSA-v86x-v63q-987r, is not referenced by any of the 36 records."
- After: the row's own record, CVE-2026-149066, published 2026-12-09, with its range and fix.
- Why: the NVD query began on 2026-12-10. Query OSV by the GHSA id before writing that a row has no record.

**Present tense for a fixed product, and a target date written as fixed** (PickBucket title, npm TL;DR)
- Before: "reads other objects on Supabase Storage" / "On that date npm will automatically expire"
- After: "could copy other objects" / "When the change takes effect, npm will automatically expire"

**Old alert and TL;DR left saying "you are done"** (September mcp-atlassian file)
- Before: the Update at the end said 0.22.0 is no longer the target while the alert and TL;DR still said "If you patched in July you are done".
- After: a dated line at the top of the TL;DR and of the alert gives 0.24.9.

## 2026-12-16 (sweep self-review)

**Corpus generalisation from memory** (npm token deadline, What happened)
- Before: "Stolen publish tokens were the entry point in several npm compromises in this corpus. This change removes the long-lived token that publishes with no second factor."
- After: cut. The section ends at the vendor's three paths.
- Pattern added: `corpus-count-from-memory-2026-12-16-npm`.

**Command and menu path no fetched page showed** (GitLab ExifTool, Am I affected?)
- Before: "A self-compiled GitLab whose system `exiftool -ver` prints a version from 13.20 before 13.68." and "Check the version on the instance's Help page or admin area."
- After: "A self-compiled GitLab whose system ExifTool is a version from 13.20 before 13.68."
- Why: neither the release post nor the CVE record prints a command or a menu path. No regex matches this shape.

**Two facts and 43 words in the first TL;DR sentence** (PickBucket)
- Before: "... reported on 2026-12-14 that more than 30 S3-compatible storage implementations let the holder of a presigned upload URL add one unsigned header and copy any object the signing key can read into their own upload slot."
- After: "... reported on 2026-12-14 that more than 30 S3-compatible storage implementations mishandle presigned upload URLs. The holder of one can add an unsigned header and copy any object the signing key can read into their own upload slot."

**Link to a vendor page that was not opened** (mcp-atlassian table)
- Before: each vendor GHSA id in the table linked to a URL built from the CNA record's reference.
- After: the ids are printed unlinked under "Vendor advisory id in the record", and Sources says the pages were not opened.

## 2026-12-15 (sweep review)

**Vendor expectation written as a schedule** (HashiCorp alert and `llms.txt` bullet)
- Before: "On 2026-12-14 it set the service return for 01:00 UTC on 2026-12-15"
- After: "On 2026-12-14 it said it expected the service back by 01:00 UTC on 2026-12-15"
- Pattern added: `expectation-as-schedule-2026-12-15-hashicorp`.

**Noun added to a quoted count** (MCP Toolbox title and TL;DR)
- Before: "25 tool types overrode `Tool.Authorized()`"
- After: '"25 tools overrode `Tool.Authorized()` method to always return `true`."'
- Why: the pull request says tools. No regex matches this shape, so compare every counted noun with the saved text.

**Researcher's order of families inverted** (Vite update)
- Before: "It says a second family, which it calls LILITH_VITE_V3"
- After: "It says an earlier family, which it calls LILITH_VITE_V3"

**Firm's finding credited to a quoted person** (Vite update)
- Before: "cites VulnCheck's Patrick Garrity: attacks ... started less than 24 hours after"
- After: "cites VulnCheck: attacks ... started less than 24 hours after ... It quotes VulnCheck's Patrick Garrity"

## 2026-12-13 (sweep review)

**"The record does not reference PyPI" from a parse that dropped a field** (Letta)
- Before: "That version scheme does not match the record's, and the record does not reference PyPI."
- After: "The record names the PyPI package `letta` with a range that ends at 0.16.8. PyPI `letta` is at 0.34.12".
- Why: the `affected` entry carries `packageURL` and `collectionURL`, which the print script did not show.

**Vendor bound rewritten as "below the fix"** (Spring Tools, check and `llms.txt` bullet)
- Before: "A Spring Boot Tools version below 2.5 is in the range."
- After: "Spring's range is 2.4.1 and earlier."

**Body left counting two after a third id was added** (MongoDB)
- Before: "MongoDB is the CNA for both records." under a title with three ids, and a TL;DR that did not name the third.
- After: the TL;DR names CVE-2026-126835 and its condition, and the body points to the update.

**Sentences about the file** (Spring, MongoDB TL;DR)
- Before: "This file keeps the vendor's High rating." / "added in the 2026-12-13 update"
- After: cut.

## 2026-12-13 (sweep self-review)

**Generalisation no source states** (Letta, Am I affected?)
- Before: "A cloud VM with no firewall rule for 5432 is the common case."
- After: cut. "You are exposed when that port is reachable from a network you do not control."
- Pattern added: `unsourced-common-case-2026-12-13-letta`.

**Command no fetched page printed** (settings.local.json Update)
- Before: "Run `vsce ls` before publishing to see the files that will ship."
- After: "Check the packaged file list before publishing."
- Why: the Legit post names `vsce` and `.vscodeignore` and no listing command.

**Aside about a source's corporate structure** (Spring Tools, Sources)
- Before: "Single source: the vendor, whose parent is the CNA."
- After: "Single source: the vendor. The CNA is VMware."

## 2026-12-12 (sweep review)

**"No CVE" claim left in Prevention after the TL;DR was fixed** (Convex)
- Before: "These rows had no CVE and most were not in the database."
- After: "Most of these rows were not in the GitHub Advisory Database on 2026-12-12."

**Advice wider than the vendor's ranges** (Convex, Am I affected?)
- Before: "`convex` below 1.48.0: affected if you ... ran `npx convex dev` in anonymous mode or with a local deployment"
- After: "`convex` below 1.48.0 in anonymous mode, or below 1.41.0 with a local deployment of a signed-in user"

**Condition dropped in a TL;DR and alert** (FrontMCP)
- Before: "FrontMCP before 1.5.4 accepts a token issued for another service."
- After: "FrontMCP before 1.5.4, in transparent mode, accepts a token issued for another service that uses the same identity-provider keys."

**Listing date read as the exploitation date** (Vite title, alert, README row)
- Before: "exploited per CISA on 2026-12-11"
- After: "on CISA's exploited list since 2026-12-11"

**Sentences about the file** (Vite, CircleCI, MCP batch)
- Before: "This file's status moves to `active`." / "This file's upgrade target moves from 0.18.0 to 0.19.2."
- After: cut / "Upgrade to 0.19.2 or later."
- Pattern added: `file-status-meta-2026-12-12`.

## 2026-12-12 (sweep self-review)

**"None" about pages not all read** (Convex TL;DR)
- Before: "Convex's three advisory tabs held 15 advisories ..., and none has a CVE."
- After: "The five vendor pages read print \"No known CVE\"."
- Pattern added: `unread-none-2026-12-12-convex`.

**"Each" for pages that word it differently** (Convex)
- Before: "The four Critical pages read ... each list Convex Auth v2, 2.0.0 and later, as not affected."
- After: "Three of the four Critical pages read ... list Convex Auth v2, 2.0.0 and later, as not affected. The fourth, the phone advisory, lists 2.x".

**Quotation with a changed capital** (PostHog table)
- Before: 'The attacker "used a bug in our MCP server to send requests to our internal services".'
- After: 'The timeline row reads "Used a bug in our MCP server to send requests to our internal services."'

## 2026-12-11 (sweep review)

**Inference written as fact in a title** (Fivetran)
- Before: "CI secrets and the release-signing key exposed"
- After: "CI secrets taken ..., release-signing key probably among them"

**"No evidence" written as "no use"** (RunPod TL;DR, body, alert)
- Before: "RunPod's logs showed no use of the access beyond the research"
- After: "RunPod's log analysis found no evidence the account was used beyond Lava's research"

**Total written as other tenants' count** (RunPod TL;DR)
- Before: "826 volume directories of other tenants"
- After: "a shared filesystem holding 826 volume directories"

**Old TL;DR left above a new Update** (GitHub May incident)
- Before: the May TL;DR with "~3,800" and no pointer.
- After: a lead sentence with the 2026-12-10 figures and a link to the Update.

**"Shows" for a claim the outlet says is not verified everywhere** (GitLab TL;DR, alert)
- Before: "A researcher's post shows that GitLab 19.2 and later put ... in every work item page"
- After: "A researcher's post says ..."

## 2026-12-11 (sweep self-review)

**Aphorism in Prevention** (GitLab)
- Before: "Text a browser hides is still text an agent reads."
- After: "Configure the agent's fetch tool so page content, visible or hidden, does not carry the authority of the user's prompt."
- Pattern added: `aphorism-still-2026-12-11-gitlab`.

**One quotation credited to two advisories** (Braintrust)
- Before: 'Both advisories say the values "were transmitted to Braintrust and stored in customer traces"'
- After: "Both advisories say the values were sent to Braintrust and stored in customer traces"
- Why: the two texts word it differently. Quote one document at a time.

**Unit the source does not print** (Microsoft Update)
- Before: "Previdian counting 20,193 attempts from 1,037 addresses against its sensors"
- After: "Previdian telemetry recording 20,193 exploitation attempts from 1,037 addresses"

**Quotation marks on a summarizing fetch** (Axios row)
- Before: 'The advisory says it "does not demonstrate HTTPS disclosure under normal certificate validation".'
- After: "The advisory says the finding does not show disclosure of HTTPS traffic under normal certificate validation."

## 2026-12-10 (sweep review)

**Hedge dropped in a title and alert** (HashiCorp)
- Before: "product releases verified as authentic"
- After: "releases verified as authentic so far", and in the alert "on its investigation to date".

**"The post names no CVE" from a partial read** (orjson Update)
- Before: "The post names no CVE for the parsing flaw."
- After: a table of the three OpenAI CNA records the post's timeline lists, with each record's title and range.
- Why: the ids were in the timeline, below the part printed. Grep a saved page for `CVE-` before writing that it names none.

**One day in a title where the source gives two** (Fivetran title, alert, README row)
- Before: "CI secrets taken on 2026-12-08"
- After: "CI secrets taken on 2026-12-08 and 2026-12-09"

**"Has not commented" for "we couldn't find a statement"** (Fivetran alert)
- Before: "Fivetran has not commented."
- After: "StepSecurity found no Fivetran statement."

**Examples written as the whole condition** (Apache httpd, step 2)
- Before: "remove `Require host` rules and set `HostnameLookups Off` ... Either removes the stated condition"
- After: "remove `h2` and `h2c` from `Protocols`. That removes the stated condition", with the two settings named as the page's examples.

**Record's wording credited to the advisory** (CircleCI MCP Server)
- Before: 'from the advisory text on OSV: ... require no authentication when `REQUIRE_REQUEST_TOKEN` is unset'
- After: the advisory's sentence and the CNA record's sentence, each under its own name.

**Summary sentence contradicting the update below it** (nginx TL;DR)
- Before: "the current releases are 1.31.11 and 1.30.9, which fix seven more CVEs"
- After: "seven more CVEs were fixed after 1.31.9", with six and one in the Update.

**Alert left behind by an Update** (TeamCity, nginx)
- Before: "watchTowr observed exploitation attempts on 2026-12-03." / "Upgrade to 1.31.9 or 1.30.7"
- After: "CISA added it to its exploited list on 2026-12-10." / "Upgrade to 1.31.11 or 1.30.9, current on 2026-12-10"

## 2026-12-10 (sweep self-review)

**Prevalence claim no fetched page states** (Vite, Am I affected?)
- Before: "Cloud workspaces, containers and remote previews often need `--host` to work. Treat a dev server in one of those as exposed unless its port is private."
- After: "A dev server started with `--host` in a cloud workspace or container is exposed unless its port is private."
- Pattern added: `unsourced-often-2026-12-10-vite`.

**Generalisation about other packages** (Vite, Am I affected?)
- Before: "Frameworks that bundle Vite pin their own copy, so check the resolved version"
- After: "A framework can resolve its own copy of Vite, so check the resolved version"
- Why: no manifest was read. "Can" is what the check needs.

**Count of corpus files made from memory** (Vite, Prevention)
- Before: "This is the second Vite dev-server file-read class in this corpus."
- After: "An earlier flaw with the same `--host` exposure is the 2026-04 Vite dev-server file read."

**Hand-counted interval** (Apache httpd, Prevention)
- Before: "fixed another critical mod_http2 flaw four weeks earlier"
- After: "fixed another critical mod_http2 flaw", with the link to the dated file.

**Tool behaviour no fetched page showed** (CircleCI MCP Server, Am I affected?)
- Before: "A configuration that starts it with `npx` and no version gets the current release on a fresh install."
- After: cut.

**Inference written as the advisory's scope** (CircleCI MCP Server)
- Before: 'The advisory says "The same sink is reachable by any caller of the tool ..." A prompt-injected agent is such a caller.'
- After: the quotation alone.

**General statement about packaging** (Apache httpd, If you are affected)
- Before: "Distribution packages backport fixes under their own version numbers, so check your distribution's security tracker for these ids."
- After: "If you run a distribution's package, check that distribution's security tracker for these ids."

## 2026-12-09 (sweep review)

**Title gives one fixed build for a batch whose rows differ** (Microsoft December file, title, alert, `tools_affected`)
- Before: "six VS Code CVEs fixed in 1.149.1"
- After: "six VS Code CVEs, five fixed in 1.149.1"

**Release lines written for every id** (Node.js)
- Before: "Anything below 26.15.0, 24.24.0 or 22.24.0 on its line is affected" with no per-id scope.
- After: adds "CVE-2026-143936 and CVE-2026-143949 are scoped to 26.x and 24.x, and CVE-2026-143946 to 26.x only."
- Why: split the post by id in code and print each section's scope sentence.

**Range of one flaw in a title about two** (orjson)
- Before: "orjson through 3.13.0: two heap out-of-bounds writes"
- After: "orjson: two heap out-of-bounds writes ..., one ranged through 3.13.0"

**One named key written as "the signing key"** (HashiCorp title, alert, `llms.txt`)
- Before: "no evidence the signing key was taken"
- After: "no evidence the Signore1 signing key was taken"

**Vendor's FAQ credited to the outlet, and one outlet written as "outlets"** (Microsoft file)
- Before: "The outlet says .NET 5 and later and .NET Core are not affected." / "which outlets report"
- After: the FAQ sentence quoted as Microsoft's / "which The Hacker News reports"

**Condition dropped in the TL;DR and alert** (Teams SDK)
- Before: "A bot built on the Teams SDK can be made to send its access token"
- After: "A Teams SDK bot that uses the attachment-download feature can be made to send its access token"

**Claim about seven pages from three read** (batch file, Stable Baselines3 and Qlib)
- Before: "after the vendors disputed or declined the reports"
- After: "On the three pages read, the vendors disputed or declined the reports."

**"Can" dropped in an alert, and a subset written as a second count** (orjson, Latitude.sh)
- Before: "write past a heap buffer" / "20 accessed and five compromised"
- After: "can write past a heap buffer" / "20 accessed, five of them compromised"

## 2026-12-09 (sweep self-review)

**Prevalence claim no fetched page states** (MongoDB driver, Am I affected?)
- Before: "Search your configuration for `mongodb+srv://`. MongoDB Atlas connection strings commonly use this form."
- After: "Search your configuration for `mongodb+srv://`."
- Pattern added: `unsourced-prevalence-2026-12-09-mongodb`.

**Two vendors' positions merged into one** (batch file TL;DR, Stable Baselines3 and Qlib)
- Before: "which both vendors told ZDI are not vulnerabilities"
- After: "after the vendors disputed or declined the reports"
- Why: one Qlib page says the report "did not meet the bar for immediate servicing". No regex was added: the one tried matched a sourced sentence in a 2026-10 file whose outlets report one shared vendor position.

**Count of a category made from titles** (Node.js TL;DR)
- Before: "Five ids are incomplete fixes of earlier CVEs."
- After: "The post describes seven of the 17 as incomplete fixes of earlier CVEs."
- Why: two sections say it in the body, not the title. Split the post by id in code. No regex matches this shape.

**Setting name filled from memory after the extractor dropped code spans** (Node.js, client-certificate row)
- Before: "a server with `rejectUnauthorized` set to false that checks the `authorized` flag"
- After: "a server configured with `requestCert`, a `ca` and `rejectUnauthorized` set to false, which checks `authorized` together with the certificate identity"

**Command no fetched page showed** (Microsoft file and gVisor file, Am I affected?)
- Before: "Run `az extension list` and look for `aosm` below 2.0.0b7." / "`runsc --version` prints it."
- After: "Check the installed version of the `aosm` extension against 2.0.0b7." / the sentence removed.

**Hand-counted interval** (MongoDB driver, the 6.x line)
- Before: "npm published 6.22.0 on 2026-11-03, four days after 7.8.0"
- After: "npm published 7.8.0 on 2026-10-30 and 6.22.0 on 2026-11-03."

**Inference written as the researcher's table** (gVisor, Am I affected?)
- Before: "release-20261116.0 and the 20261123 releases carry the three systrap bugs, per Xint's table."
- After: "The three systrap fixes first appear in release-20261130.0."

## 2026-12-08 (sweep review)

**Quoted vendor sentence no longer on the page** (Mixpanel title, TL;DR, steps, alert)
- Before: "turned off project API secret authentication ... now need a service account"
- After: "revoked all pre-incident project API secrets and service account credentials", with the status page's "create new credentials" as the step.
- Why: the trust center text changed after 2026-12-05 and the status page said rotated secrets work. Re-read the vendor page before adding an Update to a file that quotes it.

**Detection date written as the event date** (Lightdash title, alert, `llms.txt`)
- Before: "cached query results of some customers read on 2026-12-06"
- After: "breach identified on 2026-12-06: cached query results of some customers read"

**"Breached" for a vendor that states no cause** (`llms.txt`, Latitude.sh)
- Before: "a host you rent from is breached"
- After: "reports an incident (... cause not stated)"

**"Potential" dropped** (HashiCorp TL;DR and alert)
- Before: "assessing unauthorized access" / "found malicious activity"
- After: "assessing potential unauthorized access" / "identified potentially malicious activity"

**Exception in the vendor documentation dropped** (MLflow)
- Before: the list of what the setting refuses, with no exception.
- After: adds "In Databricks Runtime and Databricks Model Serving, these checks are skipped".

**Inference unmarked** (Lightdash advisory, Am I affected?)
- Before: "A deployment that tracks `latest` and has been pulled since 2026-11-23 is past the fix."
- After: "The advisory gives no release date for that version."

## 2026-12-08 (sweep self-review)

**Count made by eye** (Lightdash advisory, Prevention)
- Before: "Eight of the ten rows on page 1 of this tab were dated between 2026-11-17 and 2026-11-23."
- After: "Nine of the ten rows"
- Why: five rows are dated 2026-11-23, two 2026-11-20 and two 2026-11-17. Count the saved rows in code.

**Read time written from memory** (Lightdash and Latitude.sh, Sources)
- Before: "read as JSON on 2026-12-08 at 15:40 UTC"
- After: "read as JSON on 2026-12-08"
- Why: the clock was not checked at the fetch. No regex matches this shape.

**Literal no fetched page showed** (Cursor, Am I affected?)
- Before: "Check the version under Cursor's About dialog." / "from a `.vsix` file, a link, or a registry other than Cursor's marketplace"
- After: "Check the installed Cursor version." / "from outside Cursor's marketplace. An extension file someone sent you is one such case."
- Why: the advisory names no menu and no file type.

**Inference written as the record's condition** (batch file, Dify)
- Before: "a self-hosted instance at 1.18.0 or below whose sandbox service is reachable from other hosts"
- After: "a self-hosted instance at 1.18.0 or below is inside the record's range"
- Why: neither the record nor the ZDI page states a reachability condition.

## 2026-12-07 (sweep review)

**One firm's finding credited to two** (HashiCorp TL;DR and alert)
- Before: "Aikido and SafeDep found no change to a default branch or a release." / "No release or default branch changed"
- After: "Aikido found no malicious code on a default branch or in a release at the time of writing. SafeDep says no default branch changed."
- Why: SafeDep says nothing about releases, and the alert dropped "found" and "at the time of writing".

**Title verb stronger than the vendor's** (Chrome P-256)
- Before: "Chrome will stop trusting"
- After: "Chrome intends to stop trusting"

**"No date" from a partial read** (Chrome P-256, Google Trust Services row)
- Before: "The text read carries no date."
- After: "incident began 2026-12-03"
- Why: the date is on the page, outside the lines printed.

**Range narrower than the record** (batch file, Vue I18n)
- Before: "Range 11.1.10 to below 11.4.19"
- After: the same, plus "The records also list 9.14.5 and 10.0.8 as affected"
- Why: the range came from one package's first events in the OSV query. Read every `affected` entry.

**"Newest upload" where a later upload exists on an older line** (batch file, LiteLLM)
- Before: "PyPI's newest stable upload is 1.112.2"
- After: "PyPI's highest stable version is 1.112.2"

**Step wider than the source's** (HashiCorp alert)
- Before: "Pin Terraform provider, Vault, Consul and Packer versions"
- After: "Pin Terraform provider, Vault and Consul versions"

## 2026-12-06 (sweep review)

**Status page printed to 80 lines, the main entry below the cut** (Holistics title, TL;DR, steps, alert)
- Before: "customers reported suspicious activity involving data source credentials" and three steps marked as this file's.
- After: "confirms unauthorized access to an internal data warehouse that held copies of customer data source credentials", with the vendor's three actions listed as the vendor's.
- Why: the oldest entry is last on the page and was the longest. Print a status page whole, or read its JSON.

**Detection date written as the event date** (Infomaniak alert)
- Before: "were downloaded without authorisation on 2026-12-04"
- After: "it detected on 2026-12-04 an unauthorised download"

**Half of a source's steps listed, one of them marked as this file's** (Gemini CLI)
- Before: three SOCRadar steps and "As this file's suggestion ... give triage jobs a read-only token."
- After: all six SOCRadar steps. Only replacing copied files is this file's.

**Comparison made by eye** (Obot)
- Before: "The CNA scores for the two OAuth and CSRF rows are higher than the vendor labels."
- After: "The CNA scores for the OAuth row and the header row sit one level above the vendor labels."

**Hedge dropped in an alert** (SiYuan, Bito)
- Before: "could obtain a user's tokens" / "until a fix is named"
- After: "could obtain tokens for scopes the user approved" / "until a fix is available"

## 2026-12-06 (sweep self-review)

**One page's condition written for all the pages read** (reference MCP servers TL;DR and check list)
- Before: "The High pages read describe an untrusted checkout that makes the server run a program or read outside `--repository`."
- After: "Two of the three High pages read describe an untrusted checkout that makes the server run a program." The third page's condition, a local account that can write beside the repository, has its own line.
- Why: each condition belongs to one advisory id. No regex matches this shape.

## 2026-12-05 (sweep review)

**Sentence about another vendor credited to this one** (Azure API Management update)
- Before: "says neither CISA nor Microsoft has released indicators or victim details"
- After: sentence removed.
- Why: the article's sentence names Ping Identity. A summarizing fetch asked about one product returned it under that product. Check the subject of any "neither ... nor" line in a multi-product article.

**Detection date written as the access date** (OpenHands title, Pipedream and OpenHands steps)
- Before: "reports unauthorized access on 2026-12-03" / "Review ... logs ... from 2026-12-03"
- After: "unauthorized access detected on 2026-12-03" / "became aware on 2026-12-03. Neither source gives a start date"

**Downstream vendor's request widened to every user** (Pipedream, step 1)
- Before: "Rotate every static API key stored in Pipedream ... Perplexity asks for this from its users."
- After: Perplexity's request is limited to keys connected through its connectors. The wider step is marked as this file's.

**Step the vendor does not give** (Mixpanel TL;DR and alert)
- Before: "Reconnect integrations with a service account."
- After: "Export and query integrations that use a project secret now need a service account."

**Inference credited to the record** (Supabase Studio, batch file)
- Before: "This is a silent fix per the CNA record." / "Scanners keyed on the CVE flag from 2026-12-04."
- After: "No Supabase text read for this file calls the change a security fix." / removed.

**Count narrower than the record's list** (batch file, LangChain4j)
- Before: "five embedding stores"
- After: "six embedding store artifacts"
- Why: the record lists `langchain4j-milvus-v2` as its own artifact. Count `affected.product` values in code.

## 2026-12-05 (sweep self-review)

**Hand-counted duration** (Supabase Studio TL;DR)
- Before: "The record was published on 2026-12-04, six months after the fixed image."
- After: "The record was published on 2026-12-04. The fixed image is dated 2026-06-01."
- Why: print the two dates. No regex was added, for the reason given on 2026-12-01.

## 2026-12-04 (sweep review)

**Example list written as the whole condition** (agent and MCP batch, EDB AIDB)
- Before: "when a matching `pg_hba.conf` line uses `peer`, `trust` or `ident`"
- After: "uses a method that checks no password, such as `peer`, `trust` or `ident`"
- Why: EDB writes "such as".

**Quotation taken from the neighbouring paragraph** (agent and MCP batch, EDB AIDB)
- Before: 'AIDB 7.10.0 ... upgrading AIDB alone "can leave Postgres unable to start"'
- After: 'EDB says to update the server packages with it, "or Postgres can fail to start"'
- Why: the first quotation is in the Agent Factory paragraph.

**"Took offline" where the source says "unavailable"** (Acquia)
- Before: "Acquia took Cloud UI ... offline during the response"
- After: "Cloud UI ... were unavailable during the response"

**Step from one vendor page listed under another** (Acquia, step 8)
- Before: listed under "Acquia's page ... Its main steps"
- After: "Acquia's status summary also says to remove ..."

**"None exists" from one outlet's search** (Alibaba Cloud TL;DR)
- Before: "No advisory or completion notice exists."
- After: "The Hacker News found no advisory or fixed release." The body adds the developer's note that support said a correction was made.

## 2026-12-04 (sweep self-review)

**Date window built from two post dates** (Alibaba Cloud advisory, TL;DR and Am I affected?)
- Before: "Check agent transcripts from 2026-11-30 onward" / "on or after 2026-11-30"
- After: "Check agent transcripts for the request" / "The developer's report dates the response to 2026-12-01. No source gives a start or end date."
- Why: no source states a window. No regex matches this shape.

**"Has given no" from a partial read** (Acquia advisory)
- Before: "Acquia has given no customer count."
- After: "No Acquia text read for this file gives a customer count."
- Why: the status updates read end on 2026-11-27.

## 2026-12-03 (sweep review)

**Count from a parse that missed a label** (Langflow title, TL;DR, alert)
- Before: "25 CVEs", "nine High"
- After: "29 CVEs", "two at 9.9"
- Why: four entries are labelled `ID`, not `CVEID`. Count distinct ids in the saved text and compare.

**Verb stronger than the source** (TeamCity, Convex Auth, HealthOmics)
- Before: "lets an unauthenticated caller ... impersonate" / "can load ... and run it"
- After: "could let" / "could load ..., which might allow"
- Why: JetBrains writes "may allow", Convex "could allow", AWS "could" and "might".

**Score credited to a page that prints none** (Strands Box)
- Before: "AWS bulletin 2026-207 and the vendor advisory score it 7.8"
- After: "the vendor advisory and the record's CVSS 3.1 metric give 7.8. AWS bulletin 2026-207 prints no score."

**One of two workarounds** (Strands Box)
- Before: one workaround listed.
- After: both, as the bulletin gives them.

**Unmarked step** (batch file, four steps)
- Before: "Keep the server off shared networks."
- After: "As this file's suggestion, keep the server off shared networks."

## 2026-12-03 (sweep self-review)

**Category count made by eye** (Langflow TL;DR and check list)
- Before: "Seven of those let an authenticated user without administrator rights run code or commands" / "Seven of the nine High rows need an account."
- After: "Six of those let an authenticated user run code or commands" / "Eight of the nine High rows need an account."
- Why: the table has six such rows, and "without administrator rights" is in three descriptions, not all. Filter the rows in code. No regex matches this shape.

**Outcome the source does not state** (Convex Auth TL;DR)
- Before: "A guessed code signs the caller in as that user."
- After: sentence removed.
- Why: the advisory says unlimited guesses and stops there.

**Claim about what generated apps do** (Convex Auth, Prevention)
- Before: "Generated apps often copy an OTP example with a 6-digit code."
- After: "Check the code length and the attempt limit in any OTP flow an agent writes."
- Why: no source read says it.

**Hand-counted duration and rank** (batch file, Langflow)
- Before: "The record was published three months later." / "This is the fifth IBM bulletin batch for Langflow in this corpus"
- After: "The record was published on 2026-12-02." / "Earlier IBM bulletin batches for Langflow in this corpus are"
- Why: print the date and list the files. Nothing was counted.

## 2026-12-02 (sweep review)

**Title narrower than the table** (node-tar)
- Before: "fixed in 8.0.0" beside a row fixed in 8.0.2.
- After: "fixed in 8.0.x"
- Why: check the title's version against every row.

**TL;DR detail the body never states** (Docker Sandboxes, Amazon Q)
- Before: "could send the Anthropic, OpenAI or GitHub key" / "run commands as the developer"
- After: "could send a stored provider key" / "make the agent run commands with the user's privileges"
- Why: the first came from an outlet the body did not cite for it, and the second reworded the bulletin. Every TL;DR noun is in the body with its source.

**"Affected by all" where one row has extra conditions** (Django, Am I affected?)
- Before: "is affected by all seven."
- After: "is inside the version range of all seven."

**Action that cannot be taken** (agent and MCP batch alert)
- Before: "Upgrade each" beside a package with no fixed release.
- After: "Upgrade where a release exists."

## 2026-12-02 (sweep self-review)

**Command literal from memory** (Docker Sandboxes and node-tar advisories, Am I affected?)
- Before: "`sbx version`" and a `node -p` line with a guessed path to npm's bundled `tar`.
- After: "An installed version from 0.43.0 to below 0.55.0 is affected." / "npm carries its own copy of `tar` inside its install directory, so `npm ls` in a project does not show it."
- Why: no fetched page showed either command. No regex matches this shape.

**Hand-counted duration** (Amazon Q language servers advisory)
- Before: "The newest fix was on npm about eight weeks before the bulletin."
- After: "0.0.130 published on 2026-10-08 ... The bulletin followed on 2026-12-01."
- Why: print the two dates. A regex for "about N weeks before" also hits five older lines that give a source's own duration, so none was added.

**Step that names a channel no source showed** (agent and MCP batch, Hermes Agent)
- Before: "update through the project's installer to 0.22.7 or later"
- After: "take 0.22.7 or later from the project's releases. PyPI's newest, 0.19.0, is inside the range."
- Why: no page read describes an installer.

**Count that contradicts the file's own table** (agent and MCP batch TL;DR)
- Before: "Six products have a fixed release. For two ... the registry package does not carry it."
- After: "Five have a fixed release on their registry."
- Why: seven rows, two without a registry release. Count from the table.

## 2026-12-01 (sweep review)

**Count that contradicts the file's own table** (cross-spawn, MCP batch, React Router)
- Before: "why five more releases followed" beside a table row listing six. "The other seven products have fixed releases" for eight products, one with no fix.
- After: "six more releases". "Seven products have fixed releases."
- Why: counted by eye. Count from the table in code. No regex matches this shape.

**Verb stronger than the source** (PyTables title, Coder)
- Before: "reading an attribute of an untrusted HDF5 file runs code" / "may go unnoticed"
- After: "can run code" / "can go unnoticed"
- Why: the record says "can execute" and the advisory says "can go unnoticed". Copy the source's modal verb.

**Scope wider than the advisory** (Milvus alert, PyTables prevention)
- Before: "Anyone who reaches Milvus port 9091" / "Treat HDF5 like pickle"
- After: "port 9091 on a Milvus MixCoord or standalone process" / "HDF5 files read through PyTables or pandas"

**The file's own suggestion under the vendor's name** (React Router, If you are affected)
- Before: "validate redirect destinations and limit path length at the proxy until you can."
- After: "the advisories give no workaround ... are this file's suggestions, not the vendor's."

## 2026-12-01 (sweep self-review)

**Hand-counted duration** (React2Shell update, MCP batch TL;DR)
- Before: "unpatched hosts were still being exploited eleven months after the fix" / "fixed releases between one and five months old"
- After: "still being exploited in November 2026" / "fixed releases, dated 2026-07-08 to 2026-10-23 on the registries"
- Why: the subtraction was done by hand. Print the dates. A regex for this shape hits 25 older lines, so none was added.

**Command literal from memory** (Coder advisory, Am I affected?)
- Before: a `curl` line with a session-token header name and two environment variables no fetched page showed.
- After: "the advisory suggests `GET /api/v2/users?q=role:owner` to list owners"
- Why: only the endpoint is on the vendor page. No regex matches this shape.

**Sentence that says nothing** (MCP batch, claw-code)
- Before: "The record's only description of a fix is absent."
- After: "The record names no fixed version."

## 2026-11-29 (sweep review)

**Detail credited to the wrong document** (PicoClaw and OpenHands advisories and alerts)
- Before: "the gateway then runs `exec`, file writes and cron jobs with no approval, per CVE-2026-138106"
- After: "the gateway then runs tools with no approval, per issue 3456, tracked as CVE-2026-138106. The issue tests `exec` and says file writes and cron command jobs share the gate."
- Why: the record says only "improper authorization". No regex matches this shape, so open the document each "per" names.

**"Had no" where the source says "could not find"** (PicoClaw advisory)
- Before: "The reporter wrote that the repository had no security policy or private reporting entry."
- After: "The reporter wrote that they could not find a `SECURITY.md` or a private reporting entry."

## 2026-11-29 (sweep self-review)

**Hand-counted duration** (LM Studio advisory, Prevention)
- Before: "This fix carried no vendor advisory for five months."
- After: "The vendor's notes for this fix say only "Security hardening"."
- Why: the subtraction was done by hand and the two dates are already in the TL;DR. No regex matches this shape.

**Cause credited where the source only cites** (Ollama advisory, Prevention)
- Before: "Rapid7 names `OLLAMA_HOST=0.0.0.0` as the setting that exposes the server."
- After: "Rapid7 cites `OLLAMA_HOST=0.0.0.0` as the setting teams typed."
- Why: the post mentions the setting in passing and does not call it the cause.

## 2026-11-28 (sweep review)

**Discovery date written as the event date** (easyDNS advisory and alert)
- Before: "someone logged in to its AWS account without authorisation on 2026-11-26 and used AWS keys that some customers had stored"
- After: "it learned on 2026-11-26 of an unauthorised login to its AWS account and of unauthorised use of some customers' AWS keys"
- Why: the post dates when the vendor became aware, and does not say one party did both. No regex matches this shape, so check each date's verb against the source's.

**Steps credited to an authority in words it does not use** (Azure API Management advisory)
- Before: "NSM's steps: 1. Rotate every token and secret stored in APIM, and every named value that holds one."
- After: "1. Rotate all tokens and secrets."
- Why: the added clause and a phrase from a second source sat under the authority's name. Keep each list to its own source.

**Advice that assumes where the fix landed** (Vast.ai advisory and alert)
- Before: "Hosts should confirm their daemon is current."
- After: "Hosts should ask Vast.ai whether their machines have the 2026-11-04 fix."
- Why: the write-up names no fixed daemon version and does not say the fix is in the daemon.

## 2026-11-27 (sweep review)

**"The vendor has not said" from a partial read** (1984 Hosting advisory and alert)
- Before: "Whether your data was reached is not known. The vendor has not said."
- After: "Whether your data was reached is not known. No vendor text read for this file says."
- Why: the status entry kept only its newest update and the vendor site was not opened. No regex matches this shape, so scope every "has not said" to the texts read.

**Example list widened** (Airflow advisory, Am I affected?)
- Before: "A Dag that feeds tickets, emails, web pages or documents to `@task.llm` or `@task.agent` meets the record's second case."
- After: "A Dag that feeds tickets or downloaded documents ... meets the record's second case. Emails and web pages are the same kind of input."
- Why: the record gives two examples, and the draft printed four as the record's.

**Condition dropped from a table cell** (reference MCP servers advisory)
- Before: "`git_show` can read objects from a second repository outside `--repository`, through a race."
- After: the same, plus "Needs a file-write tool on the same repository and a known object id."
- Why: the advisory states both conditions, and the cell read as if `git_show` alone were enough.

## 2026-11-26 (sweep review)

**Step the vendor does not give, written as an instruction** (Kiro Web alert, MCP batch, Rackspace Spot)
- Before: "It is fixed service-side. Review sessions from that window that read untrusted content."
- After: "It is fixed service-side and AWS asks for no action. As a caution, review sessions from that window."
- Why: the vendor asks for nothing, and the alert dropped that. No regex matches this shape, so mark each step that goes beyond the source.

**Example list read as a limit** (Kiro Web advisory)
- Before: 'Per the bulletin, the content could be "a repository file or a web page".'
- After: 'Per the bulletin, the content is anything the session read, "such as a repository file or a web page".'
- Why: the quotation cut "such as", which turned two examples into the whole scope.

**Verb stronger than the source** (Rackspace Spot title)
- Before: "intruders read Kubernetes Secrets and API tokens"
- After: "intruders gained access to Kubernetes Secrets"
- Why: the notification says they "could have read" them.

## 2026-11-25 (sweep review)

**Advice wider than the vendor's scope** (Todoist advisory, Am I affected?)
- Before: "You are exposed beyond Todoist if you ever wrote an API key, access token or recovery phrase into a task or comment."
- After: "If the email says your content matched the searches, treat every credential in your tasks and comments as read. Todoist says the searches covered one database shard."
- Why: "ever" covered every user, and the notice limits the searches to one shard and the emailed accounts. No regex matches this shape, so check each "if you ever" against the vendor's stated scope.

**Quotation closed where the source goes on** (T3 Code advisory)
- Before: 'Its description says: "T3 Code's analytics read ... at server boot."'
- After: 'Its description says T3 Code's analytics "read ... at server boot" and sent hashes of the ids it found.'
- Why: the source sentence continues, so the full stop inside the quotation marks was not the source's.

## 2026-11-24 (sweep review)

**One page's wording applied to six** (mcp-server-git advisory)
- Before: "The pages share one precondition. A repository with an attacker-written `.git` directory has to reach the disk through an archive, a CI artifact, a shared folder, a vendored tree or a copied workspace."
- After: "Five of the six pages name a delivery path. GHSA-pm7p-vphh-2cg7 lists an archive, a CI artifact, a shared folder, a vendored tree or a copied workspace. GHSA-8wv7-r664-7594 names no delivery path."
- Why: "share" was not checked page by page. No regex matches this shape, so attribute each condition to an id.

## 2026-11-23 (sweep self-review)

**Relative duration where two dates do the job** (LiteLLM advisory)
- Before: "The fixed version is eight weeks older than the advisory."
- After: "The fixed release predates the advisory. PyPI shows 1.103.0 uploaded 2026-09-27."
- Why: the reader needs the two dates, and the subtraction was done by hand. No regex matches this shape.

## 2026-11-22 (sweep self-review)

**Generalisation no source states** (Ghostscript advisory, Am I affected?)
- Before: "Many images install Ghostscript as a dependency of ImageMagick or a PDF tool."
- After: "List the packages in each image before assuming Ghostscript is absent. pwn.ai notes that the official Paperless-ngx image includes it."
- Why: "many" was not counted and no fetched page says it. No regex matches this shape, so check every quantifier against the fetched text.

## 2026-11-21 (sweep self-review)

**Instruction about paperwork** (MONAI Label advisory, If you are affected)
- Before: "Do not write "upgraded" in a ticket. There is no fixed release to upgrade to."
- After: "There is no fixed release to upgrade to."
- Why: the reader acts on the server, not on a ticket. Pattern `paperwork-aside-2026-11-21-monai`.

**Explanation the source does not give** (NLTK advisory)
- Before: "The 9.8 assumes the attacker supplies the argument, and most of the other 30 are denial of service or need local access."
- After: "Both paths in the critical advisory need a caller-supplied argument, and the database rates the other 30 high or moderate."
- Why: "assumes" and "most" were not counted or stated anywhere. No regex matches this shape.

## 2026-11-20 (sweep self-review)

**Sentence about the file's own history** (PHP advisory, Update)
- Before: "The first version of this file counted eight records and missed it."
- After: "This file listed eight records on 2026-11-19."
- Why: the reader needs the dated fact, not an account of the mistake. Pattern `file-version-meta`.

**Explanation the source does not give** (MCP batch, Jupyter rows)
- Before: "The two ratings differ because CVE-2026-77318 needs network reach to the server and CVE-2026-77359 needs only a web page."
- After: cut. The table prints each rating.
- Why: the vectors do not support the stated reason. No regex matches this shape, so check every "because" against the fetched text.

## 2026-11-17 (review)

**Aside about a source's business and independence** (Optimizely advisory, Sources)
- Before: "The reports draw on each other and on the same urlscan captures, and Report URI sells script monitoring, which its post promotes."
- After: cut. "Three researcher reports, read 2026-11-16. No vendor statement exists."
- Why: it tells the reader nothing to check or do, insinuates bias without evidence, and packs three ideas into one sentence.

**Note about this file's own reasoning** (Optimizely advisory, Prevention)
- Before: "Subresource Integrity cannot pin a snippet that the vendor rebuilds on every project change. This is this file's note, not the sources'."
- After: "Subresource Integrity cannot pin a snippet that the vendor rebuilds on every project change."

**Inference written as meta** (Fireworks advisory)
- Before: "This file reads it as the incident tracked here because the vendor, the data type and the 2026-11-03 disconnection fit, and that link is this file's inference."
- After: "No source ties the notice to this incident. The vendor, the data type and the 2026-11-03 disconnection match."

**Opener and moral** (Ray, Strapi, Next.js advisories)
- Before: "It is worth noting explicitly because ..." / "... and the lesson is the same: the CMS ..."
- After: state the fact. "Binding to localhost and checking the User-Agent do not stop an attacker who works through the victim's browser."

**Long alert with no citation** (`ALERTS.md`, median entry 96 words, 7 of 440 cited)
- Before: five or six sentences restating the advisory, no source link, the only link the `→` line.
- After: three sentences, at most 50 words, the primary source linked inline: "[Report URI](https://blog.report-uri.com/...) found attacker code in 188 Optimizely Web snippets from 178 organisations on 2026-11-16. ... Audit every project's Project JavaScript and rotate Optimizely credentials."

**Relative dates**
- Before: "last week", "today's three releases", "a month ago".
- After: the YYYY-MM-DD date or the month.
