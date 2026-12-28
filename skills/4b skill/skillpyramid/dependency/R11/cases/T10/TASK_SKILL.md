# Generate Store Totals Per Period and Reporting Line

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process the worksheet to generate store totals per period and reporting line using available tools, ensuring minimal calls and resource usage.

## Possible Strategies
1. **Map Reporting Lines**: Use `map_lines` to assign reporting lines to postings after indexing accounts.
2. **Aggregate Totals**: Apply `aggregate` to produce `store_totals` with period and store granularity.
3. **Publish**: Submit the worksheet once `store_totals` is generated.

## Retrieved Lessons
- **use-specific-tool-for-required-output**: Directly apply `aggregate` to generate `store_totals` after mapping.
- **dependency-r11-r07**: Use `index_accounts` and `map_lines` to prepare data for aggregation.
- **dependency-r11-r08**: Expand period/store groups if needed for grouping keys, but avoid unnecessary expansions.

## Execution Checklist
1. **Check Available Outputs**: Confirm `account_index` is present (from starting stock).
2. **Map Reporting Lines**: Execute `map_lines` to generate `mapped_rows`.
3. **Aggregate Totals**: Apply `aggregate` to produce `store_totals` with period/store granularity.
4. **Publish**: Submit the worksheet using `publish` once `store_totals` is available.

## Cautions
- **Avoid Reuse**: Do not reapply tools already used in this order (e.g., `aggregate` after `map_lines`).
- **Resource Management**: Monitor work units; ensure steps are completed within the 5-unit limit.
- **Order Sensitivity**: Ensure `map_lines` precedes `aggregate` to provide necessary data for aggregation.
- **Expansion Dependency**: Only expand period/store groups if grouping keys are explicitly required (e.g., for `source_rows`).

Current observations and environment feedback always override this skill.