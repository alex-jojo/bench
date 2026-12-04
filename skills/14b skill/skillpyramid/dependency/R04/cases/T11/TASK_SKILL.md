# Expand-Map-Publish for Source Rows

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate source_rows containing original postings with period, store, source account, and signed amount fields via group expansion and mapping.

## Possible Strategies
1. Expand period and account groups to materialize required keys
2. Map postings to reporting lines with proper contextual data
3. Verify source_rows meets deliverable requirements
4. Publish when all criteria are satisfied

## Retrieved Lessons
- expand-group-for-output-materialization: Direct group expansion for required output materialization
- dependency-r04-r20: Posting delivery via group expansion and mapping
- dependency-r04-r10: Dictionary load enables mapping for reporting lines

## Execution Checklist
1. [Inspect] Verify current available outputs and remaining resources
2. If source_rows is missing, [Expand Period] to unlock source_rows (costs 1 work unit)
3. [Expand Account] to materialize account details (costs 1 work unit)
4. [Inspect] Confirm source_rows contains period, store, source account, and signed amount fields
5. [Publish] when all deliverable requirements are satisfied

## Cautions
- Avoid redundant expansion operations already present in starting_stock
- Ensure work_units budget (2) covers essential operations
- Verify store_expanded is already available in starting_stock
- Map only when required output fields are fully materialized
- If source_rows contains incomplete data after expansion, consider loading dictionary and mapping lines

Current observations and environment feedback always override this skill.