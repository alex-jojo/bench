# Process Worksheet for Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Financial reporting task requiring signed totals per period and store. The goal is to generate `store_totals` by expanding relevant groups and applying aggregation.

## Possible Strategies
1. **Expand Period and Store Groups**: Use `expand_period` and `expand_store` to unlock necessary data structures.
2. **Aggregate Data**: Apply `aggregate` to produce `store_totals` from the expanded groups.
3. **Publish**: Submit the worksheet once `store_totals` is confirmed.

## Retrieved Lessons
- **dependency-r05-r08**: Expanding account, period, and store groups in sequence is sufficient for publication when starting stock includes `base_worksheet`, `account_index`, and `dictionary_attached`.
- **dependency-r05-r06**: `index_accounts`, `load_dictionary`, and `map_lines` are required to generate `mapped_rows`, but this skill focuses on `store_totals` via aggregation.
- **dependency-r05-r01**: `expand_account` alone can trigger publication if `account_expanded` is present, but this task requires period and store expansions.

## Execution Checklist
1. **Expand Period Group**: Use `expand_period` to open the period group (produces `period_expanded`).
2. **Expand Store Group**: Use `expand_store` to open the store group (produces `store_expanded`).
3. **Aggregate Data**: Apply `aggregate` to produce `store_totals` (produces `store_totals`).
4. **Publish**: Use `publish` to submit the worksheet once `store_totals` is confirmed.

## Cautions
- **Avoid Reapplying Operations**: Once a tool is used (e.g., `expand_period`), it cannot be reapplied.
- **Verify Prerequisites**: Ensure `account_index` and `dictionary_attached` are available before mapping lines, though this skill focuses on aggregation.
- **Check for Missing Outputs**: Confirm `store_totals` is present before publishing; otherwise, recheck expansions or aggregation steps.
- **Work Unit Constraints**: Use work units efficiently, as each operation consumes one unit.

Current observations and environment feedback always override this skill.