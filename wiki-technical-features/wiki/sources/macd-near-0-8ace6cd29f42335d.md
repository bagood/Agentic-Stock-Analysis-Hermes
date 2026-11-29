---
type: source
title: MACD Near 0 — source card
description: 'Reference card for MACD Near 0: definition, scale, history, availability, and interpretation.'
source_id: macd-near-0-8ace6cd29f42335d
corpus: technical-features
original_path: features/macd-near-0.md
raw_file: raw/macd-near-0-8ace6cd29f42335d/features/macd-near-0.md
content_sha256: 4df9a380c290ab4c120a62e40e1a392dc6d2e79c55deeeb1f345ec0264eaaa89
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
- entities/macd-near-0.md
concepts:
- concepts/macd.md
sources:
- id: macd-near-0-8ace6cd29f42335d
  resource: ../../raw/macd-near-0-8ace6cd29f42335d/features/macd-near-0.md
  title: features/macd-near-0.md
---

# MACD Near 0 — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **MACD Near 0**, in the **MACD** navigation family, as: 1 when absolute raw histogram < threshold; threshold is median absolute raw MACD histogram over last 50 rows, min 10, falling back to expanding median; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^macd-near-0-8ace6cd29f42335d]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^macd-near-0-8ace6cd29f42335d] |
| Historical observations / parameters | 12/26/9 EMA plus 50-row rolling/expanding threshold[^macd-near-0-8ace6cd29f42335d] |
| Publication lag (sessions) | 0[^macd-near-0-8ace6cd29f42335d] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^macd-near-0-8ace6cd29f42335d]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^macd-near-0-8ace6cd29f42335d]
- An active value means the absolute raw histogram is below its adaptive threshold; it does not mean MACD itself equals zero.[^macd-near-0-8ace6cd29f42335d]
- Distinguish MACD level, signal, histogram, and histogram change. The Near 0 flags use an adaptive raw-histogram threshold, not a fixed threshold on the normalized Percent fields.[^macd-near-0-8ace6cd29f42335d]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^macd-near-0-8ace6cd29f42335d]

## Connections

- [MACD Near 0](../entities/macd-near-0.md) — canonical feature documentation.
- [MACD](../concepts/macd.md) — family interpretation and related measurements.
- [MACD Histogram Percent](macd-histogram-percent-39ea3f7efbbdf7fe.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^macd-near-0-8ace6cd29f42335d]
- [MACD Non-Near 0 Negative](macd-non-near-0-negative-946008fa57c20050.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^macd-near-0-8ace6cd29f42335d]
- [MACD Non-Near 0 Positive](macd-non-near-0-positive-d08a84604e27101c.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^macd-near-0-8ace6cd29f42335d]
- [MACD Histogram Change 5D](macd-histogram-change-5d-654cece602253071.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^macd-near-0-8ace6cd29f42335d]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^macd-near-0-8ace6cd29f42335d]

[^macd-near-0-8ace6cd29f42335d]: [Original features/macd-near-0.md](../../raw/macd-near-0-8ace6cd29f42335d/features/macd-near-0.md)
<!-- END GENERATED -->

## Human notes

