# Shaped Joint Production (Direct Output Generation)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Direct output generation for manufacturing tasks where the target output (`output:shape_joint`) can be produced without prior processing steps.

## Possible Strategies
Execute the `shape_joint` tool directly to produce the required output, as no prior processing steps are indicated in the starting stock. If prerequisites are later discovered, adapt by adding required steps like `activate_joint` before `shape_joint`.

## Retrieved Lessons
- **dependency-w09-r04**: Confirmed that `shape_joint` can generate the target output directly when starting stock includes `output:activate_joint`. This suggests `shape_joint` may be self-sufficient in some contexts.
- **dependency-w09-r12**: Warns that `shape_joint` may require untested prerequisites like `activate_joint` if starting stock lacks necessary outputs. This highlights the need for inspection after execution.
- **sequential-prerequisite-fulfillment-for-product-assembly**: Emphasizes validating output availability through inspection after each step to confirm success.

## Execution Checklist
1. **Check starting stock**: Confirm no prior outputs exist (as per initial observation).
2. **Execute `shape_joint`**: Run the joint-shaping station to produce `output:shape_joint`.
3. **Inspect outputs**: Verify `output:shape_joint` is present in `available_outputs`.
4. **Submit**: Use `finish_work_order` to submit the completed work order.

## Cautions
- **Hidden prerequisites**: Even though no prior steps are listed, environment feedback might reveal untested dependencies (e.g., needing `activate_joint` first).
- **Single-use processing**: Repeating `shape_joint` after success will scrap the workpiece.
- **Resource limits**: Ensure sufficient work units (current: 24) and remaining calls (32) to complete the task.

Current observations and environment feedback always override this skill.