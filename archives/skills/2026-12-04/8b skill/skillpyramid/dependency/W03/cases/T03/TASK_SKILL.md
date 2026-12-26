# Direct Form Core Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce `output:form_core` directly when no prior processing steps are needed and the tool is available in the action space.

## Possible Strategies
1. Execute the `form_core` tool directly since starting_stock indicates no prior operations
2. Verify `output:form_core` is generated through inspection
3. Submit the completed work order using `finish_work_order`

## Retrieved Lessons
- Use direct tool execution when no prerequisites are required (from `direct-tool-execution`)
- Confirm output availability through inspection (from `dependency-w03-r02`)
- Use `finish_work_order` for submission when the target output is achieved (from `dependency-w03-r02`)

## Execution Checklist
- [ ] Verify `form_core` is in current action space
- [ ] Execute `form_core` tool (costs 1 work unit)
- [ ] Run `inspect` to confirm `output:form_core` in available_outputs
- [ ] Submit using `finish_work_order` when verification is complete

## Cautions
- Ensure no hidden prerequisites exist despite starting_stock indication
- Confirm `form_core` is available in current action space before execution
- Verify inspection reports show successful tool execution before submission
- Maintain sufficient work units (24 available, 1 used for form_core execution)

Current observations and environment feedback always override this skill.