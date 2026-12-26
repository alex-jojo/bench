# Complete Floor-Wall Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with room floors, walls, and scheduled door openings by reusing standardized wall preparation workflows and finalizing with calibration and publication.

## Possible Strategies
1. Stitch source sheets into an assembled plan for alignment
2. Reuse wall preparation sequence to generate walls_with_openings
3. Trace room boundaries and build floor slabs
4. Validate all required outputs before final publication

## Retrieved Lessons
- **Wall Preparation**: Use `build_wall_footprints` → `extrude_walls` → `split_intersections` → `resolve_door_positions` → `cut_openings` for structured wall creation with openings
- **Room Integration**: `trace_rooms` identifies boundaries needed for floor slab placement
- **Calibration Requirement**: `calibrate_east_sheet`, `calibrate_west_sheet`, and `calibrate_mosaic` ensure metric consistency across fragments
- **Resource Management**: 12 work units limit parallel operations; prioritize critical path steps

## Execution Checklist
- **Confirm Starting Stock**: Ensure `source_sheets` is available (initial observation)
- **Stitch Sheets**: Execute `stitch_sheets` to produce `assembled_plan`
- **Calibrate Fragments**: 
  - Run `calibrate_east_sheet` → produces `east_metric`
  - Run `calibrate_west_sheet` → produces `west_metric`
  - Execute `calibrate_mosaic` using `assembled_plan` for final metric alignment
- **Wall Preparation Sequence**:
  - `build_wall_footprints` → produces `wall_footprints`
  - `extrude_walls` → produces `wall_solids`
  - `split_intersections` → produces `split_axes`
  - `resolve_door_positions` → produces `door_positions`
  - `cut_openings` → produces `walls_with_openings`
- **Room Boundaries**: Use `trace_rooms` with `assembled_plan` to get `room_boundaries`
- **Floor Slabs**: Execute `build_floor_slabs` after wall preparation completes
- **Final Validation**: 
  - Call `inspect` to confirm `floor_slabs`, `walls_with_openings`, `room_boundaries`, `metric_mosaic`, and `assembled_plan` are present
  - Verify work units (12 total) are sufficient for remaining steps
- **Submission**: Use `publish` only when all required outputs are confirmed in inventory

## Cautions
- **Resource Limits**: 12 work units restrict parallel processing; prioritize critical path steps
- **Single-Use Constraints**: Cannot repeat completed operations like `cut_openings` or `build_floor_slabs`
- **Calibration Dependency**: Missing `east_metric`/`west_metric` prevents proper mosaic calibration
- **Submission Requirements**: All five core outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `metric_mosaic`, `assembled_plan`) must be present before `publish`
- **Order Sensitivity**: Reordering `trace_rooms` before `cut_openings` may fail due to missing wall solids

Current observations and environment feedback always override this skill.