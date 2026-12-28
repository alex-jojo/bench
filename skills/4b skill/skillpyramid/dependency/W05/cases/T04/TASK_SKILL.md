# Produce Shaped Joint

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `shape_joint` output by performing the necessary processing steps when no prior operations have been performed on the supplied stock.

## Possible Strategies
1. **Direct Shape Joint**: If the joint is already activated, directly run the `shape_joint` tool to produce the required output.
2. **Activation First**: If the joint is not activated, first activate it using `activate_joint`, then shape it using `shape_joint`.

## Retrieved Lessons
- **shape_joint**: Directly produces the `shape_joint` output when the joint is activated.
- **activate_joint**: Produces the `activated_joint` output, which is a prerequisite for `shape_joint`.
- **finish_work_order**: Submits the workpiece for acceptance once the required output is achieved.

## Execution Checklist
1. **Check Initial State**: Confirm that no prior processing has been performed (as indicated by "No listed processing operation has been performed on the supplied stock").
2. **Activate Joint (if needed)**:
   - Run `activate_joint` to generate `activated_joint` if the joint is not already activated.
3. **Shape Joint**:
   - Run `shape_joint` to produce `shape_joint` using the activated joint.
4. **Submit**:
   - Use `finish_work_order` to submit the workpiece for acceptance once `shape_joint` is completed.

## Cautions
- Ensure the joint is activated before running `shape_joint` to avoid processing failures.
- Do not skip activation steps if the joint is not already activated, as this will invalidate the workpiece.
- Verify that all required outputs are present in `available_outputs` before submission.