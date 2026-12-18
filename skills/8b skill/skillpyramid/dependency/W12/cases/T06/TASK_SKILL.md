# Form Core Direct Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:form_core` directly using the `form_core` tool when no prerequisites are needed and the target output is standalone.

## Possible Strategies
1. Execute `form_core` directly since no prerequisites are required
2. Verify `output:form_core` availability through inspection
3. Submit the completed workpiece using `finish_work_order`

## Retrieved Lessons
- **dependency-w12-r02**: Confirms `form_core` can be executed directly when `output:treat_core` is available in starting_stock. While this case lacks `treat_core`, the skill's core logic applies to direct tool application when inputs are available.
- **direct-tool-application**: Provides the pattern for invoking tools directly when required inputs are present. This skill adapts that pattern to the specific case of `form_core`.

## Execution Checklist
1. **Confirm starting_stock**: Ensure no prior processing operations are listed
2. **Execute tool**: Run `form_core` to produce `output:form_core`
3. **Verify output**: Use `inspect` to confirm `output:form_core` is available in available_outputs
4. **Submit workpiece**: Use `finish_work_order` to submit the completed output

## Cautions
- **Prerequisite check**: Ensure no hidden dependencies exist in starting_stock that could invalidate this approach
- **Work unit availability**: Confirm sufficient work_units (minimum 1) for tool execution
- **Submission tool**: Use `finish_work_order` instead of `deliver` since this is a local order requiring only `output:form_core`

Current observations and environment feedback always override this skill.