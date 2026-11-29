---
type: source
title: Non Regular Block Activity — source card
description: 'Reference card for Non Regular Block Activity: definition, scale, history, availability, and interpretation.'
source_id: non-regular-block-activity-57e526a26a8ccac2
corpus: technical-features
original_path: features/non-regular-block-activity.md
raw_file: raw/non-regular-block-activity-57e526a26a8ccac2/features/non-regular-block-activity.md
content_sha256: 9f8eda4507deb4af8fa9bd5293038bd2dcd2e6a62202578c82d2b1d40f9015f1
created: '2026-11-14T01:54:34Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T01:59:03Z'
coverage:
  complete: true
  total_lines: 36
  ranges:
  - - 1
    - 36
limitations:
- The card contains interpretation context, not observed market-data values or a complete backend implementation.
entities:
- entities/non-regular-block-activity.md
concepts:
- concepts/non-regular-trading.md
sources:
- id: non-regular-block-activity-57e526a26a8ccac2
  resource: ../../raw/non-regular-block-activity-57e526a26a8ccac2/features/non-regular-block-activity.md
  title: features/non-regular-block-activity.md
---

# Non Regular Block Activity — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Non Regular Block Activity**, in the **Non-regular trading** navigation family, as: 1 when Non Regular Volume ZScore 20D > 2; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^non-regular-block-activity-57e526a26a8ccac2]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^non-regular-block-activity-57e526a26a8ccac2] |
| Historical observations / parameters | 20 trading observation(s)[^non-regular-block-activity-57e526a26a8ccac2] |
| Publication lag (sessions) | 1[^non-regular-block-activity-57e526a26a8ccac2] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^non-regular-block-activity-57e526a26a8ccac2]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^non-regular-block-activity-57e526a26a8ccac2]
- The condition is strictly greater than 2; equality does not activate the flag. This is a volume z-score flag, not evidence of a particular participant or trade direction.[^non-regular-block-activity-57e526a26a8ccac2]
- Keep non-regular activity separate from regular-session activity. Shares, standardized activity, and average trade size describe activity without identifying buying or selling direction.[^non-regular-block-activity-57e526a26a8ccac2]
- The catalog default shifts the entire generated result by 1 trading session, including combined flow/price features. The supplied pipeline output is already lagged; do not shift it again. Explicit metadata for a custom lag takes precedence.[^non-regular-block-activity-57e526a26a8ccac2]

## Connections

- [Non Regular Block Activity](../entities/non-regular-block-activity.md) — canonical feature documentation.
- [Non-regular trading](../concepts/non-regular-trading.md) — family interpretation and related measurements.
- [Non Regular Volume ZScore 20D](non-regular-volume-zscore-20d-064134bd57176dd3.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^non-regular-block-activity-57e526a26a8ccac2]
- [Non Regular Volume Share 20D](non-regular-volume-share-20d-43f60a56df7a7d9d.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^non-regular-block-activity-57e526a26a8ccac2]
- [Volume ZScore 20D](volume-zscore-20d-e673609330670838.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^non-regular-block-activity-57e526a26a8ccac2]
- [Volume](volume-2680fdb2783b68cc.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^non-regular-block-activity-57e526a26a8ccac2]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^non-regular-block-activity-57e526a26a8ccac2]

[^non-regular-block-activity-57e526a26a8ccac2]: [Original features/non-regular-block-activity.md](../../raw/non-regular-block-activity-57e526a26a8ccac2/features/non-regular-block-activity.md)
<!-- END GENERATED -->

## Human notes

