# Create Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls with scheduled openings cut by sequentially producing wall solids and resolving door positions.

## Possible Strategies
1. **Build Wall Footprints**: Start with `build_wall_footprints` to create `wall_footprints` from available `split_axes` and `wall_axes`.
2. **Extrude Walls**: Use `extrude_walls` to generate `wall_solids` from `wall_footprints`.
3. **Form Wall Network**: Apply `weld_endpoints` to `split_axes` and `wall_axes` to create `wall_network`.
4. **Resolve Door Positions**: Use `resolve_door_positions` with `assembled_plan` and `wall_network` to determine opening locations.
5. **Cut Openings**: Execute `cut_openings` with `wall_solids` and `door_positions` to produce `walls_with_openings`.
6. **Publish**: Finalize with `publish` once all dependencies are met.

## Retrieved Lessons
- **Dependency Chain**: `build_wall_footprints → extrude_walls → weld_endpoints → resolve_door_positions → cut_openings` (from `dependency-fp03-r16`).
- **Prerequisites**: `wall_solids` and `door_positions` are mandatory for `cut_openings` (from `dependency-fp03-r17`).
- **Assembled Plan**: `assembled_plan` is a prerequisite for `resolve_door_positions` (from `dependency-fp03-r03`).

## Execution Checklist
1. **Check Wall Footprints**: If `wall_footprints` is missing, execute `build_wall_footprints`.
2. **Extrude Walls**: Run `extrude_walls` using `wall_footprints` to produce `wall_solids`.
3. **Form Wall Network**: Use `weld_endpoints` on `split_axes` and `wall_axes` to generate `wall_network`.
4. **Resolve Door Positions**: Call `resolve_door_positions` with `assembled_plan` and `wall_network` to obtain `door_positions`.
5. **Cut Openings**: Apply `cut_openings` to `wall_solids` and `door_positions` to create `walls_with_openings`.
6. **Publish**: Use `publish` only when `walls_with_openings` is confirmed and remaining calls > 0.

## Cautions
- **Missing Room Boundaries**: `trace_rooms` is not required if room boundaries are not part of the target deliverable.
- **Wall Network Dependency**: `weld_endpoints` must succeed before `resolve_door_positions`.
- **No Repeats**: Avoid repeating `cut_openings` after `walls_with_openings` is generated.
- **Resource Limits**: Ensure `work_units` and `remaining_calls` are sufficient for all steps.

Current observations and environment feedback always override this skill.