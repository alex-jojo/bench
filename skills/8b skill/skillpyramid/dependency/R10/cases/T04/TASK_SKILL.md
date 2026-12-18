# Map, Aggregate, and Publish Store Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `store_totals` output with signed totals per period, store, and reporting line by mapping source data, expanding required groups, and aggregating totals.

## Possible Strategies
1. Load account dictionary if not already attached
2. Index accounts to link source data to supplier keys
3. Expand period and store groups to enable grouping for totals
4. Map source rows to reporting lines using account index
5. Aggregate totals by period/store using available grouping keys
6. Publish final worksheet with validated `store_totals`

## Retrieved Lessons
- **Group Expansion First**: Use `expand_period` and `expand_store` before mapping (from `expand-group-and-publish`)
- **Prerequisite Ordering**: Index accounts before mapping (from `map-lines-and-aggregate`)
- **Single-Use Aggregation**: `aggregate` consumes work units and must be used only once (from `map-lines-and-aggregate`)

## Execution Checklist
1. **Verify Base Worksheet**: Confirm `base_worksheet` is in `available_outputs` via `inspect`
2. **Load Dictionary**: 
   - If `dictionary_attached` is missing, execute `load_dictionary`
3. **Index Accounts**: 
   - Execute `index_accounts` if `account_index` is not in `available_outputs`
4. **Expand Groups**: 
   - Execute `expand_period` to create `period_expanded`
   - Execute `expand_store` to create `store_expanded`
5. **Map Lines**: 
   - Confirm `account_index` and both expanded groups are present
   - Execute `map_lines` to produce `mapped_rows`
6. **Aggregate Totals**: 
   - Confirm `mapped_rows` is available
   - Execute `aggregate` to generate `store_totals` with period/store grouping
7. **Publish**: 
   - Verify `store_totals` is in `available_outputs`
   - Execute `publish` to finalize delivery

## Cautions
- **Prerequisite Validation**: Always check `available_outputs` before dependent operations
- **Group Expansion Order**: Expand outermost groups first (period/store before account)
- **Work Unit Management**: `aggregate` consumes 1 work unit - ensure sufficient units (minimum 1 remaining)
- **Irreversible Publication**: `publish` ends the order immediately - confirm all outputs are complete before finalizing
- **Single Expansion**: Each group expansion (period/store) requires separate operations - cannot combine in one step

Current observations and environment feedback always override this skill.