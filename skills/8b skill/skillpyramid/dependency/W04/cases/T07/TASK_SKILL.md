# Produce Activated Joint Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the activated joint output using available treated core and calibrated fixture inputs, then submit the completed output for acceptance.

## Possible Strategies
1. Use the calibrated fixture (already present) and treated core (already present) to shape the joint.
2. Activate the shaped joint to produce the target output:activate_joint.
3. Submit the completed activated joint using the finish_work_order tool.

## Retrieved Lessons
- **dependency-w04-r04**: Joint activation and shaping sequence requires core preparation, but treated core is already present in starting stock, so core preparation is skipped.
- **dependency-w04-r20**: Delivery requires all outputs except calibrated fixture, but this task uses finish_work_order for submission, not deliver.

## Execution Checklist
- **Confirm Inputs**: Ensure treated_core and calibrate_bench are present (already in starting_stock).
- **Execute shape_joint**: Run joint-shaping station to produce shaped_joint output.
- **Execute activate_joint**: Run joint-activation station using shaped_joint as input to produce activate_joint output.
- **Inspect Outputs**: Use inspect tool to verify available_outputs includes activate_joint and confirm work_units remain sufficient.
- **Submit Work**: Use finish_work_order tool to submit activated_joint output for acceptance.

## Cautions
- **Prerequisite Order**: Shape joint before activation; missing shaped_joint will fail activate_joint.
- **Work Unit Limits**: Starting with 24 work_units, ensure sufficient units for sequential operations.
- **Submission Tool**: Use finish_work_order, not deliver, as the target is a local output, not a product delivery.
- **No Redundant Steps**: Skip core-preparation-sequence since treated_core is already available.

Current observations and environment feedback always override this skill.