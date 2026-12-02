# Generate Store Totals for Year-End Adjustment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce `store_totals` with signed totals per period, store, and reporting line while preserving year-end adjustment batch entries. Requires loading the dictionary, indexing accounts, mapping lines, and aggregating totals.

## Possible Strategies
1. **Load Dictionary**: Attach the account dictionary to unlock mapping capabilities.
2. **Index Accounts**: Build an account index to link source accounts to supplier records.
3. **Map Lines**: Assign reporting lines to source rows using the dictionary and account index.
4. **Aggregate Totals**: Generate store totals by grouping mapped rows.
5. **Publish**: Submit the final worksheet with `store_totals` as the deliverable.

## Retrieved Lessons
- **Dictionary Attachment**: Use `load_dictionary` before mapping (from `dependency-r02-r09`).  
- **Account Indexing**: `index_accounts` is required to enable accurate mapping (from `dependency-r02-r05`).  
- **Mapping Workflow**: `map_lines` depends on both `account_index` and `dictionary_attached` (from `dependency-r02-r17`).  
- **Aggregation**: `aggregate` produces `store_totals` directly from mapped rows (from `dependency-r02-r08`).  

## Execution Checklist
- **Check Dictionary**: Use `inspect` to confirm `dictionary_attached` is available. If not, call `load_dictionary`.  
- **Index Accounts**: Execute `index_accounts` to create `account_index` (required for `map_lines`).  
- **Map Lines**: Apply `map_lines` to `source_rows` using `account_index` and `dictionary_attached` to produce `mapped_rows`.  
- **Aggregate Totals**: Use `aggregate` to generate `store_totals` from `mapped_rows`.  
- **Publish**: Call `publish` once `store_totals` is available, ensuring year-end adjustments are preserved in signed totals.  

## Cautions
- **Work Unit Limits**: 4 work units are allocated (1 for `load_dictionary`, 1 for `index_accounts`, 1 for `map_lines`, 1 for `aggregate`).  
- **Prerequisite Order**: `dictionary_attached` and `account_index` must be available before `map_lines`.  
- **No Redundant Expansions**: `period_expanded` and `store_expanded` are already in `starting_stock`; avoid unnecessary expansions.  
- **Preserve Adjustments**: Verify `store_totals` includes signed amounts for year-end adjustments before publishing.  

Current observations and environment feedback always override this skill.