---
type: entity
title: MACD Non-Near 0 Negative
description: Definition, scale, history, lag, interpretation, and source-listed peers for MACD Non-Near 0 Negative.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: macd-non-near-0-negative-946008fa57c20050
  resource: ../sources/macd-non-near-0-negative-946008fa57c20050.md
  title: MACD Non-Near 0 Negative — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: MACD Non-Near 0 Negative
family: MACD
semantic_contract:
  meaning: 1 when raw histogram <= -threshold; threshold is median absolute raw MACD histogram over last 50 rows, min 10,
    falling back to expanding median; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.
  unit_scale: binary 0/1
  lookback_sessions: 12/26/9 EMA plus 50-row rolling/expanding threshold
  publication_lag_sessions: 0
---

# MACD Non-Near 0 Negative

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `MACD Non-Near 0 Negative`. Family: [MACD](../concepts/macd.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^macd-non-near-0-negative-946008fa57c20050]

1 when raw histogram <= -threshold; threshold is median absolute raw MACD histogram over last 50 rows, min 10, falling back to expanding median; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^technical-feature-catalog-v1-1d2320657b931c88][^macd-non-near-0-negative-946008fa57c20050]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | binary 0/1[^technical-feature-catalog-v1-1d2320657b931c88][^macd-non-near-0-negative-946008fa57c20050] |
| History / parameters | 12/26/9 EMA plus 50-row rolling/expanding threshold[^technical-feature-catalog-v1-1d2320657b931c88][^macd-non-near-0-negative-946008fa57c20050] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^macd-non-near-0-negative-946008fa57c20050] |

## Interpretation and limitations

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^macd-non-near-0-negative-946008fa57c20050]
- Distinguish MACD level, signal, histogram, and histogram change. The Near 0 flags use an adaptive raw-histogram threshold, not a fixed threshold on the normalized Percent fields.[^macd-non-near-0-negative-946008fa57c20050]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^macd-non-near-0-negative-946008fa57c20050]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^macd-non-near-0-negative-946008fa57c20050]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^macd-non-near-0-negative-946008fa57c20050]

- [MACD Histogram Percent](macd-histogram-percent.md) — source-listed peer.[^macd-non-near-0-negative-946008fa57c20050]
- [MACD Near 0](macd-near-0.md) — source-listed peer.[^macd-non-near-0-negative-946008fa57c20050]
- [MACD Non-Near 0 Positive](macd-non-near-0-positive.md) — source-listed peer.[^macd-non-near-0-negative-946008fa57c20050]
- [MACD Histogram Change 5D](macd-histogram-change-5d.md) — source-listed peer.[^macd-non-near-0-negative-946008fa57c20050]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^macd-non-near-0-negative-946008fa57c20050]: [MACD Non-Near 0 Negative — source card](../sources/macd-non-near-0-negative-946008fa57c20050.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

