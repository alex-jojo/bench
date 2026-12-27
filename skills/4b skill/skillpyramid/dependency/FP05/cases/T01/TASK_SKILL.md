# Complete Floor and Wall Model with Door Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct a complete architectural model that includes calibrated fragments, resolved door openings, and validated structural elements (floor slabs, walls with openings, and room boundaries).

## Possible Strategies
1. **Calibrate Assembled Drawing**: Use `calibrate_mosaic` to generate `metric_mosaic` (required for final validation).
2. **Resolve Door Positions**: Locate scheduled openings in model coordinates using `resolve_door_positions`.
3. **Cut Openings**: Modify wall solids to include door openings via `cut_openings`.
4. **Trace Rooms**: Identify room boundaries with `trace_rooms`.
5. **Build Floors**: Construct floor slabs using room boundaries via `build_floor_slabs`.
6. **Validate Outputs**: Confirm all required artifacts (`floor_slabs`, `walls_with_openings`, `metric_mosaic`) are in the inventory before publishing.

## Retrieved Lessons
- **model-construction-pipeline**: Sequential calibration, assembly, and structural processing are critical.
- **dependency-fp05-r03**: `calibrate_mosaic` is required to generate `metric_mosaic` for final acceptance.
- **dependency-fp05-r09**: Model completeness depends on resolving door positions and cutting openings.
- **dependency-fp05-r19**: Door openings must be explicitly resolved (`resolve_door_positions`) to meet deliverable requirements.
- **dependency-fp05-r14**: `cut_openings` and `trace_rooms` are essential for producing `walls_with_openings` and `room_boundaries`.
- **dependency-fp05-r16**: Valid sequences of `build_floor_slabs`, `trace_rooms`, and `resolve_door_positions` ensure final model validation.

## Execution Checklist
1. **Calibrate Mosaic**: Run `calibrate_mosaic` to generate `metric_mosaic` (required for publish).
2. **Resolve Door Positions**: Execute `resolve_door_positions` to map openings to model coordinates.
3. **Cut Openings**: Use `cut_openings` on `wall_solids` to produce `walls_with_openings`.
4. **Trace Rooms**: Run `trace_rooms` to define room boundaries (`room_boundaries`).
5. **Build Floors**: Construct floor slabs using `room_boundaries` via `build_floor_slabs`.
6. **Publish**: Confirm `floor_slabs`, `walls_with_openings`, and `metric_mosaic` are in inventory before using `publish`.

## Cautions
- **Single-Use Processing**: Do not repeat steps like `calibrate_mosaic` or `cut_openings` once completed.
- **Missing Calibration**: `metric_mosaic` is required for final validation; omitting it voids the candidate.
- **Order Dependency**: Steps must follow calibration → assembly → structural processing → validation.
- **Inventory Verification**: Always check available_outputs before proceeding to avoid irreversible errors.
- **Work Unit Management**: Allocate work units for calibration and stitching steps to avoid resource exhaustion.