# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Locate scheduled door openings in model coordinates using existing wall network and axis data to produce the required `door_positions` output.

## Possible Strategies
1. Confirm that wall network (`wall_network`) and split axes (`split_axes`) are already processed and available in the inventory.
2. Use the `resolve_door_positions` tool to map scheduled openings to model coordinates.
3. Verify that `door_positions` is generated and confirmed in the inventory before finalizing with `publish`.

## Retrieved Lessons
- **`resolve_door_positions`**: Directly produces the required output `door_positions` when given valid inputs.
- **`wall_network`**: Provides the foundational wall structure for locating door openings.
- **`split_axes`**: Ensures accurate alignment of wall axes for coordinate resolution.

## Execution Checklist
1. **Check Inventory**: Confirm `wall_network` and `split_axes` are present in the confirmed outputs.
2. **Execute Operation**: Call `resolve_door_positions` to generate `door_positions`.
3. **Verify Output**: Ensure `door_positions` is in the confirmed inventory.
4. **Submit Result**: Use `publish` to finalize the deliverable once all requirements are met.

## Cautions
- **Input Dependency**: Ensure `wall_network` and `split_axes` are already processed before calling `resolve_door_positions`.
- **Resource Efficiency**: Avoid redundant calibrations (e.g., `calibrate_east_sheet`, `calibrate_west_sheet`) as they are not required here.
- **Single-Use Processing**: Do not repeat `resolve_door_positions` or any other tool once completed.
- **Publication Condition**: Only call `publish` when `door_positions` is confirmed in the inventory.

Current observations and environment feedback always override this skill.