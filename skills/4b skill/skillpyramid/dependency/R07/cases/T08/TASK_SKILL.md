# Ledger Close: Period-Store Aggregation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Perform financial aggregation to generate period-store totals while preserving the year-end adjustment batch's separate entries.

## Possible Strategies
1. Confirm availability of required expanded groups (period and store)
2. Apply aggregation with period and store as grouping keys
3. Verify output structure matches target requirements

## Retrieved Lessons
- Use `aggregate` tool for grouping totals
- Maintain batch entry separation through proper grouping
- Verify output structure matches target requirements

## Execution Checklist
1. Check that `store_expanded` is available (confirmed in starting stock)
2. Apply `aggregate` with grouping keys "period" and "store" to produce `store_totals`
3. Verify `store_totals` contains one entry per period-store combination
4. Confirm batch entries remain separate as required
5. Publish when worksheet meets deliverable criteria

## Cautions
- Avoid over-aggregation that merges year-end adjustment entries
- Ensure work units are allocated efficiently (aggregate costs 1 unit)
- Verify period and store grouping keys are correctly specified
- Current observations override any predefined steps