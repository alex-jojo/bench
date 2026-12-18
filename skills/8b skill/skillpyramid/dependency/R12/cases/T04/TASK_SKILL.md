# Generate Store Totals for Reporting Lines

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate signed store totals per period and reporting line by expanding necessary groups, mapping source data to reporting lines using an attached dictionary, and aggregating results.

## Possible Strategies
1. Load the account dictionary to enable mapping operations
2. Expand period, store, and account groups to unlock source data
3. Map source rows to reporting lines using the dictionary
4. Aggregate mapped data by period, store, and reporting line
5. Publish the final store totals

## Retrieved Lessons
- **dependency-r12-r07**: Use dictionary-mapped data for totals generation with `map_lines` and `aggregate`
- **dependency-r12-r08**: Expand groups to produce source_rows before mapping
- **dependency-r12-r10**: Ensure dictionary attachment before group expansions and mapping

## Execution Checklist
1. **Load Dictionary**: Call `load_dictionary` if `dictionary_attached` is missing
   - Verify `dictionary_attached` appears in `available_outputs` after this step
2. **Expand Groups**: 
   - Call `expand_period` to open period group
   - Call `expand_store` to open store group
   - Call `expand_account` to open account group (if required for source_rows)
3. **Map Data**: Execute `map_lines` to assign reporting lines to postings
   - Confirm `mapped_rows` is produced and `source_rows` is available via `inspect`
4. **Aggregate Totals**: Run `aggregate` using `mapped_rows` and `store_expanded` to produce `store_totals`
5. **Publish**: Call `publish` when `store_totals` is confirmed in `available_outputs`

## Cautions
- Cannot proceed without `dictionary_attached` (ensure it's loaded first)
- Verify all required groups (`period_expanded`, `store_expanded`, `account_expanded`) are available before mapping
- Aggregation fails if `mapped_rows` or grouping keys are incomplete
- Publication ends the order immediately upon submission
- Work units and calls are limited - optimize step order to avoid exceeding resources

Current observations and environment feedback always override this skill.