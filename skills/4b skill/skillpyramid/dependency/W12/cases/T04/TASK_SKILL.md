# Produce Shaped Joint Directly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Directly produce the shaped joint output when no prior processing operations are required, leveraging the shape_joint tool's direct output generation capability.

## Possible Strategies
1. Identify that the target output (`output:shape_joint`) is directly achievable via the `shape_joint` tool with no prerequisite processing steps needed, as indicated by the empty starting_stock.
2. Execute the `shape_joint` tool to generate the required output.
3. Submit the finished product via `finish_work_order` once the output is confirmed.

## Retrieved Lessons
- **sequential-processing-for-product-delivery**: Structured workflow approach for stepwise processing, but in this case, direct output generation is sufficient.
- **dependency-w12-r04**: Confirms that `shape_joint` can be applied directly when the required input (e.g., `activate_joint`) is available. However, in this scenario, no prior operations are needed, so `shape_joint` is executed independently.

## Execution Checklist
- **Check available tools**: Ensure `shape_joint` is available in the action space.
- **Run `shape_joint`**: Execute the tool to produce `output:shape_joint`.
- **Verify output**: Confirm `output:shape_joint` is present in `available_outputs`.
- **Submit via `finish_work_order`**: Use the designated submission tool when the target output is achieved.

## Cautions
- **No prior processing steps**: Avoid unnecessary operations like `activate_joint` or `calibrate_bench` that would waste work units.
- **Resource constraints**: Ensure sufficient work units (24 available) and remaining calls (32) to complete the task.
- **Direct output generation**: Only use `shape_joint` as the necessary step; no additional tools are required for this target.