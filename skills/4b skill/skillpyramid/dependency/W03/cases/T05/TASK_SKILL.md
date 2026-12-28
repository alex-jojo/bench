# Activate Joint Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the activated joint output by executing the activate_joint tool, leveraging the pre-supplied treated core as the required input.

## Possible Strategies
Execute the activate_joint tool directly, as the treated core is already available in starting_stock. No additional processing steps are required for this target.

## Retrieved Lessons
- **dependency-w03-r08**: The treated core is pre-supplied and valid for the activate_joint tool.
- **product-assembly-workflow-with-prerequisite-validation**: Prerequisite validation confirms the treated core is available.
- **sequential-assembly-validation-workflow**: Single-step processing is valid when the target output is explicitly required.

## Execution Checklist
1. **Check Prerequisite**: Confirm the treated core (`output:treat_core`) is present in `available_outputs` (already supplied per starting_stock).
2. **Execute Tool**: Run `activate_joint` to generate `output:activate_joint`.
3. **Submit**: Use `finish_work_order` to submit the completed target, as the workpiece meets the acceptance criteria.

## Cautions
- No other processing steps are required for this task. Skipping or repeating operations would scrap the workpiece.
- Ensure the treated core is not missing before executing `activate_joint`. If missing, the order fails immediately.
- The `finish_work_order` tool must be used for submission, not `deliver`, as the target is a local order requiring the named output.