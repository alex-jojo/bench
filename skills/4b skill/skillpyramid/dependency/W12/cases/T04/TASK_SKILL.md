# Shape Joint Directly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Direct production of the shaped joint output when no prior processing operations are required, leveraging the shape_joint tool.

## Possible Strategies
Execute the shape_joint tool to generate the required output, as no prerequisite processing steps are needed according to the starting_stock status.

## Retrieved Lessons
- **shape_joint**: Directly produces the shaped joint output when no prior processing is required.
- **sequential-processing-workflow**: Ensures tools are applied in the correct order, though no dependencies exist here.

## Execution Checklist
1. **Run shape_joint tool**: Execute the joint-shaping station to produce the shaped joint output. This step is required as no prior processing operations have been performed.
2. **Inspect**: Verify the output is available in `available_outputs` to confirm successful processing.
3. **Submit**: Use `finish_work_order` to submit the shaped joint output as it meets the target requirements.

## Cautions
- Ensure the shape_joint tool is available and no resource constraints (work units) are violated.
- No prior processing operations are required, but verify that the shape_joint tool is the correct choice for this target.
- Inspection is critical to confirm the output is available before submission.