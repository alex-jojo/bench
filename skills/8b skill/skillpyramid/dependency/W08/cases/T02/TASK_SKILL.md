# Produce Formed Core Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:form_core` directly using the form_core tool when no prior processing steps are needed.

## Possible Strategies
1. Execute the `form_core` tool to generate the required output.
2. Verify the output is available via inspection.
3. Submit the completed workpiece using the `finish_work_order` tool.

## Retrieved Lessons
- **dependency-w08-r02**: Confirms `form_core` is a standalone step when no prerequisites are required.
- **treat-core-production**: Highlights that `treat_core` is a separate process and not required here.

## Execution Checklist
- **Step 1**: Run `form_core` to produce `output:form_core`.
- **Step 2**: Use `inspect` to confirm `output:form_core` is in `available_outputs`.
- **Step 3**: Submit via `finish_work_order` when `output:form_core` is confirmed.

## Cautions
- Avoid unnecessary steps like core treatment or calibration.
- Ensure `form_core` is the only required operation.
- Do not repeat `form_core` after completion to prevent candidate_void failure.

Current observations and environment feedback always override this skill.