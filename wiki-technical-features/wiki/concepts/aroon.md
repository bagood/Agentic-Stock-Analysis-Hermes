---
type: concept
title: Aroon
description: Feature family with 6 defined measurements and their interpretation boundaries.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 7
sources:
- id: aroon-change-position-93a4d8838b68e3b9
  resource: ../sources/aroon-change-position-93a4d8838b68e3b9.md
  title: Aroon Change Position — source card
- id: aroon-down-e7840466633da876
  resource: ../sources/aroon-down-e7840466633da876.md
  title: Aroon Down — source card
- id: aroon-down-trend-0dec05c3207ae472
  resource: ../sources/aroon-down-trend-0dec05c3207ae472.md
  title: Aroon Down Trend — source card
- id: aroon-oscillator-7b0a19983f67c0d1
  resource: ../sources/aroon-oscillator-7b0a19983f67c0d1.md
  title: Aroon Oscillator — source card
- id: aroon-up-4ccb9944dd1757d7
  resource: ../sources/aroon-up-4ccb9944dd1757d7.md
  title: Aroon Up — source card
- id: aroon-up-trend-88b10dcb5870cc43
  resource: ../sources/aroon-up-trend-88b10dcb5870cc43.md
  title: Aroon Up Trend — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
---

# Aroon

<!-- BEGIN GENERATED -->
## Definition and purpose

This is the **Aroon** navigation family used by its explanatory cards.[^aroon-change-position-93a4d8838b68e3b9] The catalog supplies the member definitions, units, historical dependencies, and publication lags; grouping does not supply an additional trading rule.[^technical-feature-catalog-v1-1d2320657b931c88]

## Measurements in this family

| Exact feature | Unit / scale | Lag (sessions) |
|---|---|---|
| [Aroon Change Position](../entities/aroon-change-position.md) | binary 0/1 | 0[^aroon-change-position-93a4d8838b68e3b9] |
| [Aroon Down Trend](../entities/aroon-down-trend.md) | binary 0/1 | 0[^aroon-down-trend-0dec05c3207ae472] |
| [Aroon Down](../entities/aroon-down.md) | points; Up/Down 0..100, oscillator -100..100 | 0[^aroon-down-e7840466633da876] |
| [Aroon Oscillator](../entities/aroon-oscillator.md) | points; Up/Down 0..100, oscillator -100..100 | 0[^aroon-oscillator-7b0a19983f67c0d1] |
| [Aroon Up Trend](../entities/aroon-up-trend.md) | binary 0/1 | 0[^aroon-up-trend-88b10dcb5870cc43] |
| [Aroon Up](../entities/aroon-up.md) | points; Up/Down 0..100, oscillator -100..100 | 0[^aroon-up-4ccb9944dd1757d7] |

## Interpretation

- Use the corresponding level or state features to identify the direction of the change.[^aroon-change-position-93a4d8838b68e3b9]
- Use Up and Down for the two recency measures; use the oscillator for their difference. A position-change flag alone does not identify the new direction.[^aroon-change-position-93a4d8838b68e3b9]

## Relationships and methodology

> Synthesis: Open an individual feature page to retain its exact definition, numerator/denominator, lookback, and availability together. A level, its flag and its change describe different views of an underlying measurement; compare their semantic roles before treating agreement as confirmation.

[Feature methodology](feature-methodology.md) · [Analytical interpretation](analytical-interpretation.md) · [Pandas workflow](schema-aware-analysis.md)

> Synthesis: These cards and the reconstructed catalog are related artifacts. Their distinct IDs qualify this synthesis, but do not establish independent empirical evidence.

[^aroon-change-position-93a4d8838b68e3b9]: [Aroon Change Position — source card](../sources/aroon-change-position-93a4d8838b68e3b9.md)
[^aroon-down-e7840466633da876]: [Aroon Down — source card](../sources/aroon-down-e7840466633da876.md)
[^aroon-down-trend-0dec05c3207ae472]: [Aroon Down Trend — source card](../sources/aroon-down-trend-0dec05c3207ae472.md)
[^aroon-oscillator-7b0a19983f67c0d1]: [Aroon Oscillator — source card](../sources/aroon-oscillator-7b0a19983f67c0d1.md)
[^aroon-up-4ccb9944dd1757d7]: [Aroon Up — source card](../sources/aroon-up-4ccb9944dd1757d7.md)
[^aroon-up-trend-88b10dcb5870cc43]: [Aroon Up Trend — source card](../sources/aroon-up-trend-88b10dcb5870cc43.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

