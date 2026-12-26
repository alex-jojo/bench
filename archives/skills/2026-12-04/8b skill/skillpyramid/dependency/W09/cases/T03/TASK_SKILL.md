# Produce Shaped Joint Directly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:shape_joint` directly as a standalone target when no prerequisites are required.

## Possible Strategies
1. **Direct Execution**: Run the `shape_joint` tool directly since it produces the required output with no stated dependencies.
2. **Verification**: Use `inspect` to confirm the output is available and the operation is recorded.
3. **Submission**: Finalize the task using the designated submission tool `finish_work_order`.

## Retrieved Lessons
- **dependency-w09-r06**: Joint shaping is a standalone operation if prerequisites (like `activated_joint`) are already present. While `activated_joint` is not explicitly in starting_stock, the task assumes direct access to the shaping tool.
- **dependency-w09-r07**: `shape_joint` does not require `activate_joint` or `calibrate_bench` as prerequisites in this context.
- **treat-core-operation**: Core treatment is unrelated to joint shaping and is omitted here.
- **dependency-w09-r03**: Direct output production requires inspecting the initial state, applying the tool, verifying the output, and submitting via `finish_work_order`.

## Execution Checklist
1. **Verify Tool Availability**: Confirm `shape_joint` is available in the action space.
2. **Run `shape_joint`**: Execute the joint-shaping station to produce `output:shape_joint`.
3. **Inspect Outputs**: Use `inspect` to confirm `output:shape_joint` is in `available_outputs` and the operation is recorded in `episode_completed_operations`.
4. **Submit via `finish_work_order`**: Finalize the task by submitting the completed `output:shape_joint` for acceptance.

## Cautions
- **No Hidden Dependencies**: Assumes `shape_joint` does not require intermediate steps like `treat_core` or `activate_joint`.
- **Resource Constraints**: Ensure sufficient work units (1 unit for `shape_joint`, 0 for submission) and remaining calls (minimum 31 calls required).
- **Single-Use Constraint**: Repeating `shape_joint` after success will scrap the workpiece.

Current observations and environment feedback always override this skill.