---
type: source
title: Foreign Net Flow Signed Log — source card
description: 'Reference card for Foreign Net Flow Signed Log: definition, scale, history, availability, and interpretation.'
source_id: foreign-net-flow-signed-log-1cfe36be9ec80d51
corpus: technical-features
original_path: features/foreign-net-flow-signed-log.md
raw_file: raw/foreign-net-flow-signed-log-1cfe36be9ec80d51/features/foreign-net-flow-signed-log.md
content_sha256: 21f790c3032a56c818376a2f771611ebe70ed5031e3becbf8da5a233c5d0ab04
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
- entities/foreign-net-flow-signed-log.md
concepts:
- concepts/foreign-flow.md
sources:
- id: foreign-net-flow-signed-log-1cfe36be9ec80d51
  resource: ../../raw/foreign-net-flow-signed-log-1cfe36be9ec80d51/features/foreign-net-flow-signed-log.md
  title: features/foreign-net-flow-signed-log.md
---

# Foreign Net Flow Signed Log — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Foreign Net Flow Signed Log**, in the **Foreign flow** navigation family, as: sign(net) * log(1+abs(net)), net=Foreign Buy-Foreign Sell[^foreign-net-flow-signed-log-1cfe36be9ec80d51]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | signed natural-log volume[^foreign-net-flow-signed-log-1cfe36be9ec80d51] |
| Historical observations / parameters | 1 trading observation(s)[^foreign-net-flow-signed-log-1cfe36be9ec80d51] |
| Publication lag (sessions) | 1[^foreign-net-flow-signed-log-1cfe36be9ec80d51] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^foreign-net-flow-signed-log-1cfe36be9ec80d51]

## Interpretation notes

- The sign follows net foreign flow; magnitude is log-compressed volume. It is not raw share count, IDR value, or a percentage.[^foreign-net-flow-signed-log-1cfe36be9ec80d51]
- Keep net buying/selling, participation, accumulation-day share, and flow/price relationships separate. Compare horizons without counting overlapping windows as independent evidence.[^foreign-net-flow-signed-log-1cfe36be9ec80d51]
- The catalog default shifts the entire generated result by 1 trading session, including combined flow/price features. The supplied pipeline output is already lagged; do not shift it again. Explicit metadata for a custom lag takes precedence.[^foreign-net-flow-signed-log-1cfe36be9ec80d51]

## Connections

- [Foreign Net Flow Signed Log](../entities/foreign-net-flow-signed-log.md) — canonical feature documentation.
- [Foreign flow](../concepts/foreign-flow.md) — family interpretation and related measurements.
- [Foreign Net Flow ZScore 60D](foreign-net-flow-zscore-60d-01387f5210689cd8.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-net-flow-signed-log-1cfe36be9ec80d51]
- [Foreign Net Flow ZScore 10D](foreign-net-flow-zscore-10d-f90991fc97bd29e7.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-net-flow-signed-log-1cfe36be9ec80d51]
- [Foreign Net Flow ZScore 20D](foreign-net-flow-zscore-20d-9a51e2c15ad5ed22.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-net-flow-signed-log-1cfe36be9ec80d51]
- [Foreign Net Flow ZScore 5D](foreign-net-flow-zscore-5d-e60c0f501cdbd0eb.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-net-flow-signed-log-1cfe36be9ec80d51]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^foreign-net-flow-signed-log-1cfe36be9ec80d51]

[^foreign-net-flow-signed-log-1cfe36be9ec80d51]: [Original features/foreign-net-flow-signed-log.md](../../raw/foreign-net-flow-signed-log-1cfe36be9ec80d51/features/foreign-net-flow-signed-log.md)
<!-- END GENERATED -->

## Human notes

