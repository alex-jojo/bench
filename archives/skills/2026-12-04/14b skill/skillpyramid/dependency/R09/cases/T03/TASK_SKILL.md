# Reporting-Line Mapping Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data Mapping with Prerequisite Expansion to deliver `mapped_rows` (original postings with reporting lines assigned)

## Possible Strategies
Expand account group to expose source rows, then apply mapping operation directly to achieve required output

## Retrieved Lessons
- **dependency-r09-r05**: Confirmed that `expand_account` must be executed before `map_lines` to generate `source_rows` as prerequisite
- **dependency-r09-r15**: Validated that `map_lines` cannot be applied without `source_rows`, which are only available after `expand_account`

## Execution Checklist
1. Confirm `account_expanded` is missing from available_outputs
2. Execute `expand_account` to generate `source_rows` (required prerequisite for mapping)
3. Verify `source_rows` appears in available_outputs after expansion
4. Apply `map_lines` to assign reporting lines to original postings, producing `mapped_rows`
5. Confirm `mapped_rows` meets deliverable requirements
6. Execute `publish` to submit completed worksheet

## Cautions
- Avoid redundant expansion operations (e.g., expanding store/period groups if not required)
- Ensure sufficient work_units remain for mapping step (requires 1 work unit)
- Do not apply `map_lines` before `expand_account` as it will void the candidate
- Publication is only valid when `mapped_rows` is present in available_outputs

Current observations and environment feedback always override this skill.