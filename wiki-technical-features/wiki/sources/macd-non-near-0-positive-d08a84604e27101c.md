---
type: source
title: MACD Non-Near 0 Positive — source card
description: 'Reference card for MACD Non-Near 0 Positive: definition, scale, history, availability, and interpretation.'
source_id: macd-non-near-0-positive-d08a84604e27101c
corpus: technical-features
original_path: features/macd-non-near-0-positive.md
raw_file: raw/macd-non-near-0-positive-d08a84604e27101c/features/macd-non-near-0-positive.md
content_sha256: 6b0e59e383046321484aa548cf6c658d22d81aefedede94ab617e5cdf3e43049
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
- entities/macd-non-near-0-positive.md
concepts:
- concepts/macd.md
sources:
- id: macd-non-near-0-positive-d08a84604e27101c
  resource: ../../raw/macd-non-near-0-positive-d08a84604e27101c/features/macd-non-near-0-positive.md
  title: features/macd-non-near-0-positive.md
---

# MACD Non-Near 0 Positive — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **MACD Non-Near 0 Positive**, in the **MACD** navigation family, as: 1 when raw histogram >= threshold; threshold is median absolute raw MACD histogram over last 50 rows, min 10, falling back to expanding median; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^macd-non-near-0-positive-d08a84604e27101c]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^macd-non-near-0-positive-d08a84604e27101c] |
| Historical observations / parameters | 12/26/9 EMA plus 50-row rolling/expanding threshold[^macd-non-near-0-positive-d08a84604e27101c] |
| Publication lag (sessions) | 0[^macd-non-near-0-positive-d08a84604e27101c] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^macd-non-near-0-positive-d08a84604e27101c]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^macd-non-near-0-positive-d08a84604e27101c]
- Distinguish MACD level, signal, histogram, and histogram change. The Near 0 flags use an adaptive raw-histogram threshold, not a fixed threshold on the normalized Percent fields.[^macd-non-near-0-positive-d08a84604e27101c]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^macd-non-near-0-positive-d08a84604e27101c]

## Connections

- [MACD Non-Near 0 Positive](../entities/macd-non-near-0-positive.md) — canonical feature documentation.
- [MACD](../concepts/macd.md) — family interpretation and related measurements.
- [MACD Histogram Percent](macd-histogram-percent-39ea3f7efbbdf7fe.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^macd-non-near-0-positive-d08a84604e27101c]
- [MACD Near 0](macd-near-0-8ace6cd29f42335d.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^macd-non-near-0-positive-d08a84604e27101c]
- [MACD Non-Near 0 Negative](macd-non-near-0-negative-946008fa57c20050.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^macd-non-near-0-positive-d08a84604e27101c]
- [MACD Histogram Change 5D](macd-histogram-change-5d-654cece602253071.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^macd-non-near-0-positive-d08a84604e27101c]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^macd-non-near-0-positive-d08a84604e27101c]

[^macd-non-near-0-positive-d08a84604e27101c]: [Original features/macd-non-near-0-positive.md](../../raw/macd-non-near-0-positive-d08a84604e27101c/features/macd-non-near-0-positive.md)
<!-- END GENERATED -->

## Human notes

