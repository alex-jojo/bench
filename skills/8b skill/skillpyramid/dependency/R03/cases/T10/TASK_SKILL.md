# Generate Store Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store totals per period and reporting line by expanding required groups, mapping accounts to lines, and aggregating results.

## Possible Strategies
1. Expand account, period, and store groups to unlock source data
2. Map source accounts to reporting lines using dictionary and index
3. Aggregate totals by period/store/reporting line

## Retrieved Lessons
- Use `expand-group` for sequential group expansion (store → account → period)
- Leverage existing `account_index` from starting_stock
- Require `dictionary_attached` for mapping
- Finalize with `aggregate` to produce `store_totals`

## Execution Checklist
1. [inspect] Verify `account_expanded`, `period_expanded`, and `store_expanded` are missing from available_outputs
2. [expand_store] Apply expand_store to generate store_expanded
3. [expand_account] Apply expand_account to generate account_expanded
4. [expand_period] Apply expand_period to generate period_expanded
5. [inspect] Confirm all three expanded groups are in available_outputs
6. [map_lines] Execute map_lines to produce mapped_rows
7. [inspect] Verify mapped_rows appears in available_outputs
8. [aggregate] Apply aggregate to generate store_totals
9. [inspect] Confirm store_totals is available in available_outputs
10. [publish] Submit worksheet for delivery

## Cautions
- Group expansions must complete before mapping
- Mapping fails if dictionary/index is missing
- Aggregation requires valid mapped_rows
- Monitor work_units (5 available) and remaining_calls (7)
- Do not reorder expansion steps
- Void order if any operation fails
Current observations and environment feedback always override this skill.