---
id: 2026-12-aws-bulletins-december-17-18-loom-cross-group-access-lambda-deploy-action-credential-disclosure-djl-model-loading
title: "AWS bulletins of 2026-12-17 and 2026-12-18: Loom cross-group access (five CVEs), Lambda Deploy GitHub Action credential disclosure, DJL model loading"
date_disclosed: 2026-12-17
last_updated: 2026-12-19
severity: high
status: patched
ecosystems: [aws, github-actions, maven, agent-platform]
tools_affected: ["Loom for AWS (awslabs/loom) before 1.10.6", "aws-actions/aws-lambda-deploy before 1.2.0", "Deep Java Library ai.djl:api before 0.37.0"]
tags: [cve, aws, vendor-bulletin, agent-platform, authorization, tool-server-keys, github-actions, ci-cd, credential-disclosure, model-loading, ssrf]
---

## TL;DR

[AWS bulletin 2026-230-AWS](https://aws.amazon.com/security/security-bulletins/2026-230-aws/) lists five flaws in Loom for AWS, an agent platform. Four let an authenticated user reach other resource groups, tool server keys or super administrator permissions. AWS says "upgrading alone does not complete remediation" for Loom 1.10.6. [Bulletin 2026-234-AWS](https://aws.amazon.com/security/security-bulletins/2026-234-aws/) says the Lambda Deploy GitHub Action before 1.2.0 could disclose the deployment role's credentials or the checkout token. Upgrade all three and follow the Loom steps below.

## What happened

All nine records are from the Amazon CNA. The Loom records are dated 2026-12-17 and the other four 2026-12-18.

| CVE | Bulletin | Product and range | CNA scores (3.1, 4.0) | Fixed version |
|---|---|---|---|---|
| [CVE-2026-152674](https://cveawg.mitre.org/api/cve/CVE-2026-152674) | [2026-230-AWS](https://aws.amazon.com/security/security-bulletins/2026-230-aws/) | Loom before 1.8.2 | 7.2, 8.6 | 1.8.2 |
| [CVE-2026-152992](https://cveawg.mitre.org/api/cve/CVE-2026-152992) | 2026-230-AWS | Loom before 1.8.5 | 7.2, 8.6 | 1.8.5 |
| [CVE-2026-152996](https://cveawg.mitre.org/api/cve/CVE-2026-152996) | 2026-230-AWS | Loom before 1.9.0 | 8.1, 8.3 | 1.9.0 |
| [CVE-2026-152993](https://cveawg.mitre.org/api/cve/CVE-2026-152993) | 2026-230-AWS | Loom before 1.10.5 | 7.6, 8.3 | 1.10.5 |
| [CVE-2026-152994](https://cveawg.mitre.org/api/cve/CVE-2026-152994) | 2026-230-AWS | Loom before 1.10.6 | 8.1, 8.3 | 1.10.6 |
| [CVE-2026-155687](https://cveawg.mitre.org/api/cve/CVE-2026-155687) | [2026-234-AWS](https://aws.amazon.com/security/security-bulletins/2026-234-aws/) | `aws-actions/aws-lambda-deploy` before 1.2.0 | 7.7, 8.3 | 1.2.0 |
| [CVE-2026-155688](https://cveawg.mitre.org/api/cve/CVE-2026-155688) | 2026-234-AWS | `aws-actions/aws-lambda-deploy` before 1.2.0 | 6.3, 7.0 | 1.2.0 |
| [CVE-2026-155221](https://cveawg.mitre.org/api/cve/CVE-2026-155221) | [2026-233-AWS](https://aws.amazon.com/security/security-bulletins/2026-233-aws/) | DJL before 0.37.0 | 9.8, 9.3 | 0.37.0 |
| [CVE-2026-155222](https://cveawg.mitre.org/api/cve/CVE-2026-155222) | 2026-233-AWS | DJL before 0.37.0 | 5.8, 6.9 | 0.37.0 |

This file rates the batch `high`. Four of the five Loom flaws need an authenticated Loom user. CVE-2026-152996 needs a third party who controls a registered discovery document. The 9.8 on CVE-2026-155221 applies to an application that loads a model package an attacker controls.

Loom for AWS. The bulletin describes Loom as a platform customers deploy in their own AWS accounts "to build, run and govern AI agents, tool servers and their credentials across resource groups". Its five entries say:

- CVE-2026-152674. A security administrator could create an identity provider configuration "that grants them super administrator permissions over the deployment".
- CVE-2026-152992. Routes for group-scoped resources "did not check whether the caller belonged to the resource's group". An authenticated user could read another group's conversations, change its agents and tool servers, and overwrite its credential providers.
- CVE-2026-152993. A user with tool server write permissions could "obtain, overwrite or delete another resource group's tool server administrator API key".
- CVE-2026-152994. An authenticated user could gain super administrator permissions, "send stored credentials and users' linked tokens to a host they choose", change another group's agent instructions, or "run tools without a required approval".
- CVE-2026-152996. A third party who controls the discovery document of a registered authorizer or identity provider could run script in another user's browser session during sign-in or account linking.

The [Loom releases page](https://github.com/awslabs/loom/releases), read 2026-12-19, lists v1.10.6 on 02 Dec and v1.10.7 on 17 Dec. The page prints no year.

Lambda Deploy GitHub Action. CVE-2026-155687 lets "an actor who can add files to the artifact directory" obtain the deployment role's temporary AWS credentials through a symbolic link that points outside the directory. CVE-2026-155688 lets "an authenticated remote user with read access to the Lambda function" obtain the GitHub token stored by the checkout step. It affects workflows whose artifact directory contains a Git checkout. The [releases page](https://github.com/aws-actions/aws-lambda-deploy/releases) lists v1.2.0 on 17 Dec.

Deep Java Library. CVE-2026-155221: loading a model package that bundles Java source files "might allow an actor who controls the package to run arbitrary code in the process that loads the model". Version 0.37.0 disables compilation of bundled sources by default. CVE-2026-155222: an actor who controls an artifact URL might send requests to non-public destinations, "including the cloud instance metadata service". Maven Central dates the [`ai.djl:api` 0.37.0 POM](https://repo1.maven.org/maven2/ai/djl/api/0.37.0/api-0.37.0.pom) 2026-09-04.

The bulletin index, read 2026-12-19, also listed bulletins on FreeRTOS-Plus-TCP and aws-c-mqtt. Those pages were not opened.

## Am I affected?

- You deployed Loom for AWS at a version before 1.10.6. Deployments with more than one resource group are the ones the cross-group flaws reach.
- A workflow uses `aws-actions/aws-lambda-deploy` at a version before 1.2.0:

```bash
grep -rnE 'aws-actions/aws-lambda-deploy@' .github/workflows/
```

- A Java service depends on `ai.djl:api` before 0.37.0 and loads model packages or model URLs that someone else can choose:

```bash
mvn dependency:tree | grep 'ai.djl'
```

## If you are affected

Loom. Upgrade to 1.10.6 or later, then follow the bulletin:

1. Deploy the 1.10.6 backend CloudFormation stack as well as the application.
2. Run `python -m scripts.tag_agent_secrets --apply` from the backend directory.
3. Redeploy the agent IAM role stacks. AWS says deploying the role stacks before step 2 "prevents agents from reading their own model provider API keys".
4. Redeploy Strands agents and agents that use approval policies.
5. Rotate identity provider, authorizer, remote agent and tool server client secrets, per-user tool server keys, tool server administrator API keys and agent model provider API keys. Revoke linked users' refresh tokens.
6. This step applies if you ran a version before 1.8.5 with more than one resource group. Review other groups' agents, tool servers, remote agents, authorizers, security roles and credential providers "for changes they did not make, especially endpoint and discovery URLs".

AWS gives no workaround for CVE-2026-152992 or CVE-2026-152994.

Lambda Deploy GitHub Action. Upgrade to 1.2.0. The release notes say a deployment now fails if the artifact directory holds a symbolic link that points outside it. If you cannot upgrade, AWS gives one workaround per flaw. For CVE-2026-155687, check before deploying that the artifact directory holds no symbolic links that point outside it. For CVE-2026-155688, deploy a build output directory that does not contain a Git checkout, or set `persist-credentials` to `false` on the checkout step.

DJL. Upgrade `ai.djl:api` to 0.37.0. AWS adds that applications "should not pass untrusted URLs to the model-loading API, because file URLs passed to it are still accepted". On EC2, the bulletin says to require IMDSv2. If you run djl-serving, do not expose its management API to untrusted networks.

## Prevention

- Pin third-party actions to a commit SHA and set `persist-credentials: false` on checkout steps that feed a packaging step.
- Load model packages only from sources you control.
- See [CI/CD hardening](../prevention/ci-cd-hardening.md) and [credential hygiene](../prevention/credential-hygiene.md).

## Sources

- [AWS security bulletin 2026-230-AWS](https://aws.amazon.com/security/security-bulletins/2026-230-aws/), 2026-12-17, read 2026-12-19. Single source: the vendor.
- [AWS security bulletin 2026-233-AWS](https://aws.amazon.com/security/security-bulletins/2026-233-aws/), 2026-12-18, read 2026-12-19.
- [AWS security bulletin 2026-234-AWS](https://aws.amazon.com/security/security-bulletins/2026-234-aws/), 2026-12-18, read 2026-12-19.
- The nine CVE records linked in the table, read from CVE Services on 2026-12-19. Scores are the Amazon CNA's.
- [awslabs/loom releases](https://github.com/awslabs/loom/releases) and [aws-actions/aws-lambda-deploy releases](https://github.com/aws-actions/aws-lambda-deploy/releases), read through a summarizing fetch on 2026-12-19.
- [Maven Central, `ai.djl:api` 0.37.0 POM](https://repo1.maven.org/maven2/ai/djl/api/0.37.0/api-0.37.0.pom), `last-modified` header read 2026-12-19.
- [AWS security bulletin index](https://aws.amazon.com/security/security-bulletins/), read 2026-12-19. Where the sweep found the three bulletins.
- Not opened: the GitHub advisory pages the bulletins reference.
