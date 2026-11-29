---
type: source
title: Return Volume Correlation 20D — source card
description: 'Reference card for Return Volume Correlation 20D: definition, scale, history, availability, and interpretation.'
source_id: return-volume-correlation-20d-8d61638a384656e3
corpus: technical-features
original_path: features/return-volume-correlation-20d.md
raw_file: raw/return-volume-correlation-20d-8d61638a384656e3/features/return-volume-correlation-20d.md
content_sha256: 7ffd47276824423812fd5872f7313fc37bb4792fc08c9787b26f5ded6f728e59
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
- entities/return-volume-correlation-20d.md
concepts:
- concepts/volume-activity.md
sources:
- id: return-volume-correlation-20d-8d61638a384656e3
  resource: ../../raw/return-volume-correlation-20d-8d61638a384656e3/features/return-volume-correlation-20d.md
  title: features/return-volume-correlation-20d.md
---

# Return Volume Correlation 20D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Return Volume Correlation 20D**, in the **Volume activity** navigation family, as: corr(log return 1D, Volume change 1D,20)[^return-volume-correlation-20d-8d61638a384656e3]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | correlation -1..1[^return-volume-correlation-20d-8d61638a384656e3] |
| Historical observations / parameters | 20 plus prior observation[^return-volume-correlation-20d-8d61638a384656e3] |
| Publication lag (sessions) | 0[^return-volume-correlation-20d-8d61638a384656e3] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^return-volume-correlation-20d-8d61638a384656e3]

## Interpretation notes

- Positive and negative values describe the sign of the historical association; zero describes no linear association in that window. Correlation does not establish causation or forecast direction.[^return-volume-correlation-20d-8d61638a384656e3]
- Distinguish volume levels relative to history, volume changes, and return/volume relationships. Elevated activity alone does not specify price direction.[^return-volume-correlation-20d-8d61638a384656e3]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^return-volume-correlation-20d-8d61638a384656e3]

## Connections

- [Return Volume Correlation 20D](../entities/return-volume-correlation-20d.md) — canonical feature documentation.
- [Volume activity](../concepts/volume-activity.md) — family interpretation and related measurements.
- [Log Return 1D](log-return-1d-7cb66530802f3b1c.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^return-volume-correlation-20d-8d61638a384656e3]
- [Volume Change 1D](volume-change-1d-698355a5148f6480.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^return-volume-correlation-20d-8d61638a384656e3]
- [Volume ZScore 20D](volume-zscore-20d-e673609330670838.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^return-volume-correlation-20d-8d61638a384656e3]
- [Volume](volume-2680fdb2783b68cc.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^return-volume-correlation-20d-8d61638a384656e3]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^return-volume-correlation-20d-8d61638a384656e3]

[^return-volume-correlation-20d-8d61638a384656e3]: [Original features/return-volume-correlation-20d.md](../../raw/return-volume-correlation-20d-8d61638a384656e3/features/return-volume-correlation-20d.md)
<!-- END GENERATED -->

## Human notes

