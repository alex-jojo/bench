---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- **Mandatory sequence for walls_with_openings**: `split_intersections` → `weld_endpoints` → `extract_wall_axes` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`.
- **Mandatory sequence for floor_slabs**: `weld_endpoints` → `trace_rooms` → `build_floor_slabs`.
- **Critical dependency for door_positions**: `split_intersections` → `weld_endpoints` → `resolve_door_positions`.
- **Assembled_plan is optional**: If `assembled_plan` is in starting_stock, it is not required for deliverable acceptance if all necessary outputs (e.g., `walls_with_openings`, `floor_slabs`) are generated via the sequence.
- **Metric_mosaic is required for complete_model**: `calibrate_east_sheet` → `calibrate_west_sheet` → `stitch_sheets` → `calibrate_mosaic` if `assembled_plan` is not used.

## Prerequisites
- `split_intersections` requires `wall_axes` (from `extract_wall_axes`).
- `weld_endpoints` requires `split_axes` (from `split_intersections`).
- `resolve_door_positions` requires `split_axes` and `wall_network` (from `weld_endpoints`).
- `cut_openings` requires `wall_solids` (from `extrude_walls`) and `door_positions`.
- `build_floor_slabs` requires `room_boundaries` (from `trace_rooms`) and `wall_network`.

## Acceptance Requirements
- `walls_with_openings` must be present for publication.
- `floor_slabs` must be present for publication.
- `door_positions` must be present for publication.
- `metric_mosaic` is required if deliverable is `complete_model` and `assembled_plan` is not used.

## Terminal Acceptance
- Use `publish` only when all required outputs (`walls_with_openings`, `floor_slabs`, `door_positions`, `metric_mosaic`) are confirmed in `available_outputs`.

