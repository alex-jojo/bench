# Complete Model Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with calibrated walls, floors, and door openings using existing fragmented drawings and metric calibrations.

## Possible Strategies
1. Validate starting stock contains all required outputs: `assembled_plan`, `door_positions`, `east_metric`, `west_metric`, `wall_network`, `split_axes`, `wall_axes`, `room_boundaries`
2. Extrude wall footprints to create full-height wall solids
3. Cut door openings in wall solids using resolved door positions
4. Build room floor slabs based on room boundaries
5. Calibrate assembled drawing for metric consistency
6. Publish final model when all deliverables are complete

## Retrieved Lessons
- **Wall Network Calibration**: Use `split_intersections` and `weld_endpoints` on existing `wall_axes` to maintain network integrity
- **Door Opening Workflow**: `cut_openings` requires both `wall_solids` and `door_positions` (both present in starting stock)
- **Floor Slab Construction**: `build_floor_slabs` depends on `room_boundaries` (already available)
- **Metric Calibration**: `calibrate_mosaic` ensures coordinate system consistency across fragments

## Execution Checklist
- **Confirm starting stock**: `assembled_plan`, `door_positions`, `wall_network`, `room_boundaries` must be present
- **Extrude walls**: Use `extrude_walls` to generate `wall_solids` from `wall_network`
- **Cut openings**: Execute `cut_openings` with existing `door_positions` to produce `walls_with_openings`
- **Build floors**: Run `build_floor_slabs` based on `room_boundaries`
- **Calibrate mosaic**: Apply `calibrate_mosaic` to ensure metric consistency
- **Final validation**: Confirm `floor_slabs`, `walls_with_openings`, `room_boundaries`, and `assembled_plan` are available
- **Publish**: Use `publish` when all required outputs are in inventory

## Cautions
- Do not re-execute completed operations like `stitch_sheets` or `calibrate_east_sheet`
- Verify `metric_mosaic` calibration before final submission
- Monitor work_units: this workflow requires 12 units (100% of available resources)
- Ensure `walls_with_openings` is created before publication

Current observations and environment feedback always override this skill.