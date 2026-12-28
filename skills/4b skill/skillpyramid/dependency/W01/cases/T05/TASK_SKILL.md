# Produce Shaped Joint

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To produce the shaped joint output by executing the necessary processing steps and submitting the final product.

## Possible Strategies
Run the activate_joint tool to generate the activated joint output, then run the shape_joint tool to produce the shaped joint output. Finally, submit the finished product via the finish_work_order tool.

## Retrieved Lessons
- product-assembly-workflow: Identifies the direct tool use for shaped joint output.
- dependency-w01-r05: Confirms no prior operations are required, but may need to check for prerequisites.

## Execution Checklist
1. Run activate_joint to produce activated_joint.
2. Run shape_joint to produce shaped_joint.
3. Submit the finished product using finish_work_order.

## Cautions
- Ensure that activated_joint is available before running shape_joint.
- Verify that the shaped_joint output meets the acceptance criteria before submission.
- If any step fails, the workpiece is scrapped and the order is ended.

Current observations and environment feedback always override this skill.