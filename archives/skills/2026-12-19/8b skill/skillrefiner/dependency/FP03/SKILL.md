---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- **If** `assembled_plan` is not in starting_stock: 
  1. Use `calibrate_east_sheet` and `calibrate_west_sheet` to produce `east_metric` and `west_metric`
  2. Use `stitch_sheets` to create `assembled_plan`
- **Always**: 
  1. Use `extract_wall_axes` to produce `wall_axes`
  2. Use `split_intersections` to create `split_axes`
  3. Use `weld_endpoints` to generate `wall_network`
  4. Use `build_wall_footprints` to produce `wall_footprints`
  5. Use `extrude_walls` to create `wall_solids`
  6. Use `trace_rooms` to generate `room_boundaries`
  7. Use `resolve_door_positions` requiring `assembled_plan` (from stitch_sheets or starting_stock) and `room_boundaries` to produce `door_positions`
  8. Use `cut_openings` requiring `wall_solids` and `door_positions` to create `walls_with_openings`
  9. Use `build_floor_slabs` requiring `room_boundaries` to produce `floor_slabs`
- **Only when** `floor_slabs` and `walls_with_openings` are available: 
  1. Use `publish` to finalize deliverables

## Prerequisites
- `resolve_door_positions` requires `assembled_plan` (from stitch_sheets or starting_stock) and `room_boundaries`
- `cut_openings` requires `wall_solids` (from extrude_walls) and `door_positions` (from resolve_door_positions)
- `build_floor_slabs` requires `room_boundaries` (from trace_rooms)
- `publish` requires `floor_slabs` and `walls_with_openings`

## Acceptance
- Terminal acceptance occurs only when `publish` is called with all required deliverables present
- Calibration steps (calibrate_east_sheet, calibrate_west_sheet, stitch_sheets) are optional if `assembled_plan` is in starting_stock

## Exceptions
- `build_wall_footprints` is optional if wall_network is formed via weld_endpoints alone
- `calibrate_mosaic` is not required if `assembled_plan` is available

## Confidence
0.95
