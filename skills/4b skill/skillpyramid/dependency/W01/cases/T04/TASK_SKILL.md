# Produce Formed Core

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute the core-forming process to generate the required `output:form_core` when no prior operations are indicated in the starting stock.

## Possible Strategies
Directly invoke the `form_core` tool to produce the target output, as no prerequisites are listed in the starting stock. This avoids unnecessary steps and aligns with the task’s requirement for minimal calls.

## Retrieved Lessons
- **product-assembly-workflow**: General workflow pattern for sequential processing, but simplified here to skip unneeded steps.
- **dependency-w01-r05**: Prerequisite validation logic confirms `treat_core` is pre-supplied, eliminating the need for its processing in this case.

## Execution Checklist
1. **Run core-forming tool**: Execute `form_core` to generate `output:form_core` (costs 1 work unit).  
2. **Inspect outputs**: Use `inspect` to verify `output:form_core` is available and no prerequisites are missing.  
3. **Submit completed product**: Use `finish_work_order` to end the work order, as the target output is met.  

## Cautions
- Ensure no prior operations are required before executing `form_core`. Failure to validate starting stock may result in invalid processing.  
- Repeating `form_core` after completion is invalid, as the tool is single-use.  
- If `inspect` reports missing outputs, the workpiece is scrapped, and the order ends.  

Current observations and environment feedback always override this skill.