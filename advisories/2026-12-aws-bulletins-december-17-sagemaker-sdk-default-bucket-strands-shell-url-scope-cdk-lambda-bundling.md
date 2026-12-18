---
id: 2026-12-aws-bulletins-december-17-sagemaker-sdk-default-bucket-strands-shell-url-scope-cdk-lambda-bundling
title: "AWS bulletins of 2026-12-17: SageMaker Python SDK unverified default bucket ownership (CVE-2026-149929), Strands Shell URL scope bypasses, CDK Lambda bundling command injection"
date_disclosed: 2026-12-17
date_fixed: 2026-12-02
last_updated: 2026-12-18
severity: high
status: patched
ecosystems: [aws, pypi, npm, sagemaker, cdk]
tools_affected: ["sagemaker (PyPI) 3.1.0 to below 3.22.1", "strands-shell (PyPI) and @strands-agents/shell (npm) before 0.7.2", "@aws-cdk/aws-lambda-go-alpha before 2.269.0-alpha.0", "@aws-cdk/aws-lambda-python-alpha before 2.267.0-alpha.0"]
tags: [cve, aws, vendor-bulletin, sagemaker, bucket-squatting, strands, agent-tools, credential-scope, cdk, command-injection]
---

## TL;DR

AWS published three bulletins on 2026-12-17 for tools that agents and generated infrastructure code use. [Bulletin 2026-228-AWS](https://aws.amazon.com/security/security-bulletins/2026-228-aws/) says the SageMaker Python SDK used a predictable default S3 bucket name without checking who owns the bucket. A remote actor who creates it first "could receive customer training data and replace model artifacts". Upgrade `sagemaker` to 3.22.1 or later, Strands Shell to 0.7.2 or later, and the two CDK Lambda alpha modules to the versions below. The registries date every fixed version before the bulletins.

## What happened

All five records were published on 2026-12-17 by the Amazon CNA.

| CVE | Bulletin | Product and range | CNA scores (3.1, 4.0) | Fixed version, registry date |
|---|---|---|---|---|
| [CVE-2026-149929](https://cveawg.mitre.org/api/cve/CVE-2026-149929) | [2026-228-AWS](https://aws.amazon.com/security/security-bulletins/2026-228-aws/) | `sagemaker` 3.1.0 to below 3.22.1 | 7.5, 8.9 | 3.22.1, PyPI 2026-09-18 |
| [CVE-2026-150292](https://cveawg.mitre.org/api/cve/CVE-2026-150292) | [2026-229-AWS](https://aws.amazon.com/security/security-bulletins/2026-229-aws/) | Strands Shell 0.1.0 to below 0.7.2 | 8.2, 6.2 | 0.7.2, PyPI and npm 2026-12-02 |
| [CVE-2026-150370](https://cveawg.mitre.org/api/cve/CVE-2026-150370) | 2026-229-AWS | Strands Shell 0.1.0 to below 0.7.2 | 7.4, 4.8 | 0.7.2, PyPI and npm 2026-12-02 |
| [CVE-2026-151627](https://cveawg.mitre.org/api/cve/CVE-2026-151627) | [2026-226-AWS](https://aws.amazon.com/security/security-bulletins/2026-226-aws/) | `@aws-cdk/aws-lambda-go-alpha` below 2.269.0-alpha.0 | 7.3, 7.0 | 2.269.0-alpha.0, npm 2026-09-10 |
| [CVE-2026-151628](https://cveawg.mitre.org/api/cve/CVE-2026-151628) | 2026-226-AWS | `@aws-cdk/aws-lambda-python-alpha` below 2.267.0-alpha.0 | 6.1, 5.2 | 2.267.0-alpha.0, npm 2026-08-27 |

SageMaker Python SDK. The bulletin says the issue is in "the training and AI Registry workflows". The actor has to create the bucket "before the customer first uses it in a region".

Strands Shell. The bulletin describes an application that configures a credential for a URL path prefix. In that case "an actor who can influence the URLs an agent requests could cause that credential to be attached to requests for other paths on the same origin" (CVE-2026-150292). With a path-scoped allowlist entry for a private destination, the same actor "could reach other paths on that destination" (CVE-2026-150370).

AWS CDK. The bulletin says an actor who can influence construct property values "might be able to run arbitrary commands". The CVE records say CVE-2026-151627 is command injection in `GoFunction` bundling "via crafted inputs to the construct function calls". CVE-2026-151628 is in `PythonFunction` Docker bundling, for "an actor who can influence construct property values", through asset exclusion patterns or the output path suffix.

The bulletin index, read 2026-12-18, also listed bulletins on aws-c-mqtt (CVE-2026-154223) and aws-smithy-http-server (CVE-2026-152764) for the same day. Those pages were not opened.

## Am I affected?

- `sagemaker` from 3.1.0 to below 3.22.1 is installed anywhere you run training, AI Registry or MLflow workflows, and you rely on the SDK's default bucket.
- An application or agent uses Strands Shell below 0.7.2 with a path-scoped credential rule or a path-scoped allowlist entry for a private destination. A bundled copy counts.
- A CDK app uses `GoFunction` from `@aws-cdk/aws-lambda-go-alpha` below 2.269.0-alpha.0, or `PythonFunction` from `@aws-cdk/aws-lambda-python-alpha` below 2.267.0-alpha.0, with construct properties that come from input you do not control.

## If you are affected

1. Upgrade `sagemaker` to 3.22.1 or later. The bulletin also says to "confirm that your account owns the default SageMaker bucket in each region" you use. Do that check whether or not you can upgrade today.
2. If a default bucket in a region is not yours, treat training data sent there as exposed and model artifacts read from there as untrusted. The bulletin does not give that step.
3. Upgrade Strands Shell to 0.7.2 or later and redeploy applications that bundle it. Until then, the bulletin says to remove path-scoped credential rules and the allowlist exceptions for the private destination, then recreate Shell instances. It says a host-wide allowlist entry "is not a workaround".
4. Upgrade the CDK modules. The bulletin says users who suspect tampered build output "should also delete the cdk.out directory, re-synthesize, and redeploy".

## Prevention

- Create and name your own S3 buckets for training data and artifacts, and pass them to the SDK explicitly.
- Scope agent credentials by host, and keep hosts that hold secrets off an agent's allowlist unless a task needs them.
- Do not pass values from tickets, pull requests or model output into CDK construct properties.
- Earlier AWS bulletins: [December 15 and 16](2026-12-aws-bulletins-december-15-16-kiro-crew-sandbox-escape-kiro-cli-tar-approval-loom-aws-cli-amplify.md).

## Sources

- [AWS security bulletin index](https://aws.amazon.com/security/security-bulletins/), read 2026-12-18.
- AWS bulletins [2026-226-AWS](https://aws.amazon.com/security/security-bulletins/2026-226-aws/), [2026-228-AWS](https://aws.amazon.com/security/security-bulletins/2026-228-aws/) and [2026-229-AWS](https://aws.amazon.com/security/security-bulletins/2026-229-aws/), read 2026-12-18.
- CVE Services records for the five ids (CNA: Amazon), published 2026-12-17, read 2026-12-18.
- PyPI simple index for `sagemaker` and `strands-shell`, and the npm registry `time` field for `@strands-agents/shell` and the two CDK modules, read 2026-12-18.
- The vendor advisory pages on GitHub that the records reference were not opened. Single source: the vendor.
