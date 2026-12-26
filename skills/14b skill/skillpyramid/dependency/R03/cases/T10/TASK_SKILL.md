# Worksheet Aggregation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data aggregation to deliver store totals grouped by period and reporting line

## Possible Strategies
1. Expand nested groups (store, account, period) to expose source rows
2. Map postings to reporting lines using account index
3. Aggregate by period/store/reporting line
4. Publish final results when store_totals is available

## Retrieved Lessons
- Group expansion sequence (expand_store → expand_account → expand_period) is required to unlock source_rows (dependency-r03-r08)
- Mapping requires account_index as prerequisite (dependency-r03-r16)
- Publication should occur only after all required outputs are available (data-preparation-mapping-workflow)

## Execution Checklist
1. Verify starting_stock contains dictionary_attached and account_index (already present per initial_observation)
2. Expand groups in sequence: 
   - expand_store (produces store_expanded)
   - expand_account (produces account_expanded)
   - expand_period (produces period_expanded)
3. Confirm source_rows becomes available after expansions
4. Apply map_lines to assign reporting lines (requires account_index)
5. Use aggregate with grouping keys: period, store, reporting_line
6. Verify store_totals appears in available_outputs
7. Execute publish when deliverable is complete

## Cautions
- Do not reuse supplier-provided outputs that would void the candidate (e.g., reapplying index_accounts when account_index already exists)
- Ensure work units ≥ 3 (expands + map + aggregate) before proceeding
- Verify store_totals contains all required period/store/reporting_line combinations before publication
- If any step fails, the candidate is voided and order must restart

Current observations and environment feedback always override this skill.