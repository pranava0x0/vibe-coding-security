---
id: 2026-12-mlflow-eight-zdi-advisories-model-loading-code-execution-opt-in-setting-in-3-18-0
title: "MLflow: eight ZDI advisories on code execution when loading a model; 3.18.0 adds a refusal setting that is off by default"
date_disclosed: 2026-12-07
last_updated: 2026-12-08
severity: high
status: mitigated
ecosystems: [pypi, mlflow, python, ml]
tools_affected: ["MLflow below 3.18.0", "MLflow 3.18.0 without `MLFLOW_ALLOW_MODEL_CODE_EXECUTION=false`", "notebooks, CI jobs and coding agents that load MLflow models from a registry, a shared bucket or a download"]
tags: [mlflow, model-loading, code-execution, zdi, opt-in-fix, untrusted-model, pypi]
---

## TL;DR

[ZDI published eight MLflow advisories](https://www.zerodayinitiative.com/advisories/ZDI-26-1201/) on 2026-12-07, ZDI-26-1201 to ZDI-26-1208, each scored 7.8. Each says loading a crafted model can run code in the loading process. The mitigation text on the pages says to upgrade to MLflow 3.18.0 and set `MLFLOW_ALLOW_MODEL_CODE_EXECUTION=false`. [MLflow's documentation](https://mlflow.org/docs/latest/ml/tracking/pickle-free-models/) says "The default is true for backward compatibility", so upgrading alone changes nothing. Load only models from sources you trust.

## What happened

The index row for each advisory was read on 2026-12-08. All eight pages were fetched for their title, CVE id, pull request link, report date and credit. The mitigation text was read in full on ZDI-26-1201 and ZDI-26-1208.

| ZDI id | CVE id on the page | Loader named in the title | MLflow pull request linked | Reported to vendor |
|---|---|---|---|---|
| ZDI-26-1201 | CVE-2026-133997 | PyFunc `loader_module` | 27000 | 2026-03-25 |
| ZDI-26-1202 | CVE-2026-133998 | LlamaIndex `load_model` | 27231 | 2026-04-15 |
| ZDI-26-1203 | CVE-2026-133999 | PyFunc `_load_context_model_and_signature` | 27000 | 2026-04-15 |
| ZDI-26-1204 | CVE-2026-134000 | Spark `_load_spark_connect_model` | 27000 | 2026-04-15 |
| ZDI-26-1205 | CVE-2026-134001 | TensorFlow `keras_module` | 27000 | 2026-03-30 |
| ZDI-26-1206 | CVE-2026-134002 | TensorFlow `keras_module` | 27000 | 2026-03-30 |
| ZDI-26-1207 | CVE-2026-134003 | XGBoost `model_class` | 27000 | 2026-03-30 |
| ZDI-26-1208 | CVE-2026-134004 | PyTorch `pickle_module_info` | 26863 | 2026-03-30 |

Every row scores 7.8 with the vector `AV:L/AC:L/PR:N/UI:R`. Each page says the target "must open a malicious file". ZDI credits Mat Powell of its own team on five pages. The other three credit the handle @kiddo_pwn, as Bongeun Koo on one page and Ben Koo on two.

CVE Services returned `CVE_RECORD_DNE` for CVE-2026-133997, CVE-2026-133998, CVE-2026-134000 and CVE-2026-134004 on 2026-12-08. The other four ids were not queried. Scanners keyed on CVE records do not flag these yet.

### What 3.18.0 does

PyPI shows `mlflow` 3.18.0 uploaded on 2026-11-03. It was the newest release on 2026-12-08.

MLflow's documentation says `MLFLOW_ALLOW_MODEL_CODE_EXECUTION` "was introduced in MLflow 3.18.0" and that with the value `false` MLflow raises an error instead of loading:

- any model loaded with `mlflow.pyfunc.load_model()`, including Spark UDFs and `mlflow models serve`
- a model saved with pickle or cloudpickle
- a model logged with a code directory
- a Models From Code model
- a model stored inside a directory on the Python path
- a Transformers model with a custom architecture or component
- a LlamaIndex model whose saved Settings name objects such as an LLM or embedding model

The same page says: "In Databricks Runtime and Databricks Model Serving, these checks are skipped". The setting does not protect loads there.

The documentation says the older `MLFLOW_ALLOW_PICKLE_DESERIALIZATION=false` "refuses only pickle and cloudpickle models". The ZDI mitigation text says that setting "does not cover this issue".

The three linked pull requests were not opened.

## Am I affected?

- Any MLflow version is in scope when a process loads a model that someone else could have written.
- `pip show mlflow` gives the version. Below 3.18.0 the refusal setting does not exist.
- On 3.18.0, check the environment of every process that loads models. The setting is per process and defaults to allowing model code.
- An agent that downloads a model and calls a load function to inspect it meets the condition on the ZDI pages.

## If you are affected

1. Upgrade to MLflow 3.18.0 or later.
2. Set `MLFLOW_ALLOW_MODEL_CODE_EXECUTION=false` in every process that loads models you do not fully trust. This is the ZDI mitigation text's instruction.
3. Expect PyFunc loads to fail under the setting. The documentation says to load models that do not run code with their flavor's own function, such as `mlflow.pytorch.load_model()`.
4. If an untrusted model was loaded on a host that holds credentials, rotate them. See [if your local AI agent was exploited](../playbooks/if-your-local-ai-agent-was-exploited.md).

## Prevention

- Treat a model directory as code. Review who can write to the registry or bucket a loader reads from.
- Load third-party models in a container with no cloud credentials and no network. See [agent sandboxing](../prevention/agent-sandboxing.md).

## Sources

- ZDI advisories [ZDI-26-1201](https://www.zerodayinitiative.com/advisories/ZDI-26-1201/), [ZDI-26-1202](https://www.zerodayinitiative.com/advisories/ZDI-26-1202/), [ZDI-26-1203](https://www.zerodayinitiative.com/advisories/ZDI-26-1203/), [ZDI-26-1204](https://www.zerodayinitiative.com/advisories/ZDI-26-1204/), [ZDI-26-1205](https://www.zerodayinitiative.com/advisories/ZDI-26-1205/), [ZDI-26-1206](https://www.zerodayinitiative.com/advisories/ZDI-26-1206/), [ZDI-26-1207](https://www.zerodayinitiative.com/advisories/ZDI-26-1207/) and [ZDI-26-1208](https://www.zerodayinitiative.com/advisories/ZDI-26-1208/), all 2026-12-07.
- [ZDI published advisories index](https://www.zerodayinitiative.com/advisories/published/), read 2026-12-08, for scores and vectors.
- [MLflow documentation: pickle-free models](https://mlflow.org/docs/latest/ml/tracking/pickle-free-models/), read 2026-12-08. The setting, its default and what it refuses.
- PyPI simple index for `mlflow`, read 2026-12-08.
- `cveawg.mitre.org`, four ids queried on 2026-12-08, all `CVE_RECORD_DNE`.
- Earlier MLflow file in this corpus: [the webhook SSRF and authorization batch](2026-08-mlflow-webhook-ssrf-authz-batch.md).
