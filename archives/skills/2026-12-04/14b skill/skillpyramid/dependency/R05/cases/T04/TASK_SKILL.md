# Store Total Generation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data aggregation workflow to deliver store-level totals grouped by period and reporting line

## Possible Strategies
1. Expand required groups (store, period, account) to unlock data
2. Map source rows to reporting lines
3. Aggregate mapped data by period/store/reporting line
4. Publish final store totals

## Retrieved Lessons
- From expansion-tool-selection-and-application-for-output-materialization: Select expansion tools based on required output structure
- From dependency-r05-r07: Store total generation requires group expansion followed by aggregation
- From dependency-r05-r10: Reporting line assignment precedes total calculation

## Execution Checklist
1. Verify starting_stock contains base_worksheet
2. Check if account_index is missing - if so, run index_accounts
3. Expand store group using expand_store to unlock source_rows
4. Attach account dictionary using load_dictionary
5. Map source rows to reporting lines using map_lines
6. Aggregate mapped data by period/store/reporting line using aggregate
7. Confirm store_totals is available in available_outputs
8. Publish final worksheet using publish

## Cautions
- Avoid reusing already-performed expansions (will void candidate)
- Verify work unit availability before processing (7 units available)
- Ensure mapping completes before aggregation
- If account_index is missing, index_accounts must be executed first
- Publication requires store_totals to be present in available_outputs

Current observations and environment feedback always override this skill.