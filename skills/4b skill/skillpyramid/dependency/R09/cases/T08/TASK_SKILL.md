# Year-End Adjustment Totalization

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Perform financial worksheet processing to generate store_totals while preserving year-end adjustment entries.

## Possible Strategies
1. Assign reporting lines to source rows using `map_lines`
2. Aggregate by period/store/reporting line to produce store_totals
3. Publish when store_totals is generated and entries are preserved

## Retrieved Lessons
- Use `map_lines` to assign reporting lines before aggregation
- `aggregate` produces store_totals when mapped rows are available
- Preserve original entries by avoiding redundant operations

## Execution Checklist
1. Confirm `source_rows` is available in available_outputs (from starting_stock)
2. Execute `map_lines` to create mapped_rows
3. Apply `aggregate` to generate store_totals
4. Verify store_totals is present and publication is accepted
5. Publish the worksheet when deliverable criteria are met

## Cautions
- Avoid reusing operations already applied (e.g., reapplying `expand_account`)
- Ensure mapping is completed before aggregation
- Verify grouping keys match requirements (period, store, reporting line)
- Preserve original entries by not overwriting source_rows through unnecessary operations
- Check work units and calls to avoid exceeding resource limits

Current observations and environment feedback always override this skill.