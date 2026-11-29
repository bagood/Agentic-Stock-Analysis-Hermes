---
type: entity
title: Crossover CMF
description: Definition, scale, history, lag, interpretation, and source-listed peers for Crossover CMF.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: crossover-cmf-69b98fb86d48d1d1
  resource: ../sources/crossover-cmf-69b98fb86d48d1d1.md
  title: Crossover CMF — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Crossover CMF
family: Chaikin Money Flow
semantic_contract:
  meaning: 1 when CMF(t-1)*CMF(t) <= 0 (includes touching zero); 0 otherwise. Generator comparisons can yield 0 during underlying
    warmup.
  unit_scale: binary 0/1
  lookback_sessions: 20; crossover adds previous observation
  publication_lag_sessions: 0
---

# Crossover CMF

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Crossover CMF`. Family: [Chaikin Money Flow](../concepts/chaikin-money-flow.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^crossover-cmf-69b98fb86d48d1d1]

1 when CMF(t-1)*CMF(t) <= 0 (includes touching zero); 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^technical-feature-catalog-v1-1d2320657b931c88][^crossover-cmf-69b98fb86d48d1d1]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | binary 0/1[^technical-feature-catalog-v1-1d2320657b931c88][^crossover-cmf-69b98fb86d48d1d1] |
| History / parameters | 20; crossover adds previous observation[^technical-feature-catalog-v1-1d2320657b931c88][^crossover-cmf-69b98fb86d48d1d1] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^crossover-cmf-69b98fb86d48d1d1] |

## Interpretation and limitations

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^crossover-cmf-69b98fb86d48d1d1]
- The comparison includes touching zero. Do not describe every active value as a strict sign crossing.[^crossover-cmf-69b98fb86d48d1d1]
- Distinguish CMF level, change, threshold flags, and zero-touch/crossover events. A crossover event alone does not specify its direction.[^crossover-cmf-69b98fb86d48d1d1]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^crossover-cmf-69b98fb86d48d1d1]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^crossover-cmf-69b98fb86d48d1d1]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^crossover-cmf-69b98fb86d48d1d1]

- [CMF Value](cmf-value.md) — source-listed peer.[^crossover-cmf-69b98fb86d48d1d1]
- [CMF Change 5D](cmf-change-5d.md) — source-listed peer.[^crossover-cmf-69b98fb86d48d1d1]
- [Strong Negative CMF](strong-negative-cmf.md) — source-listed peer.[^crossover-cmf-69b98fb86d48d1d1]
- [Strong Positive CMF](strong-positive-cmf.md) — source-listed peer.[^crossover-cmf-69b98fb86d48d1d1]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^crossover-cmf-69b98fb86d48d1d1]: [Crossover CMF — source card](../sources/crossover-cmf-69b98fb86d48d1d1.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

