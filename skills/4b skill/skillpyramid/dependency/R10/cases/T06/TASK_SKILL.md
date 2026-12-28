# Store Period Aggregate Deliverable

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate period-specific store totals by expanding period groups and applying aggregation, ensuring the final output meets the required deliverable criteria.

## Possible Strategies
1. **Expand Period Group**: Use `expand_period` to materialize period-level data, enabling period-based aggregation.
2. **Aggregate Data**: Apply `aggregate` to produce `store_totals` with period and store grouping.
3. **Publish Result**: Submit the worksheet when `store_totals` is generated, confirming it meets the deliverable requirements.

## Retrieved Lessons
- **deliverable-materialization-pattern**: Sequential tool application (expand_period → aggregate → publish) ensures dependencies are respected.
- **dependency-r10-r07**: Validates that `aggregate` and `publish` are critical steps for final deliverables, with no irreversible failures.

## Execution Checklist
- **Check Period Expansion**: Confirm `period_expanded` is available. If not, execute `expand_period`.
- **Apply Aggregation**: Use `aggregate` to generate `store_totals` with period and store grouping.
- **Publish Output**: Submit the worksheet via `publish` when `store_totals` is present and meets deliverable criteria.

## Cautions
- **Order Dependency**: Ensure `expand_period` is completed before `aggregate` to avoid invalid grouping.
- **Avoid Redundancy**: Do not reapply tools (e.g., `aggregate`) already performed by the supplier, as this voids the candidate.
- **Resource Constraints**: Monitor work units and release candidates to prevent premature termination.
- **Initial State**: The starting stock includes `store_expanded`, but period-specific totals require explicit period expansion.

Current observations and environment feedback always override this skill.