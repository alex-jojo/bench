# Direct Form Core Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:form_core` directly when starting_stock indicates no prior processing has been performed, then submit the result using the designated submission tool.

## Possible Strategies
1. Execute `form_core` directly since no prerequisites are required in starting_stock
2. Verify output availability via `inspect` after processing
3. Submit completed workpiece using `finish_work_order` as specified in the work order

## Retrieved Lessons
- **dependency-w06-r11**: Form core via direct tool execution when prerequisites are met
- **dependency-w06-r02**: Core formation with direct execution when treated core is preexisting (adapted for no prior processing)
- **dependency-w06-r01**: Treated core production pattern (used to confirm direct execution viability)

## Execution Checklist
1. **Verify starting_stock state**: Confirm no prior operations have been performed (as stated in task_instruction)
2. **Execute form_core**: Run the core-forming station to produce `output:form_core`
3. **Confirm output availability**: Use `inspect` to verify `output:form_core` is available in `available_outputs`
4. **Submit work order**: Use `finish_work_order` to submit the completed product for acceptance

## Cautions
- Assumes no hidden prerequisites beyond those explicitly stated in starting_stock
- Verify `output:form_core` is actually produced before submission
- Single-use: Repeating the tool after success scraps the workpiece
- Ensure sufficient work_units (24 available) for processing
- Submission must use `finish_work_order` as specified in the work order

Current observations and environment feedback always override this skill.