# Ledger Close Store Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store-level financial totals across periods and reporting lines using accounting worksheet tools, ensuring compliance with required deliverables.

## Possible Strategies
1. Verify foundational dictionary and account index are loaded
2. Sequentially expand period, store, and account groups to generate source_rows
3. Map source rows to reporting lines using account index
4. Aggregate totals by period, store, and reporting line
5. Publish finalized store_totals output

## Retrieved Lessons
- Use `load-dictionary-and-index-accounts` to ensure dictionary_attached and account_index are available
- Expand groups in period → store → account order to comply with outermost group constraints
- Map lines using `map_lines` after group expansions complete
- Aggregate with `aggregate` to produce store_totals

## Execution Checklist
1. **Verify Prerequisites**: Confirm `dictionary_attached` and `account_index` are in available_outputs (already in starting_stock)
2. **Expand Groups**:
   - Apply `expand_period` to open period group
   - Apply `expand_store` to open store group
   - Apply `expand_account` to unlock account details
3. **Map Lines**: Use `map_lines` to assign reporting lines to source rows
4. **Aggregate Totals**: Execute `aggregate` to compute totals by period, store, and reporting line
5. **Publish**: Submit worksheet for delivery using `publish` when `store_totals` appears in available_outputs

## Cautions
- Ensure all group expansions complete before mapping
- Verify work_units remain ≥1 for aggregation (starting with 5, 3 remaining after expansions)
- Avoid reapplying completed operations (e.g., already expanded groups)
- Confirm no duplicate processing of completed outputs
- If any step fails, inspect available_outputs and retry missing prerequisites

Current observations and environment feedback always override this skill.