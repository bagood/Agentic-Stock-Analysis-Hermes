---
type: entity
title: Donchian Overbought
description: Definition, scale, history, lag, interpretation, and source-listed peers for Donchian Overbought.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: donchian-overbought-c911c485f9d48106
  resource: ../sources/donchian-overbought-c911c485f9d48106.md
  title: Donchian Overbought — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Donchian Overbought
family: Donchian channel
semantic_contract:
  meaning: 1 when Close >= upper band; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.
  unit_scale: binary 0/1
  lookback_sessions: 20 trading observation(s)
  publication_lag_sessions: 0
---

# Donchian Overbought

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Donchian Overbought`. Family: [Donchian channel](../concepts/donchian-channel.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^donchian-overbought-c911c485f9d48106]

1 when Close >= upper band; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^technical-feature-catalog-v1-1d2320657b931c88][^donchian-overbought-c911c485f9d48106]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | binary 0/1[^technical-feature-catalog-v1-1d2320657b931c88][^donchian-overbought-c911c485f9d48106] |
| History / parameters | 20 trading observation(s)[^technical-feature-catalog-v1-1d2320657b931c88][^donchian-overbought-c911c485f9d48106] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^donchian-overbought-c911c485f9d48106] |

## Interpretation and limitations

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^donchian-overbought-c911c485f9d48106]
- The label records the stated threshold or band condition. It does not guarantee a reversal or supply a trade instruction.[^donchian-overbought-c911c485f9d48106]
- Distinguish position within the channel from channel width. Width expansion or contraction alone does not identify price direction.[^donchian-overbought-c911c485f9d48106]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^donchian-overbought-c911c485f9d48106]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^donchian-overbought-c911c485f9d48106]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^donchian-overbought-c911c485f9d48106]

- [Donchian Width](donchian-width.md) — source-listed peer.[^donchian-overbought-c911c485f9d48106]
- [Donchian Oversold](donchian-oversold.md) — source-listed peer.[^donchian-overbought-c911c485f9d48106]
- [Donchian Percent B](donchian-percent-b.md) — source-listed peer.[^donchian-overbought-c911c485f9d48106]
- [Width Donchian Increasing](width-donchian-increasing.md) — source-listed peer.[^donchian-overbought-c911c485f9d48106]

### Explicitly named formula inputs

- [Close](close.md) — named in the definition.[^donchian-overbought-c911c485f9d48106]

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^donchian-overbought-c911c485f9d48106]: [Donchian Overbought — source card](../sources/donchian-overbought-c911c485f9d48106.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

