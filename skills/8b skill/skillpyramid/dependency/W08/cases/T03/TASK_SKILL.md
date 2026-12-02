# Produce Shaped Joint Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:shape_joint` by first activating the joint and then shaping it when no prior processing is required.

## Possible Strategies
1. Activate the joint using the `activate_joint` tool to ensure the necessary input is available.
2. Shape the joint using the `shape_joint` tool to produce the required output.
3. Submit the completed workpiece using `finish_work_order` to complete the work order.

## Retrieved Lessons
- **dependency-w08-r04**: Direct shaping of the joint requires the activated joint. If the activated joint is not available, it must be produced first.
- **dependency-w08-r12**: Shaped joint requires activation and core treatment. However, core treatment is not required for this task as the required output is only `output:shape_joint`.

## Execution Checklist
1. **Check Starting Stock**: Confirm no prior processing has been performed on the supplied stock.
2. **Activate Joint**: Run the `activate_joint` tool to produce `output:activate_joint`.
3. **Shape Joint**: Run the `shape_joint` tool to produce `output:shape_joint`.
4. **Inspect Outputs**: Use `inspect` to confirm `output:shape_joint` is present in `available_outputs`.
5. **Submit Work Order**: Use `finish_work_order` to submit the completed workpiece and end the work order.

## Cautions
- Ensure the `activate_joint` is executed before `shape_joint` to avoid missing prerequisites.
- Do not skip the `inspect` step to verify the presence of `output:shape_joint`.
- If `output:shape_joint` is already present, avoid repeating the `shape_joint` tool to prevent `candidate_void` failure.

Current observations and environment feedback always override this skill.