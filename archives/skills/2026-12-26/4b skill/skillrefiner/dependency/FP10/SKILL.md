---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Rules
- **Starting Stock**: `metric_mosaic`, `wall_axes`, `split_axes`
- **Required Operations**: `trace_rooms`, `weld_endpoints`, `resolve_door_positions`, `build_floor_slabs`, `build_wall_footprints`, `extrude_walls`, `cut_openings`, `publish`
- **Rejected Operations**: `calibrate_east_sheet`, `calibrate_west_sheet`, `calibrate_mosaic`
- **Terminal Acceptance**: All artifacts (`floor_slabs`, `walls_with_openings`, `metric_mosaic`) must be confirmed in available_outputs

## Processing Sequence
1. `trace_rooms` → `room_boundaries`
2. `weld_endpoints` (requires `split_axes`, `wall_axes`) → `wall_network`
3. `resolve_door_positions` (requires `wall_axes`, `split_axes`) → `door_positions`
4. `build_floor_slabs` (requires `room_boundaries`, `wall_network`) → `floor_slabs`
5. `build_wall_footprints` → `wall_footprints`
6. `extrude_walls` → `wall_solids`
7. `cut_openings` (requires `wall_solids`, `door_positions`) → `walls_with_openings`
8. `publish` (requires `floor_slabs`, `walls_with_openings`, `metric_mosaic`)

## Exceptions
- `stitch_sheets` and `split_intersections` are optional and not required for `complete_model`
- `calibrate_east_sheet`, `calibrate_west_sheet`, and `calibrate_mosaic` are not needed if `metric_mosaic` is in starting_stock

## Key Observations
- FP10/R14: `trace_rooms` → `build_floor_slabs` → `build_wall_footprints` → `extrude_walls` → `cut_openings` → `publish` (no calibration)
- FP10/R18: `resolve_door_positions` is mandatory for `cut_openings`
- FP10/R07: Missing `door_positions` leads to publication rejection
- FP10/R04: Missing `floor_slabs` leads to publication rejection

