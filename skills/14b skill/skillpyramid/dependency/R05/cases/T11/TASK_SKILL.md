# Worksheet Source Row Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate worksheet source rows with period, store, source account, and signed amount details when starting stock includes account_expanded but not source_rows.

## Possible Strategies
1. Expand period and store groups to materialize posting details
2. Verify source_rows output appears in available_outputs
3. Submit via publish when criteria are satisfied

## Retrieved Lessons
- From dependency-r05-r08: Expanding account, period, and store groups generates source_rows directly
- From group-expansion-key-materialization: Expanding relevant groups produces required key outputs when deliverable needs expanded group state
- From dependency-r05-r20: Expanding store group enables source_rows but may require additional steps for complete publication

## Execution Checklist
1. [Check] Confirm account_expanded is present in starting_stock
2. [Act] If period_expanded is missing, apply expand_period
3. [Act] Apply expand_store to generate store_expanded
4. [Check] Verify source_rows appears in available_outputs
5. [Act] Use publish when source_rows meets deliverable requirements

## Cautions
- Work units are limited to 2, requiring careful selection of operations
- Expanding groups may have prerequisites not yet validated
- Publication should only occur when all required output fields are present
- If source_rows remains missing after expansion, consider mapping lines with dictionary attachment

Current observations and environment feedback always override this skill.