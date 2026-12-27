# Produce Formed Core Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute the core-forming process to generate the required `output:form_core` when no prior operations are needed, then submit the completed product.

## Possible Strategies
Use the `form_core` tool directly since no prerequisites are required. After processing, verify the output via `inspect` before submitting via `finish_work_order`.

## Retrieved Lessons
- **sequential-processing-for-product-delivery**: Apply tools in sequence, ensuring each output is valid before proceeding.
- **dependency-w12-r08**: Pre-existing outputs (if available) can be reused, but in this case, no prior operations are needed.

## Execution Checklist
1. **Run form_core**: Execute the core-forming station to produce `output:form_core`.  
2. **Inspect**: Confirm the output is present in `available_outputs` and no prerequisites are missing.  
3. **Submit**: Use `finish_work_order` to end the work order once the target output is validated.

## Cautions
- Ensure no prior processing operations are required before using `form_core`.  
- Use `inspect` to verify the output is generated before submission.  
- Insufficient work units (e.g., <1) may prevent processing.  
- If `inspect` fails, the workpiece is invalid and the order ends.  

Current observations and environment feedback always override this skill.