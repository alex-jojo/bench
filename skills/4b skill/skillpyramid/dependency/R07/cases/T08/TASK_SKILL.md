# Ledger Close: Aggregate Totals for Period, Store, and Reporting Line

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate signed totals per period, store, and reporting line while preserving year-end adjustment batch entries, ensuring correct signing and batch integrity.

## Possible Strategies
1. **Confirm Pre-Expanded Groups**: Verify `period_expanded` and `store_expanded` are available (already present in starting stock).
2. **Apply Aggregation**: Use `aggregate` with grouping keys `period` and `store` to produce `store_totals`.
3. **Preserve Batch Entries**: Ensure individual entries are retained in `store_totals` as per the target requirement.

## Retrieved Lessons
- **Tool-Driven Workflow**: Leverage `aggregate` to materialize `store_totals` after confirming required group expansions.
- **Dependency Validation**: Ensure `account_expanded` and `store_expanded` are present to support accurate aggregation.

## Execution Checklist
1. **Check Available Outputs**: Confirm `period_expanded` and `store_expanded` are present (already in starting stock).
2. **Apply Aggregate Tool**: Execute `aggregate` with grouping keys `period` and `store` to generate `store_totals`.
3. **Validate Output**: Ensure `store_totals` contains signed totals per period/store while preserving batch entries.
4. **Publish Worksheet**: Use `publish` once `store_totals` is confirmed valid.

## Cautions
- **Grouping Key Accuracy**: Ensure `aggregate` is applied with correct keys (`period` and `store`) to match the target structure.
- **Single Use of Aggregate**: Do not reapply `aggregate` after it has been used, as it permanently voids the candidate.
- **Work Unit Constraints**: Use only 4 work units; avoid redundant operations.
- **Batch Preservation**: Verify `store_totals` retains individual entries as required, not just totals.

Current observations and environment feedback always override this skill.