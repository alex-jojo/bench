# Produce Formed Core Directly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `output:form_core` directly when no prerequisites are listed in `starting_stock`, then submit the result using the `finish_work_order` tool.

## Possible Strategies
1. Confirm `starting_stock` contains no prerequisites for `form_core` (as explicitly stated in the task).
2. Execute the `form_core` tool to produce the required output.
3. Submit the result via `finish_work_order` once the output is confirmed.

## Retrieved Lessons
- **direct-processing-with-prerequisite**: Validates direct execution of `form_core` when no prerequisites are present in `starting_stock`.
- **dependency-w11-r11**: Highlights potential hidden dependencies (e.g., `treat_core`), but the task explicitly states `starting_stock` has no listed operations, overriding this concern.

## Execution Checklist
1. **Prerequisite Check**: Confirm `starting_stock` contains no listed operations (as stated in the task).  
2. **Run Core-Forming**: Execute `form_core` to produce `output:form_core`.  
3. **Inspection**: Use `inspect` to verify `output:form_core` is available in `available_outputs`.  
4. **Submission**: Use `finish_work_order` to submit the output, ending the work order.  

## Cautions
- **Hidden Dependencies**: The task explicitly states `starting_stock` has no listed operations, so assume no prerequisites are required.  
- **Single-Step Requirement**: This skill only applies to direct production of `output:form_core` without intermediate steps.  
- **Resource Limits**: Ensure remaining work units (24) and calls (32) are sufficient for the operation.  

Current observations and environment feedback always override this skill.