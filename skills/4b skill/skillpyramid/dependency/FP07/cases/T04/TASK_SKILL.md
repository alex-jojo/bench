# Wall Opening Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Prepare walls with all scheduled openings cut by generating wall solids and applying precise cutting operations based on resolved door positions.

## Possible Strategies
1. **Generate Wall Solids**: Use the existing wall network to extrude walls into full-height solids.
2. **Resolve Door Positions**: Locate scheduled openings in model coordinates using wall axes and room boundaries.
3. **Cut Openings**: Apply cutting operations to wall solids using resolved door positions to produce the final output.

## Retrieved Lessons
- **Extrude Walls**: Use `extrude_walls` with `wall_network` to generate `wall_solids`.
- **Resolve Door Positions**: Use `resolve_door_positions` with `wall_axes` and `room_boundaries` to get `door_positions`.
- **Cut Openings**: Use `cut_openings` with `wall_solids` and `door_positions` to produce `walls_with_openings`.

## Execution Checklist
1. **Check for Wall Solids**: If `wall_solids` is not in the inventory, run `extrude_walls` using the provided `wall_network`.
2. **Check for Room Boundaries**: If `room_boundaries` is not in the inventory, run `trace_rooms` to generate them.
3. **Check for Door Positions**: If `door_positions` is not in the inventory, run `resolve_door_positions` using `wall_axes` and `room_boundaries`.
4. **Cut Openings**: Run `cut_openings` with `wall_solids` and `door_positions` to produce `walls_with_openings`.
5. **Publish**: Use `publish` only when `walls_with_openings` is confirmed in the inventory and all resources are allocated.

## Cautions
- Ensure `wall_solids` are generated before cutting openings to avoid invalid operations.
- Verify that `room_boundaries` and `door_positions` are resolved before proceeding to cutting.
- Monitor resource usage (work units, calls) to avoid exceeding limits.
- Do not repeat processing steps that have already been completed, as this voids the candidate.