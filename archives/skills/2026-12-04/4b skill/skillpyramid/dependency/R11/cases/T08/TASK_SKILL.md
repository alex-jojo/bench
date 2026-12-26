# Ledger Close: Period-Store Aggregate with Adjustment Preservation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Orchestrate deliverables that require expanding period and store groups, mapping reporting lines, and aggregating totals while preserving year-end adjustment entries, ensuring minimal processing and valid workflow.

## Possible Strategies
1. **Validate Expanded Groups**: Confirm `period_expanded` and `store_expanded` are available (preloaded in starting stock).
2. **Map Reporting Lines**: Apply `map_lines` to assign reporting lines to source rows, ensuring adjustments remain unaggregated.
3. **Aggregate Totals**: Use `aggregate` to generate `store_totals` per period/store/reporting line.
4. **Publish Results**: Submit the worksheet after validation, ensuring no conflicting operations invalidate the candidate.

## Retrieved Lessons
- **Group Expansion**: Use `expand_period`/`expand_store` if groups are not pre-expanded (though `period_expanded` and `store_expanded` are already available).
- **Line Mapping**: `map_lines` requires `index_accounts` and `expand_period` (already validated in starting stock).
- **Aggregation**: `aggregate` produces `store_totals` for grouping keys (period and store).

## Execution Checklist
1. **Inspect Worksheet**: Confirm `period_expanded` and `store_expanded` are present (starting stock includes these).
2. **Map Reporting Lines**: Apply `map_lines` to source rows to assign reporting lines. This step is critical for ensuring adjustments are preserved.
3. **Aggregate Totals**: Use `aggregate` to generate `store_totals` with one signed total per period/store/reporting line.
4. **Publish**: Submit the worksheet for delivery, ensuring `store_totals` meets the target criteria and no prior operations have voided the candidate.

## Cautions
- **Avoid Reapplying Completed Operations**: Do not re-use `index_accounts` or `expand_*` tools if they’ve already been applied (e.g., `period_expanded` is preloaded).
- **Preserve Adjustments**: Ensure year-end adjustments are not aggregated by maintaining separate entries in `source_rows`.
- **Work Unit Constraints**: Monitor remaining work units (4 available) to avoid exceeding limits during aggregation.
- **Candidate Voiding**: If `index_accounts` is applied after the supplier’s batch (already present), it voids the candidate. This must be avoided to complete the task.

Current observations and environment feedback always override this skill.