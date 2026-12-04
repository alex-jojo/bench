# Aggregate Mapped Rows for Store Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `store_totals` by mapping source rows to reporting lines and aggregating by period, store, and reporting line dimensions. Preserves year-end adjustment entries as separate records.

## Possible Strategies
1. Confirm `source_rows` is available from starting_stock
2. Apply `map_lines` to assign reporting lines to source postings
3. Use `aggregate` with grouping keys (period, store, reporting_line)
4. Validate output meets deliverable requirements

## Retrieved Lessons
- **expand-group-for-output-materialization**: Leverages pre-expanded account/period/store groups from starting_stock
- **dependency-r04-r20**: Follows mapping→aggregation workflow for period/store/account dimensions
- **dependency-r04-r06**: Uses `map_lines` for reporting line assignment before aggregation

## Execution Checklist
1. [Inspect] Confirm `source_rows` is in available_outputs (already present in starting_stock)
2. [map_lines] Assign reporting lines to source postings (costs 1 work unit)
3. [aggregate] Produce store totals with grouping keys: period, store, reporting_line (costs 1 work unit)
4. [Inspect] Validate `store_totals` contains one signed total per period/store/reporting_line combination
5. [publish] Submit worksheet when deliverable requirements are met

## Cautions
- Avoid redundant expansion operations as starting_stock already includes expanded groups
- Ensure work_units ≥ 2 (map_lines + aggregate) before execution
- Maintain year-end adjustment entries as separate records during aggregation (do not merge them with regular postings)
- If `dictionary_attached` is required for mapping, ensure it is available before executing `map_lines`

Current observations and environment feedback always override this skill.