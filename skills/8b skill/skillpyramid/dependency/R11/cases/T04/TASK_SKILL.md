# Generate Store Totals with Group Expansion and Line Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce `store_totals` for the deliverable "Deliver one signed total per period, store and reporting line" by expanding the store group, mapping reporting lines, and aggregating data.

## Possible Strategies
1. Expand the store group using `expand_store` to enable grouping by store.
2. Load the account dictionary with `load_dictionary` to map source accounts to reporting lines.
3. Build an account index with `index_accounts` to link supplier records to reporting lines.
4. Map original postings to reporting lines using `map_lines` with the dictionary and index.
5. Aggregate mapped data into `store_totals` using `aggregate` for period, store, and reporting line grouping.
6. Publish `store_totals` once all prerequisites are met.

## Retrieved Lessons
- **Expand Store First**: Use `expand_store` to create `store_expanded` as the foundation for grouping (from `dependency-r11-r07`).
- **Map Lines with Dictionary**: Load the dictionary (`load_dictionary`) before mapping (`map_lines`) to ensure accurate line assignments (from `dependency-r11-r17`).
- **Avoid Redundant Expansions**: Only expand the store group; period or account expansions are unnecessary for this deliverable (from `direct-group-expansion`).

## Execution Checklist
- **Check Initial State**: Confirm `base_worksheet` is available and `store_expanded` is missing (initially_missing_outputs).
- **Expand Store**: Use `expand_store` to generate `store_expanded` (costs 1 call).
- **Load Dictionary**: Apply `load_dictionary` to attach the account dictionary (costs 1 call).
- **Index Accounts**: Run `index_accounts` to create `account_index` (costs 1 call).
- **Map Lines**: Execute `map_lines` to produce `mapped_rows` (costs 1 call).
- **Aggregate Totals**: Use `aggregate` to generate `store_totals` (costs 1 call).
- **Publish**: Submit `store_totals` via `publish` once all outputs are present (costs 1 call).

## Cautions
- **Work Unit Limits**: Ensure 7 work units remain after expansion and aggregation (initially 7 available).
- **No Redundant Steps**: Skip period or account expansions unless explicitly required by the deliverable.
- **Prerequisite Order**: Load the dictionary before mapping lines to avoid missing `dictionary_attached`.
- **Single Group Expansion**: Only expand the store group; period or account expansions are not needed for this task.

Current observations and environment feedback always override this skill.