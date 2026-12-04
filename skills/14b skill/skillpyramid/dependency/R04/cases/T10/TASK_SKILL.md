# Store Total Delivery Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Deliver `store_totals` by expanding account/period groups, mapping postings to reporting lines, and aggregating results.  

## Possible Strategies  
1. Expand account/period groups to unlock source data.  
2. Use existing `dictionary_attached` for mapping.  
3. Map postings to reporting lines.  
4. Aggregate mapped rows into period-store-line totals.  
5. Publish when `store_totals` is complete.  

## Retrieved Lessons  
- **dependency-r04-r10**: Expanding account/period groups and loading the dictionary enables mapping.  
- **expand-group-for-output-materialization**: Use `expand_account` and `expand_period` to materialize required group outputs.  
- **dependency-r04-r20**: Group expansion + mapping + aggregation enables posting delivery.  

## Execution Checklist  
1. **Expand groups**: Apply `expand_account` and `expand_period` to unlock `account_expanded`, `period_expanded`, and source_rows (assumed unlocked via expansion).  
2. **Verify dictionary**: Confirm `dictionary_attached` is present in `starting_stock`.  
3. **Map lines**: Apply `map_lines` to source_rows, producing `mapped_rows`.  
4. **Aggregate totals**: Use `aggregate` on `mapped_rows` with grouping keys (period, store, reporting line) to generate `store_totals`.  
5. **Publish**: Submit via `publish` when `store_totals` is in `available_outputs`.  

## Cautions  
- Avoid reusing supplier-provided outputs that would void the candidate (e.g., duplicate expansions).  
- Ensure `work_units` ≥ 4 (for 2 expansions + map + aggregate).  
- Verify `source_rows` are available after group expansion; if missing, investigate missing prerequisites.  
- If `store_expanded` is required, apply `expand_store` before aggregation.  

Current observations and environment feedback always override this skill.