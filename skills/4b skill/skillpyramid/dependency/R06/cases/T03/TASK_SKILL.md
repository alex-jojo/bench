# Map Source Rows to Reporting Lines

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts by applying the `map_lines` tool after expanding required groups and loading dictionaries, ensuring the deliverable `mapped_rows` is produced without overwriting critical data.

## Possible Strategies
1. **Expand Store Group**: Use `expand_store` to contextualize source rows for accurate mapping.
2. **Load Account Dictionary**: Apply `load_dictionary` to establish the account mapping framework.
3. **Build Account Index**: Use `index_accounts` to link source accounts to supplier records.
4. **Assign Reporting Lines**: Execute `map_lines` to generate `mapped_rows` while preserving `source_rows` through explicit state checks.
5. **Publish Result**: Submit the worksheet via `publish` when `mapped_rows` is confirmed.

## Retrieved Lessons
- **tool-based-output-publication**: Apply a tool to generate an output and publish it directly if the deliverable is met.
- **dependency-r06-r06**: Sequence `load_dictionary`, `index_accounts`, and `map_lines` to produce `mapped_rows` with valid dependencies.
- **dependency-r06-r20**: Preserve `source_rows` explicitly before applying `map_lines` to avoid publication failures.

## Execution Checklist
1. **Check for `source_rows`**: Ensure `source_rows` is present in `available_outputs`. If missing, verify the `base_worksheet` contains it (as per starting stock).
2. **Load Dictionary**: Execute `load_dictionary` to attach the account dictionary (pre-attached in starting stock, but explicitly called if missing).
3. **Expand Store**: Run `expand_store` to enable contextual mapping of source rows.
4. **Build Account Index**: Apply `index_accounts` to link source accounts to supplier records.
5. **Assign Reporting Lines**: Use `map_lines` to generate `mapped_rows`, ensuring `source_rows` is not overwritten.
6. **Publish**: Submit the worksheet via `publish` when `mapped_rows` is present in `available_outputs`.

## Cautions
- **Preserve `source_rows`**: Never apply `map_lines` without confirming `source_rows` is explicitly retained.
- **Avoid Redundant Expansions**: Only expand groups (e.g., `store_expanded`) if necessary for mapping, as redundant expansions waste work units.
- **Check Prerequisites**: Ensure `dictionary_attached` and `account_index` are available before applying `map_lines`.
- **Publication Condition**: `publish` succeeds only when `mapped_rows` is present, not when other outputs (e.g., `store_totals`) are generated.

Current observations and environment feedback always override this skill.