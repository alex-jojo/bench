# Direct Assembly-Unit Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Direct production of the assembly-station output when no prior operations are required, leveraging the assemble_unit tool's direct output generation.

## Possible Strategies
Use the assemble_unit tool directly since no starting operations are needed and the target output is explicitly available. This bypasses sequential processing steps that are unnecessary for this specific target.

## Retrieved Lessons
- **sequential-processing-for-product-delivery**: For structured workflow alignment, though direct tool use is sufficient here.
- **dependency-w12-r09**: Confirms that the assemble_unit tool is part of a validated sequence for product delivery, though redundant steps are omitted in this case.

## Execution Checklist
1. **Confirm Starting Stock**: Verify that no prior processing operations are required (as stated in starting_stock).  
2. **Run assemble_unit**: Execute the assembly station tool to generate the required output: `output:assemble_unit`.  
3. **Submit via finish_work_order**: Use the submission tool to end the work order once the output is confirmed.  

## Cautions
- **No Missing Prerequisites**: Ensure the starting_stock explicitly confirms no prerequisites are required (as provided in the task context).  
- **Resource Availability**: Confirm sufficient work units (24 available) and release candidates (1) for the operation.  
- **Avoid Redundant Steps**: Do not include unnecessary tools like calibrate_bench or package_unit, as they are irrelevant to this target.  

Current observations and environment feedback always override this skill.