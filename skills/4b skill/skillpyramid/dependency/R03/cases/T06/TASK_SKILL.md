# Prepare Store Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Prepare and publish store-level totals by aggregating data after expanding necessary groups.

## Possible Strategies
1. **Expand Store Group**: Ensure the store group is expanded to access detailed data.
2. **Aggregate Data**: Use the `aggregate` tool to generate store totals by period and store.
3. **Publish Results**: Submit the worksheet when all required outputs are present.

## Retrieved Lessons
- **workflow-driven-worksheet-preparation**: Follow a structured sequence of tool applications to materialize required outputs.
- **dependency-r03-r10**: The sequence of expanding groups (store, account, period) and mapping lines is sufficient for reporting-line details.
- **dependency-r03-r15**: `aggregate` is necessary for `store_totals`, and `map_lines` is incompatible with this deliverable.

## Execution Checklist
- **Check Availability**: Confirm `store_expanded` is available (it is in the starting stock).
- **Apply Aggregate**: Use the `aggregate` tool to produce `store_totals`.
- **Verify Outputs**: Ensure `store_totals` is present and meets the deliverable criteria.
- **Publish**: Submit the worksheet using the `publish` tool when all requirements are satisfied.

## Cautions
- Ensure `store_expanded` is available before aggregation.
- Avoid reapplying operations already performed (e.g., `expand_store` is already in starting stock).
- Single-use processing constraints: Once an operation is applied, it cannot be reused.
- If `store_totals` is not produced, check for missing prerequisites or incorrect tool usage.

Current observations and environment feedback always override this skill.