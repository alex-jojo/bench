# Store Close Aggregation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data Processing: Generate store totals per period, store, and reporting line by unlocking required outputs through group expansion and mapping.

## Possible Strategies
1. Expand store and period groups to unlock source_rows.
2. Load the account dictionary to enable reporting line mapping.
3. Map source_rows to reporting lines.
4. Aggregate mapped data into store_totals.
5. Publish the final output.

## Retrieved Lessons
- **group-expansion-for-output-unlocking**: Expanding `store` and `period` groups is required to unlock `source_rows`, a prerequisite for `map_lines`.
- **dependency-r12-r10**: `load_dictionary` must precede `map_lines` to ensure reporting line assignments.
- **dependency-r12-r20**: Expanding `store` and `period` groups directly enables `source_rows` without requiring `account_expanded` for this deliverable.

## Execution Checklist
1. **Expand Store Group**: Apply `expand_store` to unlock `store_expanded` and reveal `source_rows` (required for mapping).
2. **Expand Period Group**: Apply `expand_period` to unlock `period_expanded` and confirm `source_rows` is available in `available_outputs`.
3. **Load Dictionary**: Apply `load_dictionary` to attach the account dictionary (`dictionary_attached`), a prerequisite for `map_lines`.
4. **Map Lines**: Apply `map_lines` to assign reporting lines to `source_rows`, producing `mapped_rows`.
5. **Aggregate**: Apply `aggregate` to generate `store_totals` by grouping on period, store, and reporting line.
6. **Publish**: Submit the worksheet using `publish` when `store_totals` is present and no conflicting operations remain.

## Cautions
- Avoid applying `map_lines` or `aggregate` before `source_rows` and `dictionary_attached` are available (would void the candidate).
- Expansions (`expand_store`, `expand_period`) are single-use: reapplying them after success will end the order.
- Ensure `work_units` ≥ 5 (each step consumes 1 work unit; 6 total available).
- If `source_rows` does not appear after expanding store/period, verify `load_dictionary` has not been applied prematurely.

Current observations and environment feedback always override this skill.