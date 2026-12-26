# Floor Slab Construction Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for every enclosed room using spatial data from wall networks and room boundaries.

## Possible Strategies
1. **Trace Rooms**: Use `trace_rooms` to identify room boundaries from the existing wall network.
2. **Build Wall Footprints**: Generate wall footprints from the wall network to define structural boundaries.
3. **Construct Floor Slabs**: Use room boundaries and wall footprints to build floor slabs for each enclosed space.

## Retrieved Lessons
- **Dependency Chain**: `trace_rooms` (room_boundaries) and `build_wall_footprints` (wall_footprints) are prerequisites for `build_floor_slabs` (dependency-fp07-r13).
- **Starting Stock**: Leverage existing `wall_network` and `assembled_plan` to avoid redundant steps like `stitch_sheets` or `extract_wall_axes`.
- **Failure Mode**: Missing `room_boundaries` or `wall_footprints` will void the `build_floor_slabs` output (dependency-fp07-r19).

## Execution Checklist
1. **Verify Dependencies**: Confirm `room_boundaries` and `wall_footprints` are in inventory. If missing:
   - Execute `trace_rooms` to generate `room_boundaries` from `wall_network`.
   - Execute `build_wall_footprints` to create `wall_footprints` using `wall_network`.
2. **Build Floor Slabs**: Call `build_floor_slabs` with `room_boundaries` and `wall_footprints` as inputs.
3. **Submit Deliverable**: Use `publish` to export `floor_slabs` only if both dependencies are confirmed in inventory.

## Cautions
- **Irreversible Failure**: Repeating `build_floor_slabs` without valid dependencies will void the candidate and end the order.
- **Resource Limits**: Ensure sufficient work units (12 available) for all steps; `build_floor_slabs` consumes 1 work unit.
- **Order Sensitivity**: `trace_rooms` must precede `build_wall_footprints`, which must precede `build_floor_slabs`.

Current observations and environment feedback always override this skill.