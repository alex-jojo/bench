# Assign Reporting Lines to Source Accounts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign a reporting line to each source account through the map_lines tool to generate the required output mapped_rows.

## Possible Strategies
1. **Direct Mapping**: Use the map_lines tool directly on available source_rows to assign reporting lines, as it directly produces the required output.
2. **Preparation Checks**: Ensure necessary prerequisites (e.g., source_rows availability) are met before applying map_lines.
3. **Minimal Expansion**: If expansions (account, period, store) are missing, prioritize expanding them first to enable mapping.

## Retrieved Lessons
- **group-oriented-workflow-for-worksheet-preparation**: Use map_lines directly for output generation when prerequisites are met.
- **dependency-r06-r10**: Reporting lines require period_expanded, store_expanded, and account_index, but these can be bypassed if source_rows are available.

## Execution Checklist
1. **Check Availability**: Confirm source_rows are present in available_outputs (initially available per task context).
2. **Apply map_lines**: Use the map_lines tool to assign reporting lines to source_rows, producing mapped_rows.
3. **Publish**: Submit the worksheet for delivery once mapped_rows are generated and no irreversible failures occur.

## Cautions
- **Prerequisite Dependency**: If source_rows are missing, the task cannot proceed. Ensure they are available before applying map_lines.
- **Irreversible Operations**: Avoid reapplying expansions (expand_account, expand_period, expand_store) once applied, as they are single-use.
- **Conflict Avoidance**: Do not use aggregate or other tools that might overwrite mapped_rows (e.g., store_totals).
- **Environment Feedback**: Current observations override the skill; adapt steps if unexpected outputs or failures occur.

Current observations and environment feedback always override this skill.