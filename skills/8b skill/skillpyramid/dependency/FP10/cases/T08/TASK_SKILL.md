# Floor Slab Construction for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for all enclosed rooms using source sheets and required intermediate outputs, following validated dependency sequences.

## Possible Strategies
1. **Wall Network Preparation**: Use `split_intersections` and `weld_endpoints` to create a coherent wall network from source sheets.
2. **Room Boundary Identification**: Execute `trace_rooms` on the wall network to generate room boundaries.
3. **Floor Slab Construction**: Directly use `build_floor_slabs` with room boundaries to produce the required output.
4. **Validation**: Confirm `floor_slabs` is in inventory before using the submission tool.

## Retrieved Lessons
- **Dependency Chain**: `split_intersections → weld_endpoints → trace_rooms → build_floor_slabs` is required to produce `floor_slabs` (dependency-fp10-r03).
- **Critical Prerequisite**: `trace_rooms` depends on a valid wall network (dependency-fp10-r15).
- **Sequential Construction**: Wall footprints and door positioning are prerequisites for final publication (dependency-fp10-r19).
- **Publication Rule**: Use `publish` only when `floor_slabs` is confirmed in inventory (dependency-fp10-r20).

## Execution Checklist
- **Confirm Inputs**: Ensure `source_sheets` and `wall_axes` are in starting stock.
- **Split Axes**: Use `split_intersections` to process `wall_axes` into `split_axes`.
- **Weld Endpoints**: Apply `weld_endpoints` to create `wall_network` from `split_axes`.
- **Trace Rooms**: Execute `trace_rooms` on `wall_network` to generate `room_boundaries`.
- **Build Slabs**: Call `build_floor_slabs` with `room_boundaries` to produce `floor_slabs`.
- **Inspect State**: Use `inspect` to verify `floor_slabs` is in available_outputs before final step.
- **Publish Output**: Use `publish` only when `floor_slabs` is confirmed in inventory.

## Cautions
- **Missing Steps**: Skipping `split_intersections` or `weld_endpoints` will prevent room boundary tracing.
- **Calibration Assumption**: Assumes `source_sheets` are properly calibrated for room identification.
- **No Parallel Paths**: Alternative sequences (e.g., extruding walls before resolving doors) are untested and may fail.
- **Resource Limits**: Monitor work units; `build_floor_slabs` consumes 1 unit.

Current observations and environment feedback always override this skill.