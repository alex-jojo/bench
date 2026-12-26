# Direct Form Core Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the formed core output directly using the core-forming station when no prior operations are required.

## Possible Strategies
1. Execute the form_core tool directly since starting_stock indicates no prior operations are performed
2. Verify successful production through inspection
3. Submit the completed work order

## Retrieved Lessons
- Use direct tool execution for form_core when prerequisites are confirmed (dependency-w07-r11)
- Validate outputs via inspection before submission (dependency-w07-r01)
- Avoid unnecessary calibration or assembly steps when not required (dependency-w07-r05)

## Execution Checklist
1. Confirm starting_stock shows "No listed processing operation has been performed" via initial observation
2. Execute `form_core` tool to produce output:form_core
3. Use `inspect` to verify output:form_core appears in available_outputs
4. When confirmed, use `finish_work_order` to submit the completed work order

## Cautions
- Ensure starting_stock explicitly states no prior operations
- Do not perform calibration or assembly steps when not required
- Verify output:form_core is available before submission
- Monitor remaining work units (24 available for this task)
- Do not repeat form_core after successful execution

Current observations and environment feedback always override this skill.