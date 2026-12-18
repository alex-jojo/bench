# Form Core Directly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:form_core` directly from unprocessed stock when no prior operations have been completed.

## Possible Strategies
1. **Confirm Starting Conditions**: Use `inspect` to verify no prior operations exist in `episode_completed_operations` and `available_outputs` is empty.
2. **Execute Core-Forming**: Run `form_core` to generate the required output, as no prerequisites are listed in starting_stock.
3. **Validate Output**: Re-inspect to confirm `output:form_core` is available in `available_outputs`.
4. **Submit Completion**: Use `finish_work_order` to finalize the local order, as the target output is singular and meets acceptance rules.

## Retrieved Lessons
- **dependency-w02-r01**: Confirms direct tool use (`form_core`) is valid when no prior processing exists. 
- **dependency-w02-r02**: Rules out needing `treat_core` since it is not in starting_stock. 
- **dependency-w02-r11**: Acknowledges potential hidden dependencies but prioritizes the observed success of direct execution in similar scenarios.

## Execution Checklist
- **Initial Inspection**: Run `inspect` to confirm `episode_completed_operations` is empty and `available_outputs` contains no outputs.  
- **Form Core**: Execute `form_core` (costs 1 work unit) to produce `output:form_core`.  
- **Post-Processing Inspection**: Run `inspect` again to verify `output:form_core` is in `available_outputs`.  
- **Submission**: Use `finish_work_order` to submit the completed workpiece, ending the order.  

## Cautions
- **Prerequisite Risk**: If `form_core` requires hidden dependencies (e.g., `treat_core` or `assemble_unit`), this skill will fail. Reorder to include those steps if failures occur.  
- **Resource Constraints**: Ensure sufficient work units (minimum 2: 1 for `form_core`, 1 for submission).  
- **Call Limits**: Complete within remaining calls (minimum 4 steps: inspect, form_core, inspect, finish_work_order).  

Current observations and environment feedback always override this skill.