# Form Core Output Directly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Direct-processing-output: Generate output:form_core when starting_stock has no prior processing.

## Possible Strategies
Validate prerequisites for form_core using shared validation logic, execute core-forming operation directly since no prior processing is required, then submit result via finish_work_order.

## Retrieved Lessons
- validate-processing-prerequisites: Verify required inputs for a processing step and prevent redundant operations
- dependency-w11-r02: Form Core Output Directly with Prerequisite Validation
- dependency-w11-r11: Forming the core (form_core) requires prerequisite validation before execution

## Execution Checklist
1. Use `inspect` to read available_outputs and confirm starting_stock status
2. [reuse skill: validate-processing-prerequisites] to confirm no required inputs are missing for form_core
3. Execute `form_core` operation to produce output:form_core
4. Use `finish_work_order` to submit the completed work order

## Cautions
- Ensure no hidden prerequisites exist for form_core that might require additional steps like treat_core or calibrate_bench
- Verify starting_stock status before executing to avoid redundant operations
- Do not repeat form_core after output:form_core is available (would scrap workpiece)
- Always validate prerequisites before executing any processing step

Current observations and environment feedback always override this skill.