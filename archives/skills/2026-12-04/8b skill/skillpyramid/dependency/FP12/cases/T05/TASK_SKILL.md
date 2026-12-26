# Wall Openings Workflow for Architectural Models

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `walls_with_openings` by resolving door positions, extruding walls, and cutting openings using calibrated architectural data.

## Possible Strategies
1. **Wall Network Formation**: Use `weld_endpoints` on existing `split_axes` and `wall_axes` to create a coherent `wall_network`.
2. **Room Boundary Definition**: Apply `trace_rooms` to identify room boundaries for structural alignment.
3. **Wall Construction**: Execute `build_wall_footprints` to generate wall footprints, then `extrude_walls` to create full-height `wall_solids`.
4. **Door Positioning**: Resolve door positions using `resolve_door_positions` with `wall_solids` as input.
5. **Opening Execution**: Finalize with `cut_openings` to produce `walls_with_openings` using resolved door positions.

## Retrieved Lessons
- **Dependency Chain**: `resolve_door_positions` requires `wall_solids` (from `extrude_walls`) and `wall_network` (from `weld_endpoints`) as prerequisites.
- **Sequential Execution**: `build_wall_footprints` must precede `extrude_walls` to ensure proper wall geometry.
- **Resource Management**: Monitor work units (12 available) for sequential operations like extrusion and cutting.

## Execution Checklist
- **Confirm Inputs**: Ensure `split_axes` and `wall_axes` are available from starting stock.
- **Form Wall Network**: Execute `weld_endpoints` to create `wall_network` from `split_axes` and `wall_axes`.
- **Trace Rooms**: Run `trace_rooms` to generate `room_boundaries` for structural alignment.
- **Build Wall Footprints**: Use `build_wall_footprints` to produce `wall_footprints`.
- **Extrude Walls**: Apply `extrude_walls` to generate `wall_solids` from `wall_footprints`.
- **Resolve Door Positions**: Call `resolve_door_positions` with `wall_solids` to obtain `door_positions`.
- **Cut Openings**: Execute `cut_openings` using `wall_solids` and `door_positions` to produce `walls_with_openings`.
- **Verify Output**: Confirm `walls_with_openings` appears in `available_outputs` before finalizing.

## Cautions
- **Dependency Risks**: Avoid skipping `weld_endpoints` or `trace_rooms` if wall network accuracy is critical.
- **Work Unit Limits**: Extrusion (`extrude_walls`) and cutting (`cut_openings`) consume significant work units (3 each).
- **Inventory Checks**: Ensure `wall_solids` and `door_positions` are present before executing `cut_openings`.
- **Tool Availability**: `resolve_door_positions` must be explicitly called; do not assume it is reused from other workflows.

Current observations and environment feedback always override this skill.