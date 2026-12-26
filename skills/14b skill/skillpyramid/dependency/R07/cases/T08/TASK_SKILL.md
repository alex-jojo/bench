# Year-End Adjustment Worksheet Closure

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-aggregation task to deliver store_totals containing one signed total per period/store/reporting line combination, preserving year-end adjustment batch entries.

## Possible Strategies
Sequence index-accounts → map-lines → aggregate using period/store/reporting-line keys, ensuring no redundant operations. Leverage existing starting_stock (account_expanded, period_expanded, store_expanded, source_rows) to avoid unnecessary expansions.

## Retrieved Lessons
- **dependency-r07-r07**: Confirmed that index_accounts → map_lines → aggregate → publish workflow is required to generate store_totals
- **dependency-r07-r10**: Account expansion and indexing are prerequisites for mapping operations
- **dependency-r07-r08**: Source_rows depend on period/account/store group expansions, which are already present in starting_stock

## Execution Checklist
1. **Verify account index**: 
   - Use `inspect` to check if `account_index` exists. 
   - If missing, apply `index_accounts` (requires `dictionary_attached` which is in starting_stock)
2. **Confirm mapped rows**: 
   - Check if `mapped_rows` exists. 
   - If missing, apply `map_lines` (requires `source_rows` which is in starting_stock)
3. **Aggregate totals**: 
   - Apply `aggregate` with grouping keys: period, store, reporting line
4. **Publish deliverable**: 
   - Confirm `store_totals` meets requirements (one signed total per combination)
   - Apply `publish` to submit worksheet

## Cautions
- Avoid reusing already-performed operations (check via `inspect` first)
- Ensure work_units ≥4 (3 used for index/map/aggregate steps) and remaining_calls ≥6
- Maintain year-end adjustment entries as separate records during aggregation
- If `dictionary_attached` is missing, `index_accounts` will fail (check via `inspect` before execution)
- Aggregation must preserve separate entries with equal signed amounts as specified in task instruction

Current observations and environment feedback always override this skill.