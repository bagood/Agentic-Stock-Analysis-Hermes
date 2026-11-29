---
type: concept
title: Raw OHLCV
description: Feature family with 5 defined measurements and their interpretation boundaries.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 6
sources:
- id: close-e483231851895bba
  resource: ../sources/close-e483231851895bba.md
  title: Close — source card
- id: high-231f27b5cecee57f
  resource: ../sources/high-231f27b5cecee57f.md
  title: High — source card
- id: low-a87335acda17fa6a
  resource: ../sources/low-a87335acda17fa6a.md
  title: Low — source card
- id: open-a584b301792805ee
  resource: ../sources/open-a584b301792805ee.md
  title: Open — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
- id: volume-2680fdb2783b68cc
  resource: ../sources/volume-2680fdb2783b68cc.md
  title: Volume — source card
---

# Raw OHLCV

<!-- BEGIN GENERATED -->
## Definition and purpose

This is the **Raw OHLCV** navigation family used by its explanatory cards.[^close-e483231851895bba] The catalog supplies the member definitions, units, historical dependencies, and publication lags; grouping does not supply an additional trading rule.[^technical-feature-catalog-v1-1d2320657b931c88]

## Measurements in this family

| Exact feature | Unit / scale | Lag (sessions) |
|---|---|---|
| [Close](../entities/close.md) | IDR per share | 0[^close-e483231851895bba] |
| [High](../entities/high.md) | IDR per share | 0[^high-231f27b5cecee57f] |
| [Low](../entities/low.md) | IDR per share | 0[^low-a87335acda17fa6a] |
| [Open](../entities/open.md) | IDR per share | 0[^open-a584b301792805ee] |
| [Volume](../entities/volume.md) | shares | 0[^volume-2680fdb2783b68cc] |

## Interpretation

- Use the raw session prices and volume as observations. Their definitions alone do not establish adjustment basis or future price movement.[^close-e483231851895bba]

## Relationships and methodology

> Synthesis: Open an individual feature page to retain its exact definition, numerator/denominator, lookback, and availability together. A level, its flag and its change describe different views of an underlying measurement; compare their semantic roles before treating agreement as confirmation.

[Feature methodology](feature-methodology.md) · [Analytical interpretation](analytical-interpretation.md) · [Pandas workflow](schema-aware-analysis.md)

> Synthesis: These cards and the reconstructed catalog are related artifacts. Their distinct IDs qualify this synthesis, but do not establish independent empirical evidence.

[^close-e483231851895bba]: [Close — source card](../sources/close-e483231851895bba.md)
[^high-231f27b5cecee57f]: [High — source card](../sources/high-231f27b5cecee57f.md)
[^low-a87335acda17fa6a]: [Low — source card](../sources/low-a87335acda17fa6a.md)
[^open-a584b301792805ee]: [Open — source card](../sources/open-a584b301792805ee.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
[^volume-2680fdb2783b68cc]: [Volume — source card](../sources/volume-2680fdb2783b68cc.md)
<!-- END GENERATED -->

## Human notes

