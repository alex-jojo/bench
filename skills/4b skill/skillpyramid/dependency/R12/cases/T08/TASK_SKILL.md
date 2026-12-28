# Ledger Close: Period, Store, and Reporting Line Total

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve financial worksheets by aggregating signed totals per period, store, and reporting line, ensuring year-end adjustments remain as separate entries.

## Possible Strategies
1. **Verify Grouping Keys**: Confirm `period_expanded` and `store_expanded` are available (already in starting stock).
2. **Apply Aggregation**: Use `aggregate` to generate `store_totals` with signed values per period/store/reporting line.
3. **Preserve Adjustments**: Ensure year-end adjustments are not merged by maintaining distinct entries in totals.

## Retrieved Lessons
- **workflow-driven-deliverable-resolution**: Sequential processing of tools (expand → aggregate → publish) ensures deliverables are met.
- **dependency-r12-r07**: Load dictionary, map lines, and aggregate to produce signed totals per reporting line.

## Execution Checklist
1. **Inspect Worksheet**: Confirm `period_expanded`, `store_expanded`, and `source_rows` are available.
2. **Apply Aggregate**: Use `aggregate` with grouping keys `period`, `store`, and `reporting_line` to produce `store_totals`.
3. **Publish**: Submit worksheet for delivery when `store_totals` meet the target criteria.

## Cautions
- Ensure grouping keys include `period`, `store`, and `reporting_line` to preserve separate entries.
- Avoid reapplying already expanded groups (e.g., `expand_period`) as it voids the candidate.
- Year-end adjustments must remain unmerged; verify `store_totals` includes them as distinct entries.

Current observations and environment feedback always override this skill.