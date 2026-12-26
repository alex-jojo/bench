# Produce Shaped Joint Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the shaped joint output by directly executing the shape_joint tool when no prior processing is required.

## Possible Strategies
Run the shape_joint tool directly since no prior processing is needed and the required output is explicitly listed.

## Retrieved Lessons
- shape-joint: Direct operation reuse when activate_joint is available.
- dependency-w06-r04: Stock-to-output mapping for direct shaping.

## Execution Checklist
1. Execute the `shape_joint` tool to generate `output:shape_joint`.
2. Use the `inspect` tool to verify that `output:shape_joint` is available in `available_outputs`.
3. Submit the completed work order using the `finish_work_order` tool.

## Cautions
- Assumes no hidden prerequisites; verify starting_stock explicitly states no prior operations.
- If `output:shape_joint` is not available after executing `shape_joint`, check for missing inputs or tool-specific constraints.

Current observations and environment feedback always override this skill.