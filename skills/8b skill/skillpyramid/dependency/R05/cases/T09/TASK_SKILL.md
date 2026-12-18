# Generate Source Rows from Base Worksheet

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Prepare the worksheet to deliver source_rows containing period, store, source account, and signed amount for each original posting by expanding account, period, and store groups after dictionary attachment.

## Possible Strategies
1. Load the account dictionary to enable group expansions
2. Sequentially expand account, period, and store groups to unlock source data
3. Validate source_rows availability via inspection
4. Publish source_rows when worksheet meets deliverable requirements

## Retrieved Lessons
- **expand-groups-for-source-rows**: Requires dictionary attachment before group expansions and directly publishes source_rows after expansions
- **dependency-r05-r13**: Confirms dictionary attachment and period expansion prerequisites before store expansion
- **dependency-r05-r20**: Generates source_rows by expanding store group after dictionary attachment

## Execution Checklist
1. **Check dictionary status**: Use `inspect` to confirm `dictionary_attached` is in `available_outputs` (required for all expansions)
2. **Expand account group**: Call `expand_account` to produce `account_expanded` (mandatory prerequisite for source_rows)
3. **Expand period group**: Call `expand_period` to produce `period_expanded` (mandatory prerequisite for source_rows)
4. **Expand store group**: Call `expand_store` to produce `store_expanded` (mandatory prerequisite for source_rows)
5. **Validate source_rows**: Use `inspect` to confirm `source_rows` appears in `available_outputs`
6. **Publish deliverable**: Call `publish` when worksheet contains complete source_rows with required fields

## Cautions
- **Prerequisite dependency**: Cannot expand groups without successful `dictionary_attached`
- **Single-use operations**: Cannot reapply `load_dictionary` or expansions after successful execution
- **Work unit limit**: 3 work units allocated for expansions (each expansion costs 1 work unit)
- **Call limit**: 5 remaining calls (1 for dictionary + 3 expansions + 1 publish)
- **Failure mode**: Any missing prerequisite voids the candidate

Current observations and environment feedback always override this skill.