---
type: source
title: Foreign Net Flow ZScore 10D — source card
description: 'Reference card for Foreign Net Flow ZScore 10D: definition, scale, history, availability, and interpretation.'
source_id: foreign-net-flow-zscore-10d-f90991fc97bd29e7
corpus: technical-features
original_path: features/foreign-net-flow-zscore-10d.md
raw_file: raw/foreign-net-flow-zscore-10d-f90991fc97bd29e7/features/foreign-net-flow-zscore-10d.md
content_sha256: da91e0972733091aeb07ba90d9064404aaf7548fae1668d6e8df0153904d4b4d
created: '2026-11-14T01:54:34Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T01:59:03Z'
coverage:
  complete: true
  total_lines: 35
  ranges:
  - - 1
    - 35
limitations:
- The card contains interpretation context, not observed market-data values or a complete backend implementation.
entities:
- entities/foreign-net-flow-zscore-10d.md
concepts:
- concepts/foreign-flow.md
sources:
- id: foreign-net-flow-zscore-10d-f90991fc97bd29e7
  resource: ../../raw/foreign-net-flow-zscore-10d-f90991fc97bd29e7/features/foreign-net-flow-zscore-10d.md
  title: features/foreign-net-flow-zscore-10d.md
---

# Foreign Net Flow ZScore 10D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Foreign Net Flow ZScore 10D**, in the **Foreign flow** navigation family, as: zscore(Foreign Buy - Foreign Sell,10)[^foreign-net-flow-zscore-10d-f90991fc97bd29e7]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | standard deviations[^foreign-net-flow-zscore-10d-f90991fc97bd29e7] |
| Historical observations / parameters | 10 trading observation(s)[^foreign-net-flow-zscore-10d-f90991fc97bd29e7] |
| Publication lag (sessions) | 1[^foreign-net-flow-zscore-10d-f90991fc97bd29e7] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^foreign-net-flow-zscore-10d-f90991fc97bd29e7]

## Interpretation notes

- Interpret the value in standardized units, not percentages. zscore uses rolling population standard deviation (ddof=0); a zero denominator produces null.[^foreign-net-flow-zscore-10d-f90991fc97bd29e7]
- Keep net buying/selling, participation, accumulation-day share, and flow/price relationships separate. Compare horizons without counting overlapping windows as independent evidence.[^foreign-net-flow-zscore-10d-f90991fc97bd29e7]
- The catalog default shifts the entire generated result by 1 trading session, including combined flow/price features. The supplied pipeline output is already lagged; do not shift it again. Explicit metadata for a custom lag takes precedence.[^foreign-net-flow-zscore-10d-f90991fc97bd29e7]

## Connections

- [Foreign Net Flow ZScore 10D](../entities/foreign-net-flow-zscore-10d.md) — canonical feature documentation.
- [Foreign flow](../concepts/foreign-flow.md) — family interpretation and related measurements.
- [Foreign Net Flow ZScore 60D](foreign-net-flow-zscore-60d-01387f5210689cd8.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-net-flow-zscore-10d-f90991fc97bd29e7]
- [Foreign Net Flow ZScore 20D](foreign-net-flow-zscore-20d-9a51e2c15ad5ed22.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-net-flow-zscore-10d-f90991fc97bd29e7]
- [Foreign Net Flow ZScore 5D](foreign-net-flow-zscore-5d-e60c0f501cdbd0eb.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-net-flow-zscore-10d-f90991fc97bd29e7]
- [Foreign Net Flow Signed Log](foreign-net-flow-signed-log-1cfe36be9ec80d51.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-net-flow-zscore-10d-f90991fc97bd29e7]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^foreign-net-flow-zscore-10d-f90991fc97bd29e7]

[^foreign-net-flow-zscore-10d-f90991fc97bd29e7]: [Original features/foreign-net-flow-zscore-10d.md](../../raw/foreign-net-flow-zscore-10d-f90991fc97bd29e7/features/foreign-net-flow-zscore-10d.md)
<!-- END GENERATED -->

## Human notes

