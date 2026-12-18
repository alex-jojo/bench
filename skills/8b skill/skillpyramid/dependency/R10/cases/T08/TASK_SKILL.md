# Generate Store Totals from Source

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store-level totals (`store_totals`) grouped by period and reporting line from source data, ensuring year-end adjustment batch entries remain separate and unaltered.

## Possible Strategies
1. Load the account dictionary to enable mapping
2. Index accounts to create linkage between source data and supplier records
3. Map source rows to reporting lines using the account index
4. Aggregate mapped data into store totals by period and reporting line
5. Publish the final totals while preserving adjustment batch entries

## Retrieved Lessons
- **map-lines-and-aggregate**: Requires mapping source data to reporting lines and aggregating totals
- **expand-group-and-publish**: Provides pattern for finalizing outputs with publication
- **dependency-r10-r05**: Demonstrates indexing with group expansion workflow
- **dependency-r10-r19**: Shows how to generate account index with group expansion

## Execution Checklist
1. **Load Dictionary**: 
   - Check if `dictionary_attached` is in `available_outputs`
   - If missing, execute `load_dictionary`

2. **Index Accounts**: 
   - Confirm `account_index` is available via `inspect`
   - If missing, execute `index_accounts`

3. **Map Lines**: 
   - Verify `mapped_rows` exists in `available_outputs`
   - If missing, execute `map_lines` using `account_index` and `source_rows`

4. **Aggregate Totals**: 
   - Check for `store_totals` in `available_outputs`
   - If missing, execute `aggregate` with grouping keys: store, period, reporting line

5. **Publish**: 
   - Confirm `store_totals` is valid and all prerequisites are met
   - Execute `publish` to submit final output

## Cautions
- **Preserve Adjustments**: Ensure year-end adjustment entries remain separate in `source_rows` and are not merged during aggregation
- **No Double Expansion**: Avoid redundant group expansions since `store_expanded`, `period_expanded` are already in `starting_stock`
- **Single Publication**: `publish` ends the order immediately - verify all outputs are complete before finalizing
- **Resource Limits**: Monitor remaining calls (6) and work units (4) to avoid exceeding limits during processing

Current observations and environment feedback always override this skill.