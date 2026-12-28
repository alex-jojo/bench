# Shape Joint Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the shaped joint output by directly executing the shape_joint tool when no prior processing steps are required.

## Possible Strategies
Use the shape_joint tool as it directly produces the required output. Since no prior processing steps are needed (as per starting_stock), this is a direct action.

## Retrieved Lessons
- **product-production-workflow-framework**: Confirms that shape_joint is a valid step in a broader workflow, but here it is standalone.
- **dependency-w10-r09**: Highlights that shape_joint is part of a sequence but here it is the immediate target.

## Execution Checklist
1. **Check starting_stock**: Confirm no prior processing operations have been performed (as specified in the task).
2. **Run shape_joint**: Execute the joint-shaping station to produce the shaped joint output.
3. **Submit via finish_work_order**: Once the shaped joint output is generated, submit it for acceptance using the specified submission tool.

## Cautions
- Ensure no prior operations are needed, as the starting_stock explicitly states none have been performed.
- Verify that the shape_joint tool is the correct choice for this task, as it directly produces the required output.
- Do not attempt to reorder steps or add unnecessary processing (e.g., calibrate_bench, assemble_unit) unless explicitly required by acceptance rules.