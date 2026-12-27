---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- **Starting Stock**: Begin with `assembled_plan`, `metric_mosaic`, `wall_axes`, `split_axes`, `wall_network`, `wall_footprints`, `wall_solids`, `door_positions`, `room_boundaries`, `floor_slabs`, `walls_with_openings`, `split_intersections`, `wall_axes`, `wall_network`, `wall_solids`, `door_positions`, `room_boundaries`, `floor_slabs`, `walls_with_openings`.
- **Mandatory Steps**: 
  - `build_floor_slabs` must be called to generate `floor_slabs` (required_output).
  - `cut_openings` must be called to generate `walls_with_openings` (required_output).
  - `resolve_door_positions` must be called to generate `door_positions` (required for `walls_with_openings`). 
  - `split_intersections` must precede `weld_endpoints` (required for `wall_network`). 
  - `resolve_door_positions` must precede `cut_openings` (required for `walls_with_openings`). 
- **Conditional Skipping**: 
  - If `assembled_plan` or `metric_mosaic` are in starting_stock, skip `calibrate_east_sheet`, `calibrate_west_sheet`, and `calibrate_mosaic`.
- **Terminal Acceptance**: 
  - `publish` is allowed only when `wall_solids`, `walls_with_openings`, `floor_slabs`, and `metric_mosaic` are all in available_outputs.

## Tool Sequences
- **walls_with_openings**: `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`
- **floor_slabs**: `weld_endpoints` → `trace_rooms` → `build_floor_slabs`
- **complete_model**: `extrude_walls` → `resolve_door_positions` → `cut_openings` → `trace_rooms` → `build_floor_slabs` → `publish`

## Key Observations
- FP02/R06: `split_intersections` → `weld_endpoints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` (validated for `walls_with_openings`)
- FP02/R05: `weld_endpoints` → `trace_rooms` → `build_floor_slabs` (validated without calibration when `assembled_plan`/`metric_mosaic` present)
- FP02/R14: `cut_openings` directly produces `walls_with_openings` (required output)
- FP02/R11: `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs` (validated without calibration)
- FP02/R20: `build_floor_slabs` is mandatory for `floor_slabs` (required_output)

