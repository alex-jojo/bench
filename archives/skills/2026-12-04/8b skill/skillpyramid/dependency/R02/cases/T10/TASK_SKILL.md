# Ledger Close: Store Totals by Period and Reporting Line

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store-level totals (`store_totals`) grouped by period, store, and reporting line using an existing base worksheet, account index, and attached dictionary.

## Possible Strategies
1. Expand period and store groups to enable granular aggregation
2. Use `aggregate` to produce store totals with required grouping
3. Validate worksheet state before publication

## Retrieved Lessons
- **Expand-group-to-expanded-output**: Use `expand_period` and `expand_store` to create required groupings for aggregation
- **dependency-r02-r12**: Confirm dictionary is attached before indexing (already satisfied in starting stock)
- **dependency-r02-r05**: Skip unnecessary expansions when grouping isn't required (not applicable here)

## Execution Checklist
1. **Confirm Dictionary Attachment**: Verify `dictionary_attached` is present (already in starting stock)
2. **Expand Period Group**: 
   - Call `expand_period` to generate `period_expanded` 
   - Check if `period_expanded` is available in available_outputs
3. **Expand Store Group**: 
   - Call `expand_store` to generate `store_expanded` 
   - Check if `store_expanded` is available in available_outputs
4. **Aggregate Totals**: 
   - Call `aggregate` to produce `store_totals` with period/store/reporting line grouping
   - Verify `store_totals` is generated after aggregation
5. **Publish**: 
   - Call `publish` to submit the worksheet as the deliverable
   - Confirm publication succeeds without voiding the candidate

## Cautions
- **Work Unit Management**: Ensure 5 work units remain after each operation (expand_period, expand_store, aggregate)
- **Group Expansion**: Required for period/store grouping in the deliverable
- **Single Use**: Each expansion and aggregation tool can only be applied once
- **Prerequisite Validation**: Confirm `period_expanded` and `store_expanded` are available before aggregation

Current observations and environment feedback always override this skill.