# Generate Source Rows from Expansions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce source_rows containing period, store, source account, and signed amount for each original posting by expanding required groups.

## Possible Strategies
1. Expand store and account groups to unlock source_rows
2. Verify source_rows availability through inspection
3. Publish when worksheet meets deliverable criteria

## Retrieved Lessons
- Use expand_store and expand_account to unlock source_rows when period is already expanded
- Ensure no redundant expansions of existing period_expanded
- Monitor work unit consumption for limited resources

## Execution Checklist
1. **Expand Store**: Apply `expand_store` to open the store group (1 work unit)
2. **Expand Account**: Apply `expand_account` to open the account group (1 work unit)
3. **Inspect**: Use `inspect` to verify source_rows availability
4. **Publish**: Submit worksheet when source_rows are confirmed (0 work units)

## Cautions
- Limited to 2 work units: cannot perform additional expansions
- Requires period_expanded to be already available from starting_stock
- Verify source_rows availability before publishing
- No dictionary attachment needed for this specific deliverable

Current observations and environment feedback always override this skill.