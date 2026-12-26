# Reporting-Line Assignment for Original Postings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to original postings to produce the `mapped_rows` deliverable, leveraging available expanded groups and prerequisite tools.

## Possible Strategies
1. **Load Dictionary**: Attach the account dictionary (`load_dictionary`) to enable mapping.
2. **Expand Period**: Unlock period data via `expand_period` to generate `period_expanded`.
3. **Index Accounts**: Use `index_accounts` on the expanded period to create `account_index`.
4. **Map Lines**: Apply `map_lines` with `account_index` and `dictionary_attached` to produce `mapped_rows`.
5. **Publish**: Submit the worksheet once `mapped_rows` is confirmed.

## Retrieved Lessons
- **Prerequisite Chain**: `load_dictionary` → `expand_period` → `index_accounts` → `map_lines` is critical for `mapped_rows` (from `dependency-r12-r05` and `dependency-r12-r17`).
- **Period Expansion**: `expand_period` must precede `index_accounts` to unlock data for account indexing (from `dependency-r12-r09`).
- **Failure Avoidance**: Skipping `load_dictionary` or `expand_period` will block `map_lines`, as seen in `dependency-r12-r17`.

## Execution Checklist
1. **Check Dictionary**: Use `inspect` to confirm `dictionary_attached` is available. If missing, call `load_dictionary`.
2. **Expand Period**: Execute `expand_period` to generate `period_expanded` (required for `index_accounts`).
3. **Index Accounts**: Apply `index_accounts` to create `account_index` using the expanded period.
4. **Map Lines**: Run `map_lines` with `account_index` and `dictionary_attached` to produce `mapped_rows`.
5. **Validate Output**: Inspect `available_outputs` to confirm `mapped_rows` is present.
6. **Publish**: Use `publish` to submit the worksheet once `mapped_rows` is validated.

## Cautions
- **Prerequisite Order**: `expand_period` must precede `index_accounts`; skipping it blocks account indexing.
- **Dictionary Dependency**: `map_lines` fails without `dictionary_attached`, so `load_dictionary` is mandatory.
- **Resource Limits**: Use no more than 4 work units and 6 calls. Avoid redundant steps like re-expanding groups.
- **No Aggregation**: `aggregate` is irrelevant here; it produces `store_totals`, not `mapped_rows`.

Current observations and environment feedback always override this skill.