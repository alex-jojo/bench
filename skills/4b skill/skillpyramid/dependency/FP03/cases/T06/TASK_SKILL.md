# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Locate door openings within wall structures using predefined axes and intersection data from calibrated drawing fragments.

## Possible Strategies
1. Stitch east/west sheets to create a unified plan if not already available.
2. Extract wall axes from the assembled plan.
3. Split intersection axes for precise alignment.
4. Use wall axes and split axes to resolve door positions.
5. Publish the final deliverable once door positions are confirmed.

## Retrieved Lessons
- **resolve-door-positions**: Directly generates `door_positions` when wall axes and split axes are available.
- **stitch_sheets**: Combines east/west fragments into an assembled plan.
- **extract_wall_axes**: Extracts wall axes from the plan.
- **split_intersections**: Splits axes at crossings for precise alignment.
- **weld_endpoints**: Joins coincident endpoints into a wall network.

## Execution Checklist
1. **Check inventory**: Verify `assembled_plan` (from `stitch_sheets`) and `wall_axes` are available. If not:
   - Run `stitch_sheets` to generate `assembled_plan`.
   - Run `extract_wall_axes` to generate `wall_axes`.
2. **Check split axes**: Ensure `split_axes` are available. If not:
   - Run `split_intersections` to generate `split_axes`.
3. **Resolve door positions**: Execute `resolve_door_positions` with `wall_axes` and `split_axes` as inputs.
4. **Publish**: Use `publish` to finalize the deliverable once `door_positions` is confirmed in the inventory.

## Cautions
- **Missing inputs**: If `wall_axes` or `split_axes` are missing, the `resolve_door_positions` tool cannot be used, and the order will void.
- **Single-use tools**: Once `stitch_sheets`, `extract_wall_axes`, or `split_intersections` are executed, they cannot be repeated.
- **Inventory dependency**: Ensure all required outputs (`assembled_plan`, `wall_axes`, `split_axes`) are present before proceeding.
- **Resource constraints**: Limited work units and calls require prioritizing critical steps (e.g., stitching sheets first).

Current observations and environment feedback always override this skill.