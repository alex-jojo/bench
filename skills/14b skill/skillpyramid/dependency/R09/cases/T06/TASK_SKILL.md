# Store Close Aggregation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Work Order Processing with Group Expansion and Aggregation to deliver store_totals with one signed total per period, store, and reporting line combination.

## Possible Strategies
1. Expand required groups (account and period) to materialize keys as prerequisites
2. Load dictionary to enable mapping operations
3. Map source rows to reporting lines
4. Aggregate mapped data by period, store, and reporting line
5. Publish when store_totals meets delivery requirements

## Retrieved Lessons
- **group-expansion-for-key-materialization**: Use expand_* tools to materialize group keys (account_expanded, period_expanded) when they are missing from starting_stock.
- **dependency-r09-r06**: Sequence of load_dictionary, map_lines, and publish operations for reporting-line detail when source_rows is available.
- **dependency-r09-r07**: Optimize by skipping redundant expansions when starting_stock already contains required group keys (store_expanded is present, but period and account keys may be missing).

## Execution Checklist
1. **Check for missing group keys**: Use `inspect` to confirm `account_expanded`, `period_expanded`, and `source_rows` are not already in `available_outputs`.
2. **Expand account group**: Apply `expand_account` to generate `account_expanded` and unlock `source_rows` (required for mapping).
3. **Expand period group**: Apply `expand_period` to generate `period_expanded` (required for grouping in aggregation).
4. **Load account dictionary**: Apply `load_dictionary` to attach the dictionary (required prerequisite for `map_lines`).
5. **Map source rows**: Apply `map_lines` using `source_rows` and the attached dictionary to produce `mapped_rows`.
6. **Aggregate by period/store/line**: Apply `aggregate` with grouping keys `period`, `store`, and `reporting_line` to produce `store_totals`.
7. **Verify deliverable**: Confirm `store_totals` meets requirements (one signed total per period/store/line combination).
8. **Publish**: Apply `publish` to submit the worksheet.

## Cautions
- Resource constraints (6 work units, 8 calls) require precise operation sequencing. Avoid redundant expansions or mappings.
- Verify grouping keys match delivery requirements before aggregation. If `period_expanded` is missing, aggregation will fail.
- If `source_rows` becomes unavailable after expansion, immediately publish before downstream operations overwrite it (as seen in dependency-r09-r20).

Current observations and environment feedback always override this skill.