# Build Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for every enclosed room using the assembled drawing fragments, metric calibrations, and room boundaries.

## Possible Strategies
1. Use `trace_rooms` on `assembled_plan` to identify room boundaries
2. Calibrate east and west fragments with `calibrate_east_sheet` and `calibrate_west_sheet`
3. Build wall footprints with `build_wall_footprints`
4. Extrude walls to create full-height solids with `extrude_walls`
5. Construct floor slabs using `build_floor_slabs` with room boundaries and wall solids

## Retrieved Lessons
- **Critical Dependency**: `build_floor_slabs` requires both `room_boundaries` and `wall_solids` (from dependency-fp05-r03)
- **Sequence Requirement**: Must follow `trace_rooms → build_wall_footprints → extrude_walls → build_floor_slabs` (dependency-fp05-r12)
- **Metric Alignment**: East/west calibrations are mandatory for spatial accuracy (dependency-fp05-r02)
- **Complete Model**: Floor slabs and wall extrusion are required for final deliverable (dependency-fp05-r19)

## Execution Checklist
1. **Inspect Inventory**: Verify `assembled_plan`, `east_metric`, and `west_metric` are available
2. **Trace Rooms**: Execute `trace_rooms` to generate `room_boundaries` from `assembled_plan`
3. **Calibrate Fragments**: Run `calibrate_east_sheet` and `calibrate_west_sheet` for metric alignment
4. **Build Wall Footprints**: Use `build_wall_footprints` with calibrated fragments
5. **Extrude Walls**: Execute `extrude_walls` to create `wall_solids` from footprints
6. **Construct Floor Slabs**: Run `build_floor_slabs` with `room_boundaries` and `wall_solids`
7. **Submit Deliverable**: Use `publish` when `floor_slabs` is confirmed in inventory

## Cautions
- Missing `room_boundaries` or `wall_solids` will prevent slab construction
- Ensure metric calibrations (`east_metric`, `west_metric`) are complete before wall operations
- Do not attempt `build_floor_slabs` until all prerequisite outputs are confirmed
- Monitor work units: this workflow consumes 5 units for `build_floor_slabs`

Current observations and environment feedback always override this skill.