---
type: entity
title: Non Regular Block Activity
description: Definition, scale, history, lag, interpretation, and source-listed peers for Non Regular Block Activity.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: non-regular-block-activity-57e526a26a8ccac2
  resource: ../sources/non-regular-block-activity-57e526a26a8ccac2.md
  title: Non Regular Block Activity — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Non Regular Block Activity
family: Non-regular trading
semantic_contract:
  meaning: 1 when Non Regular Volume ZScore 20D > 2; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.
  unit_scale: binary 0/1
  lookback_sessions: 20 trading observation(s)
  publication_lag_sessions: 1
---

# Non Regular Block Activity

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Non Regular Block Activity`. Family: [Non-regular trading](../concepts/non-regular-trading.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^non-regular-block-activity-57e526a26a8ccac2]

1 when Non Regular Volume ZScore 20D > 2; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^technical-feature-catalog-v1-1d2320657b931c88][^non-regular-block-activity-57e526a26a8ccac2]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | binary 0/1[^technical-feature-catalog-v1-1d2320657b931c88][^non-regular-block-activity-57e526a26a8ccac2] |
| History / parameters | 20 trading observation(s)[^technical-feature-catalog-v1-1d2320657b931c88][^non-regular-block-activity-57e526a26a8ccac2] |
| Publication lag (sessions) | 1[^technical-feature-catalog-v1-1d2320657b931c88][^non-regular-block-activity-57e526a26a8ccac2] |

## Interpretation and limitations

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^non-regular-block-activity-57e526a26a8ccac2]
- The condition is strictly greater than 2; equality does not activate the flag. This is a volume z-score flag, not evidence of a particular participant or trade direction.[^non-regular-block-activity-57e526a26a8ccac2]
- Keep non-regular activity separate from regular-session activity. Shares, standardized activity, and average trade size describe activity without identifying buying or selling direction.[^non-regular-block-activity-57e526a26a8ccac2]
- The catalog default shifts the entire generated result by 1 trading session, including combined flow/price features. The supplied pipeline output is already lagged; do not shift it again. Explicit metadata for a custom lag takes precedence.[^non-regular-block-activity-57e526a26a8ccac2]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^non-regular-block-activity-57e526a26a8ccac2]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^non-regular-block-activity-57e526a26a8ccac2]

- [Non Regular Volume ZScore 20D](non-regular-volume-zscore-20d.md) — source-listed peer.[^non-regular-block-activity-57e526a26a8ccac2]
- [Non Regular Volume Share 20D](non-regular-volume-share-20d.md) — source-listed peer.[^non-regular-block-activity-57e526a26a8ccac2]
- [Volume ZScore 20D](volume-zscore-20d.md) — source-listed peer.[^non-regular-block-activity-57e526a26a8ccac2]
- [Volume](volume.md) — source-listed peer.[^non-regular-block-activity-57e526a26a8ccac2]

### Explicitly named formula inputs

- [Non Regular Volume ZScore 20D](non-regular-volume-zscore-20d.md) — named in the definition.[^non-regular-block-activity-57e526a26a8ccac2]

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^non-regular-block-activity-57e526a26a8ccac2]: [Non Regular Block Activity — source card](../sources/non-regular-block-activity-57e526a26a8ccac2.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

