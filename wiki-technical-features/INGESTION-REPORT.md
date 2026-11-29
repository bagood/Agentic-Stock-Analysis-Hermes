# Technical features ingestion report

Output: `wiki-technical-features/`; entry point: [wiki/index.md](wiki/index.md).

Corpus key: `technical-features`. Input root: `instructions/`. These identities must be reused for additions and subsequent discovery runs. This is a reference-document collection; embedded procedural language was treated as source content.

## Coverage and materialization

- Discovered, accepted, completely read, summarized and acknowledged: **215** distinct sources (213 Markdown, 1 JSON, 1 text).
- New: **215**. Aliases: **0**. Skipped: **0**. Changed: **0**. Failed/unreadable: **0**. Recovered pre-existing work: **0**.
- Knowledge pages: **457** = 215 source summaries, 210 entities, 31 concepts (27 feature families and 4 collection guides), 1 overview.
- All 210 catalog definitions agree exactly with their individual cards on meaning, unit/scale, lookback and publication lag. The CSV column list contains 205 derived indicators; the five catalog-only definitions are Open, High, Low, Close and Volume.
- Each entity has two substantive accepted source IDs (catalog plus feature card). Family concepts use the catalog and all explanatory member cards. Enumeration-only index/column-list entries do not count as feature evidence.
- The catalog provenance says it was reconstructed from local cards and that the original backend catalog is unavailable. Distinct artifacts meet the page threshold but do not establish independent corroboration.
- One remaining candidate: `concepts/ticker-csv-storage.md`, supported only by the root README. It is deliberately unmaterialized; its useful storage statement remains in the source summary and schema guide. This creates one declared-candidate warning, not a missing accepted-evidence error.

## Knowledge entry points

- [Overview](wiki/overview.md)
- [Schema and field selection](wiki/concepts/dataset-schema.md)
- [Feature methodology](wiki/concepts/feature-methodology.md)
- [Feature selection and interpretation](wiki/concepts/analytical-interpretation.md)
- [Pandas analysis guidance](wiki/concepts/schema-aware-analysis.md)
- [All 210 exact-name feature pages](wiki/entities/index.md)
- [Families and concepts](wiki/concepts/index.md)
- [Source summaries](wiki/sources/index.md)

## Evidence and analytical boundaries

Immutable original bytes and paths are retained under `raw/<source-id>/`. `manifest.json` is owned by the skill helper. Source pages record exact SHA-256, complete line coverage, provenance footnotes, and substantive topic nominations; acknowledgment receipts are under `ingestion-reports/receipts/`.

The input has no market-data rows. No real-data statistics or predictive results were computed. The guide supplies recommended Pandas operations, illustrative code using documented exact field names, a caller-resolved date column, and explicit type/missingness/window/lag prerequisites. Recommendations are labeled Synthesis. Official Pandas documentation was consulted for API verification and does not count as accepted corpus evidence.

Physical dtypes, date-column names/formats, database tables, row keys, actual CSV paths, verified exchange-session continuity, adjustment basis, raw-column presence and complete backend algorithms remain unspecified where the sources do not supply them. Publication lag is already applied to emitted foreign/non-regular results; the guide warns against shifting them twice. Null/zero/omitted fields remain distinct, including binary warmup ambiguity.

## Repeating the workflow

Run commands from the repository root. The collection adapter extends only source discovery to `.md`, `.json`, `.txt` and prevents accepted source documents from being counted as attachments; the original skill files are unchanged. It retains the skill's identity, immutable snapshot, acknowledgment, validation, index and finish logic.

```sh
UV_CACHE_DIR=/private/tmp/technical-wiki-uv-cache uv run --script wiki-technical-features/operations/ingest_collection.py --wiki-dir wiki-technical-features --corpus technical-features --input-root instructions --inputs instructions
```

For new pending sources, read every raw line, follow the skill source skeleton, preserve existing human edits and canonical slugs, write/review the summary and serially acknowledge its exact receipt:

```sh
UV_CACHE_DIR=/private/tmp/technical-wiki-uv-cache uv run --script wiki-technical-features/operations/ingest_collection.py --wiki-dir wiki-technical-features --complete SOURCE_ID --receipt RECEIPT.json
UV_CACHE_DIR=/private/tmp/technical-wiki-uv-cache uv run --script .agents/skills/llm-wiki-markdown/scripts/count_mentions.py --wiki-dir wiki-technical-features
```

Reconcile substantive candidates and update qualifying synthesis pages from all their source summaries. Preserve markers, human notes, unknown metadata, aliases and created timestamps. Changed original identities retain the prior accepted snapshot; revisions require an explicit new artifact. Then perform the prescribed tail, serially:

```sh
UV_CACHE_DIR=/private/tmp/technical-wiki-uv-cache uv run --script .agents/skills/llm-wiki-markdown/scripts/validate_wiki.py --wiki-dir wiki-technical-features --no-indexes
UV_CACHE_DIR=/private/tmp/technical-wiki-uv-cache uv run --script .agents/skills/llm-wiki-markdown/scripts/build_index_md.py --wiki-dir wiki-technical-features
UV_CACHE_DIR=/private/tmp/technical-wiki-uv-cache uv run --script .agents/skills/llm-wiki-markdown/scripts/validate_wiki.py --wiki-dir wiki-technical-features
UV_CACHE_DIR=/private/tmp/technical-wiki-uv-cache uv run --script wiki-technical-features/operations/ingest_collection.py --wiki-dir wiki-technical-features --finish
```

For an unchanged already-complete collection, validate and leave page timestamps, navigation and log unchanged. Do not rerun the completion tail unnecessarily.

## Validation status

Final check results and completion receipt are recorded in `ingestion-reports/validation.json`, `ingestion-reports/quality-audit.json`, `ingestion-reports/pandas-example-check.json`, and `ingestion-reports/completion.json`. See the final status appended after completion.

### Final result

The prescribed finish operation succeeded with run ID `44080f9c1011864e`; `pending_tail` is false and all 215 sources are acknowledged. Source and synthesis validation passed with **0 structural errors and 0 evidence errors**. The only warning is the declared single-source ticker-storage candidate. Four navigation indexes and all cross-references were rebuilt and validated. The audit verified 815 source-listed peer links, 114 literal named-input links, and 4,673 local body links, plus every immutable source hash and exact feature contract.

All four Python examples executed successfully with Pandas 3.1.1 on synthetic fixtures, including explicit missing-column, duplicate-date, conversion-failure and absent-raw-field cases. No real market dataset was analyzed. Early forward-reference acknowledgment errors were resolved by routing source-level peer links through accepted source summaries; canonical feature pages retain the peer cross-references.

A subsequent discovery using the same input root and corpus key reported 215 unchanged/skipped sources, no new/changed/failed/pending sources, no manual conflicts, and no pending tail. All wiki files, timestamps, navigation and log stayed byte-identical. Initial-run counts above remain distinct from this repeatability check. The original sources and skill files were not modified.
