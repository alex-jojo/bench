# Generate Store Totals from Expanded Period

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce store totals grouped by period, store, and reporting line using the expanded period group and aggregation.

## Possible Strategies
1. Confirm period_expanded is available (already in starting_stock)
2. Expand store group to create store_expanded
3. Aggregate store_expanded to produce store_totals with period and reporting line context

## Retrieved Lessons
- Use `expand_store` to create store_expanded from base_worksheet
- Use `aggregate` to calculate totals for period, store, and reporting line groupings
- Ensure `period_expanded` is already available from starting_stock

## Execution Checklist
- [ ] Inspect available outputs to confirm period_expanded exists
- [ ] Execute `expand_store` to generate store_expanded
- [ ] Execute `aggregate` to produce store_totals
- [ ] Publish final worksheet with store_totals

## Cautions
- Assumes period_expanded is sufficient for period grouping
- Requires store_expanded to be created before aggregation
- No direct accounting for reporting lines in this path; ensure mapping is handled separately
- Verify all prerequisites (work units, calls) are available before execution

Current observations and environment feedback always override this skill.