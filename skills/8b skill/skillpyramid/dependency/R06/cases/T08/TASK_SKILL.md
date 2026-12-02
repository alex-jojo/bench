# Generate Store Totals for Year-End Adjustments

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store totals (`store_totals`) per period, store, and reporting line while preserving year-end adjustment batch entries as separate entries.

## Possible Strategies
1. Load the account dictionary (`load_dictionary`) to attach metadata.
2. Index source accounts (`index_accounts`) to link records.
3. Expand period and store groups (`expand_period`, `expand_store`) to enable aggregation.
4. Map lines to reporting structure (`map_lines`) using indexed accounts and expanded groups.
5. Aggregate totals (`aggregate`) to produce `store_totals` with required grouping keys.
6. Publish the final output once all prerequisites are met.

## Retrieved Lessons
- **Prerequisite Order**: `load_dictionary` must precede `index_accounts` (dependency-r06-r07).  
- **Group Expansion**: Period and store expansions are required for aggregation (dependency-r06-r07).  
- **Mapping Dependency**: `map_lines` requires `source_rows` (starting_stock) and `dictionary_attached` (generated via `load_dictionary`) (dependency-r06-r10).  
- **Single-Use Constraints**: Expansions and aggregations are irreversible (direct-group-expansion).  

## Execution Checklist
1. **Check Dictionary**: Confirm `dictionary_attached` is missing (initially_missing_outputs includes it).  
   - If missing: `load_dictionary` (costs 1 call, 0 work units).  
2. **Index Accounts**: Ensure `account_index` is missing.  
   - If missing: `index_accounts` (costs 1 call, 1 work unit).  
3. **Expand Groups**: Verify `period_expanded` and `store_expanded` are present (starting_stock includes them).  
4. **Map Lines**: Confirm `mapped_rows` is missing.  
   - If missing: `map_lines` (costs 1 call, 1 work unit).  
5. **Aggregate Totals**: Ensure `store_totals` is missing.  
   - If missing: `aggregate` (costs 1 call, 1 work unit).  
6. **Publish**: Validate `store_totals` is present and matches the target structure.  
   - If valid: `publish` (costs 1 call, 0 work units).  

## Cautions
- **Preserve Adjustments**: Avoid aggregating year-end adjustments; ensure `mapped_rows` retains separate entries.  
- **Prerequisite Failures**: If `map_lines` fails (e.g., missing `dictionary_attached`), retry `load_dictionary` before proceeding.  
- **Work Unit Limits**: With 4 work units, prioritize critical steps (`index_accounts`, `map_lines`, `aggregate`).  
- **Single-Use Risk**: Reapplying `expand_period`/`expand_store` after outputs are available voids the candidate.  

Current observations and environment feedback always override this skill.