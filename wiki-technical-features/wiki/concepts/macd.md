---
type: concept
title: MACD
description: Feature family with 7 defined measurements and their interpretation boundaries.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 8
sources:
- id: macd-histogram-change-5d-654cece602253071
  resource: ../sources/macd-histogram-change-5d-654cece602253071.md
  title: MACD Histogram Change 5D — source card
- id: macd-histogram-percent-39ea3f7efbbdf7fe
  resource: ../sources/macd-histogram-percent-39ea3f7efbbdf7fe.md
  title: MACD Histogram Percent — source card
- id: macd-near-0-8ace6cd29f42335d
  resource: ../sources/macd-near-0-8ace6cd29f42335d.md
  title: MACD Near 0 — source card
- id: macd-non-near-0-negative-946008fa57c20050
  resource: ../sources/macd-non-near-0-negative-946008fa57c20050.md
  title: MACD Non-Near 0 Negative — source card
- id: macd-non-near-0-positive-d08a84604e27101c
  resource: ../sources/macd-non-near-0-positive-d08a84604e27101c.md
  title: MACD Non-Near 0 Positive — source card
- id: macd-percent-b68c9557a599c629
  resource: ../sources/macd-percent-b68c9557a599c629.md
  title: MACD Percent — source card
- id: macd-signal-percent-b638939e3673f84a
  resource: ../sources/macd-signal-percent-b638939e3673f84a.md
  title: MACD Signal Percent — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
---

# MACD

<!-- BEGIN GENERATED -->
## Definition and purpose

This is the **MACD** navigation family used by its explanatory cards.[^macd-histogram-change-5d-654cece602253071] The catalog supplies the member definitions, units, historical dependencies, and publication lags; grouping does not supply an additional trading rule.[^technical-feature-catalog-v1-1d2320657b931c88]

## Measurements in this family

| Exact feature | Unit / scale | Lag (sessions) |
|---|---|---|
| [MACD Histogram Change 5D](../entities/macd-histogram-change-5d.md) | decimal ratio | 0[^macd-histogram-change-5d-654cece602253071] |
| [MACD Histogram Percent](../entities/macd-histogram-percent.md) | decimal ratio | 0[^macd-histogram-percent-39ea3f7efbbdf7fe] |
| [MACD Near 0](../entities/macd-near-0.md) | binary 0/1 | 0[^macd-near-0-8ace6cd29f42335d] |
| [MACD Non-Near 0 Negative](../entities/macd-non-near-0-negative.md) | binary 0/1 | 0[^macd-non-near-0-negative-946008fa57c20050] |
| [MACD Non-Near 0 Positive](../entities/macd-non-near-0-positive.md) | binary 0/1 | 0[^macd-non-near-0-positive-d08a84604e27101c] |
| [MACD Percent](../entities/macd-percent.md) | decimal ratio | 0[^macd-percent-b68c9557a599c629] |
| [MACD Signal Percent](../entities/macd-signal-percent.md) | decimal ratio | 0[^macd-signal-percent-b638939e3673f84a] |

## Interpretation

- Distinguish MACD level, signal, histogram, and histogram change. The Near 0 flags use an adaptive raw-histogram threshold, not a fixed threshold on the normalized Percent fields.[^macd-histogram-change-5d-654cece602253071]
- An active value means the absolute raw histogram is below its adaptive threshold; it does not mean MACD itself equals zero.[^macd-near-0-8ace6cd29f42335d]

## Relationships and methodology

> Synthesis: Open an individual feature page to retain its exact definition, numerator/denominator, lookback, and availability together. A level, its flag and its change describe different views of an underlying measurement; compare their semantic roles before treating agreement as confirmation.

[Feature methodology](feature-methodology.md) · [Analytical interpretation](analytical-interpretation.md) · [Pandas workflow](schema-aware-analysis.md)

> Synthesis: These cards and the reconstructed catalog are related artifacts. Their distinct IDs qualify this synthesis, but do not establish independent empirical evidence.

[^macd-histogram-change-5d-654cece602253071]: [MACD Histogram Change 5D — source card](../sources/macd-histogram-change-5d-654cece602253071.md)
[^macd-histogram-percent-39ea3f7efbbdf7fe]: [MACD Histogram Percent — source card](../sources/macd-histogram-percent-39ea3f7efbbdf7fe.md)
[^macd-near-0-8ace6cd29f42335d]: [MACD Near 0 — source card](../sources/macd-near-0-8ace6cd29f42335d.md)
[^macd-non-near-0-negative-946008fa57c20050]: [MACD Non-Near 0 Negative — source card](../sources/macd-non-near-0-negative-946008fa57c20050.md)
[^macd-non-near-0-positive-d08a84604e27101c]: [MACD Non-Near 0 Positive — source card](../sources/macd-non-near-0-positive-d08a84604e27101c.md)
[^macd-percent-b68c9557a599c629]: [MACD Percent — source card](../sources/macd-percent-b68c9557a599c629.md)
[^macd-signal-percent-b638939e3673f84a]: [MACD Signal Percent — source card](../sources/macd-signal-percent-b638939e3673f84a.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

