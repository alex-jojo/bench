# Shape Joint Direct

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the shaped joint output by executing the necessary processing steps when no prior operations are required.

## Possible Strategies
1. **Activate the joint** to generate the required input for shaping.
2. **Shape the joint** using the activated joint output.
3. **Submit the final product** via the specified submission tool.

## Retrieved Lessons
- **product-creation-workflow**: Core processing and joint activation are sequential steps required for final product qualification.
- **dependency-w01-r08**: The `shape_joint` tool can be applied directly if `activated_joint` is available, but this requires prior activation.

## Execution Checklist
1. **Check available outputs**: Confirm no prior processing operations have been performed (starting_stock indicates no operations).
2. **Run activate_joint**: Execute the joint-activation station to produce `activated_joint`.
3. **Run shape_joint**: Use the produced `activated_joint` to generate `shape_joint`.
4. **Submit via finish_work_order**: Confirm all required outputs are present and submit the product for acceptance.

## Cautions
- **Prerequisite Check**: Ensure `activated_joint` is available before running `shape_joint`. If missing, the skill will fail.
- **Resource Constraints**: Monitor work units and calls to avoid exceeding limits during processing.
- **Environment Feedback**: Current observations may override the skill's steps if unexpected conditions arise.

Current observations and environment feedback always override this skill.