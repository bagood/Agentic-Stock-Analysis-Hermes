---
type: source
title: Analysis instructions — collection source
description: Physical storage statement and pointers to the feature catalog, guide, and CSV column list.
source_id: readme-3186c44f3efd486e
corpus: technical-features
original_path: README.md
raw_file: raw/readme-3186c44f3efd486e/README.md
content_sha256: 221137e9844eea4a73f8de6f2c3e19714f6f93732d5720210fdbe19d6355acdc
created: '2026-11-14T01:54:34Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T01:59:03Z'
coverage:
  complete: true
  total_lines: 5
  ranges:
  - - 1
    - 5
limitations:
- Ticker CSV storage has one substantive source; physical row/time/key/dtype details are unspecified.
entities: []
concepts:
- concepts/dataset-schema.md
- concepts/ticker-csv-storage.md
sources:
- id: readme-3186c44f3efd486e
  resource: ../../raw/readme-3186c44f3efd486e/README.md
  title: README.md
---

# Analysis instructions — collection source

<!-- BEGIN GENERATED -->
## Summary

The README describes the strategy documents as analysis-task/report references, points to the technical-feature guide and exact-name index, and identifies the JSON catalog as the reference collection behind the cards.[^readme-3186c44f3efd486e]

## Schema evidence

Data are stored in `.csv` files whose filenames represent ticker names. The text column list identifies the columns available in those CSVs.[^readme-3186c44f3efd486e]

## Connections

- [Dataset schema](../concepts/dataset-schema.md) — storage statement alongside the catalog and column inventory.
- [Guide source](readme-5797f994a447dff6.md) — collection semantics.
- [Column-list source](technical-indicator-features-f987a0060aa4c002.md) — exact derived-field inventory.

## Limitations

> Synthesis: This short note does not define a CSV date-column name, delimiter options, ticker column, database table, primary key, row uniqueness constraint, adjustment basis, data path, or storage dtype. Those details must be inspected in actual data. Ticker CSV storage remains a single-source topic; no separate concept page is materialized.


[^readme-3186c44f3efd486e]: [Original README.md](../../raw/readme-3186c44f3efd486e/README.md)
<!-- END GENERATED -->

## Human notes

