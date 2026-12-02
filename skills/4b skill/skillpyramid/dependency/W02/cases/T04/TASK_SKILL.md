# Produce Formed Core

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `output:form_core` directly when no initial processing operations are required, as specified by the task.

## Possible Strategies
Execute the core-forming tool directly since no prior operations are needed and the target output is explicitly required.

## Retrieved Lessons
- **sequential-tool-based-product-validation-framework**: Direct tool execution when no prerequisites are present.
- **product-acceptance-processing-pipeline**: Target output validation via direct production.

## Execution Checklist
1. **Check starting stock**: Confirm no prior processing operations have been performed (as per task instruction).
2. **Run core-forming station**: Execute `form_core` to generate `output:form_core`.
3. **Submit output**: Use `finish_work_order` to submit the produced output and end the work order.

## Cautions
- Ensure no prerequisite operations are missing; if other steps are required, they must be explicitly defined in the task.
- Avoid repeating completed operations, as this scraps the workpiece.
- Verify that `form_core` is the only required step, as other tools (e.g., `treat_core`, `calibrate_bench`) are not needed for this target.