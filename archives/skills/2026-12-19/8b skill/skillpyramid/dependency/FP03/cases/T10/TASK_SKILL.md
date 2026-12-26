# Resolve Door Positions in Floor Plan

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates by assembling plan fragments, establishing spatial relationships, and tracing room boundaries.

## Possible Strategies
1. **Assemble Plan Fragments**: Use `stitch_sheets` to combine source sheets into an assembled plan.
2. **Create Wall Network**: Extract wall axes, split intersections, and weld endpoints to form a spatial network.
3. **Trace Room Boundaries**: Identify enclosed rooms to define spatial constraints.
4. **Resolve Door Positions**: Use spatial data from previous steps to calculate door placements.

## Retrieved Lessons
- **Dependency Chain**: `door_positions` requires `assembled_plan`, `wall_network`, and `room_boundaries` (from dependency-fp03-r03).
- **Order of Operations**: Calibration (`calibrate_east_sheet`, `calibrate_west_sheet`) and sheet assembly (`stitch_sheets`) are prerequisites for `assembled_plan` (from dependency-fp03-r03).
- **Critical Sequence**: `resolve_door_positions` must precede `publish` to ensure deliverable validity (from dependency-fp03-r15).

## Execution Checklist
- **Confirm Starting Stock**: Ensure `source_sheets` is available (initial observation).
- **Assemble Plan**: Execute `stitch_sheets` to produce `assembled_plan`.
- **Extract Wall Axes**: Run `extract_wall_axes` to generate `wall_axes`.
- **Split Intersections**: Use `split_intersections` to create `split_axes`.
- **Weld Endpoints**: Call `weld_endpoints` to form `wall_network`.
- **Trace Rooms**: Execute `trace_rooms` to produce `room_boundaries`.
- **Resolve Door Positions**: Invoke `resolve_door_positions` to generate `door_positions` (requires all prior outputs).
- **Finalize Output**: Use `publish` only when `door_positions` is confirmed in inventory.

## Cautions
- Missing intermediate outputs (e.g., `assembled_plan`, `wall_network`) will block door resolution.
- Repeating `resolve_door_positions` after `door_positions` is already generated voids the candidate.
- Incorrect processing order (e.g., tracing rooms before walls) causes irreversible failure.

Current observations and environment feedback always override this skill.