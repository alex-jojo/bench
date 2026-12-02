# Year-End Adjustment Aggregation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data aggregation with mapping for year-end adjustment worksheets, producing store_totals while preserving original batch entries.

## Possible Strategies
1. Load account dictionary if missing
2. Index accounts to create account_index
3. Map source_rows to reporting lines via map_lines
4. Aggregate mapped_rows by period, store, and reporting line
5. Publish store_totals when ready

## Retrieved Lessons
- dependency-r02-r07: Reusing index-accounts-map-lines workflow (indexing + mapping) before aggregation is necessary when store_totals is required
- dependency-r02-r10: Dictionary attachment is a prerequisite for mapping operations
- dependency-r02-r08: Expansions are already in starting_stock, so avoid redundant expansions

## Execution Checklist
1. [Check] Confirm dictionary_attached exists in available_outputs (via inspect if needed)
2. [If missing] Apply load_dictionary to attach account dictionary
3. Apply index_accounts to create account_index (required for mapping)
4. Apply map_lines to produce mapped_rows (requires account_index and source_rows)
5. Apply aggregate with grouping keys: period, store, reporting_line to generate store_totals
6. Apply publish when store_totals is available in available_outputs

## Cautions
- Do not re-expand account/period/store groups already in starting_stock
- Ensure dictionary_attached is present before mapping (may require load_dictionary)
- Verify year-end batch entries remain intact in final output
- Work unit budget is tight (4 available) - avoid redundant operations
- Publication should only occur after store_totals is confirmed in available_outputs

Current observations and environment feedback always override this skill.