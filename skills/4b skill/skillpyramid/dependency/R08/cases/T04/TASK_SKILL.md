# Hierarchical Grouping and Aggregation for Publication

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Define a reusable workflow for expanding period, account, and store groups in sequence to enable data processing and publication of deliverables like `store_totals`. The goal is to generate totals per period, store, and reporting line.

## Possible Strategies
1. **Expand Groups Sequentially**: Apply `expand_period`, then `expand_account`, then `expand_store` to materialize `period_expanded`, `account_expanded`, and `store_expanded`.
2. **Aggregate Totals**: Use `aggregate` to produce `store_totals` by grouping on period, store, and reporting line.
3. **Publish**: Submit the worksheet for publication once all prerequisites are satisfied.

## Retrieved Lessons
- **Hierarchical Grouping**: Expand groups in the order period → account → store to avoid candidate voiding.
- **Aggregation**: Use `aggregate` with grouping keys to generate totals for the required deliverable (`store_totals`).
- **Publication**: Ensure `store_totals` is explicitly validated before submitting the worksheet.

## Execution Checklist
1. **Expand Period Group**: Use `expand_period` to open the period group and generate `period_expanded`.
2. **Expand Account Group**: Use `expand_account` to open the account group and generate `account_expanded`.
3. **Expand Store Group**: Use `expand_store` to open the store group and generate `store_expanded`.
4. **Aggregate Totals**: Apply `aggregate` to produce `store_totals` by grouping on period, store, and reporting line.
5. **Publish**: Use `publish` to submit the worksheet for publication once all deliverables are validated.

## Cautions
- **Order of Expansion**: Expand groups in the sequence period → account → store to avoid invalidating prior operations.
- **Single-Use Processing**: Reapplying tools like `expand_account` or `aggregate` voids the candidate.
- **Validation**: Ensure `store_totals` meets the required criteria before publishing.
- **Resource Constraints**: Use available work units efficiently, as each operation consumes one work unit.

Current observations and environment feedback always override this skill.