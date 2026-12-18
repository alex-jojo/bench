# Floor Slab Construction Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for all enclosed rooms using plan calibration, boundary tracing, and wall network integration.

## Possible Strategies
1. Trace room boundaries using `trace_rooms` to define slab extents
2. Stitch source sheets into an assembled plan with `stitch_sheets`
3. Calibrate the assembled plan into metric coordinates with `calibrate_mosaic`
4. Build wall footprints from networked axes with `build_wall_footprints`
5. Construct floor slabs using room boundaries and wall footprints with `build_floor_slabs`

## Retrieved Lessons
- **Room Boundary Dependency**: `trace_rooms` must precede `build_floor_slabs` (dependency-fp08-r12)
- **Wall Network Requirement**: `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` (dependency-fp08-r02)
- **Calibration Sufficiency**: `assembled_plan` and `metric_mosaic` eliminate need for east/west sheet calibration (dependency-fp08-r02)
- **Resource Constraints**: 12 work units available for slab construction (dependency-fp08-r08)
- **Publication Dependency**: `floor_slabs` must be present in inventory before `publish` (dependency-fp08-r03)

## Execution Checklist
1. **Verify Source Sheets**: Confirm `source_sheets` is in starting_stock
2. **Assemble Plan**: Use `stitch_sheets` to create `assembled_plan` if not already available
3. **Calibrate Plan**: Execute `calibrate_mosaic` to produce `metric_mosaic`
4. **Trace Rooms**: Run `trace_rooms` to generate `room_boundaries`
5. **Build Wall Footprints**: Use `build_wall_footprints` after wall network completion
6. **Construct Floor Slabs**: Execute `build_floor_slabs` with `room_boundaries` and `wall_footprints`
7. **Final Inspection**: Use `inspect` to confirm `floor_slabs` in inventory and remaining work units
8. **Submit Deliverable**: Use `publish` when all requirements are met

## Cautions
- **Missing Boundaries**: If `room_boundaries` are absent, `build_floor_slabs` will fail
- **Wall Network Dependency**: `extract_wall_axes` and `weld_endpoints` must complete before wall footprints
- **Calibration Requirement**: `metric_mosaic` is needed for accurate slab placement
- **Resource Limits**: 12 work units are allocated for this task - avoid unnecessary steps
- **Submission Condition**: `floor_slabs` must be present in inventory before using `publish`

Current observations and environment feedback always override this skill.