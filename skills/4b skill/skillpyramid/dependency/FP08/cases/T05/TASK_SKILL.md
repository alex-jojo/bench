# Cut Walls with Scheduled Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver walls_with_openings by systematically cutting scheduled openings in wall solids, leveraging existing structural and spatial components.

## Possible Strategies
1. **Check for wall_solids**: Verify if wall_solids are available in the starting_stock. If not, execute `extrude_walls` to generate them.
2. **Trace Rooms**: Use `trace_rooms` to identify room_boundaries, which are essential for locating scheduled openings.
3. **Resolve Door Positions**: Apply `resolve_door_positions` to determine the exact model coordinates for door openings.
4. **Cut Openings**: Execute `cut_openings` on wall_solids to create walls_with_openings.
5. **Publish**: Confirm all required artifacts are in the inventory and use `publish` to finalize the deliverable.

## Retrieved Lessons
- **Sequential Integration**: Follow the workflow `trace_rooms → resolve_door_positions → cut_openings` to ensure accurate placement of openings.
- **Single-Use Processing**: Avoid redundant steps; each operation (e.g., `cut_openings`) is single-use and must be executed only once.
- **Resource Management**: Monitor work_units and remaining_calls to ensure efficient use of available resources.

## Execution Checklist
1. **Check Inventory**: Confirm `wall_solids` are present in the confirmed inventory. If not, execute `extrude_walls`.
2. **Trace Rooms**: Run `trace_rooms` to generate `room_boundaries` if not already available.
3. **Resolve Door Positions**: Use `resolve_door_positions` with `room_boundaries` to locate openings.
4. **Cut Openings**: Apply `cut_openings` to `wall_solids` to produce `walls_with_openings`.
5. **Publish**: Use `publish` only when `walls_with_openings` and all required artifacts are confirmed in the inventory.

## Cautions
- **Dependency Chain**: Ensure `trace_rooms` and `resolve_door_positions` are completed before `cut_openings` to avoid missing openings.
- **Resource Constraints**: Track work_units and remaining_calls to prevent exceeding limits.
- **Inventory Verification**: Always verify the presence of required outputs (e.g., `wall_solids`, `room_boundaries`) before proceeding to avoid voiding the candidate.

Current observations and environment feedback always override this skill.