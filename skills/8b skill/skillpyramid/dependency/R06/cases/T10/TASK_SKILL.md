# Generate Store Totals for Reporting Lines

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce `store_totals` output by mapping source data to reporting lines and aggregating totals per period, store, and line.

## Possible Strategies
1. Use existing `account_index` and `dictionary_attached` to map source rows to reporting lines via `map_lines`.
2. Aggregate mapped data into `store_totals` using the `aggregate` tool.
3. Publish the final worksheet once all prerequisites are met.

## Retrieved Lessons
- **Mapping Dependency**: `map_lines` requires `account_index` and `dictionary_attached` (already available in starting_stock).
- **Aggregation Flow**: `aggregate` produces `store_totals` directly from `mapped_rows` without needing expanded groups.
- **Optimal Efficiency**: This sequence uses 3 calls (map_lines, aggregate, publish) and 3 work units, staying within the 5-unit limit.

## Execution Checklist
- **Confirm Prerequisites**: Ensure `account_index` and `dictionary_attached` are available (they are in starting_stock).
- **Map Lines**: Execute `map_lines` to generate `mapped_rows` (missing from initially_missing_outputs).
- **Aggregate Totals**: Apply `aggregate` to create `store_totals` (required_output).
- **Publish**: Use `publish` once `store_totals` is available and all deliverables are met.

## Cautions
- **No Expansion Needed**: This workflow avoids unnecessary group expansions (e.g., `expand_account`) since source rows are accessible via existing indexes.
- **Single Use**: `map_lines` and `aggregate` are single-use operations; reapplying them after success will fail.
- **Work Unit Limit**: 3 work units are consumed, leaving 2 units for potential verification steps.

Current observations and environment feedback always override this skill.