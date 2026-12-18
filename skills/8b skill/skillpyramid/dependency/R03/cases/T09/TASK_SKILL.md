# Source Posting Register

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Financial Data Preparation: Generate source_rows with period, store, source account, and signed amount from the base worksheet

## Possible Strategies
1. Expand store, account, and period groups sequentially to unlock source_rows
2. Verify required outputs are available before publishing
3. Check resource constraints before final publication

## Retrieved Lessons
- Use expand-group for sequential group expansion (store → account → period)
- Ensure dictionary_attached is available for account expansion
- Avoid redundant expansions of already-open groups
- Confirm source_rows availability before publishing

## Execution Checklist
1. **Check Initial State**: Confirm base_worksheet is available and initially_missing_outputs includes source_rows
2. **Expand Store**: Apply `expand_store` to open store group (produces store_expanded)
3. **Expand Account**: Apply `expand_account` to open account group (produces account_expanded)
4. **Expand Period**: Apply `expand_period` to open period group (produces period_expanded)
5. **Verify Outputs**: Check available_outputs contains store_expanded, account_expanded, period_expanded
6. **Check Resources**: Confirm remaining_calls (≥1) and work_units (≥1) before final action
7. **Publish**: Execute `publish` when source_rows appears in available_outputs

## Cautions
- Do not expand groups that are already open
- Ensure dictionary_attached is available before account expansion
- Verify source_rows appears in available_outputs before publishing
- Monitor work_units: publication costs 0 units but requires at least 1 remaining
- Do not perform unnecessary aggregations (store_totals) if source_rows is directly available

Current observations and environment feedback always override this skill.