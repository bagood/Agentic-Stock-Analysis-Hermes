---
type: concept
title: Feature methodology, units and availability
description: Calculation conventions, historical dependencies, emitted-row lag, warmup, and missingness.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:02:32Z'
source_count: 2
sources:
- id: readme-5797f994a447dff6
  resource: ../sources/readme-5797f994a447dff6.md
  title: Technical feature knowledge base — guide source
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
---

# Feature methodology, units and availability

<!-- BEGIN GENERATED -->
## Documented calculation principles

Each catalog feature has four semantic fields: definition/formula/condition, unit_scale, lookback_sessions and publication_lag_sessions. The records do not supply a universal full backend algorithm.[^technical-feature-catalog-v1-1d2320657b931c88] Exact-name selection keeps different lookbacks and scales distinct.[^readme-5797f994a447dff6]

| Measurement | Interpretation contract |
|---|---|
| Decimal ratio/return | 0.02 means 2%; retain numerator and denominator |
| PVO | Percentage-point outputs: 2 means 2% |
| RSI change | RSI point subtraction, despite Rate of Change in its name |
| Log return | Natural log; simple return is exp(value)-1 |
| zscore | Rolling population standard deviation, ddof=0; zero denominator yields null |
| Typical price | (High + Low + Close)/3 |
| Channel Percent B | May exceed 0..1; do not clamp |
| Stochastic J and spread | Not confined to K/D's 0..100 range |

These conventions and distinctions are stated in the guide and preserved by the catalog.[^readme-5797f994a447dff6][^technical-feature-catalog-v1-1d2320657b931c88]

## Historical dependencies and temporal availability

Lookbacks count trading observations, not calendar days or forecast sessions. Current rows are included unless prior rows are explicit. Recursive EMAs and smoothing need older history; cumulative ADL/OBV depend on accumulated observations. A nominal lookback is not a convergence warmup guarantee.[^readme-5797f994a447dff6]

Foreign and non-regular features default to publication lag 1. The entire result is shifted, including combined flow/price measures. Emitted values are already lagged: interpret them on the emitted row and do not shift them again. Explicit custom-lag metadata takes precedence. A lag of 0 does not prove freshness or bar completion.[^readme-5797f994a447dff6][^technical-feature-catalog-v1-1d2320657b931c88]

> Synthesis: For descriptive analysis, retain the supplied output's row date. For a decision-time query, establish when that row was available from actual delivery timestamps and task metadata. If recomputing an unlagged formula from raw history, apply the declared lag once to the complete result, using verified session ordering; do not independently shift components or backdate an emitted result. Missing calendar/session evidence prevents a claim of point-in-time correctness.

## Missingness and reconstruction limits

Null, zero and omitted fields differ. A binary zero can reflect an unavailable warmup comparison; no blanket zero-fill is valid. Do not reconstruct absent indicators from insufficient history or infer a sustained trajectory from a single observation.[^readme-5797f994a447dff6][^technical-feature-catalog-v1-1d2320657b931c88]

> Synthesis: Keep a per-feature non-null count and invalid-conversion count beside statistics. Distinguish algorithmic lookback, extra difference/prior-state rows, convergence history, publication lag and the analysis window. Consult [individual contracts](../entities/index.md), [schema gaps](dataset-schema.md) and [Pandas recommendations](schema-aware-analysis.md) before computing.

[^readme-5797f994a447dff6]: [Technical feature knowledge base — guide source](../sources/readme-5797f994a447dff6.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

