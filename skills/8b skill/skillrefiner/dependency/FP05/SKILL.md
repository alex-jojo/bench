---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- **Calibration first**: Execute `calibrate_east_sheet` and `calibrate_west_sheet` before `stitch_sheets` to produce `assembled_plan` (required for wall axis extraction).
- **Axis preparation**: Run `extract_wall_axes` → `split_intersections` → `weld_endpoints` to generate `split_axes` and `wall_network` (prerequisite for `build_wall_footprints` and `resolve_door_positions`).
- **Wall construction**: After `wall_network`, execute `build_wall_footprints` → `trace_rooms` → `build_floor_slabs` to create `room_boundaries` and `floor_slabs` (mandatory for publication, as absent in FP05/R03/R07/R13).
- **Openings processing**: Perform `extrude_walls` → `resolve_door_positions` → `cut_openings` to generate `wall_solids` and `walls_with_openings` (required for `complete_model`, as missing in FP05/R08/R17).
- **Publication condition**: Only invoke `publish` when both `floor_slabs` (from `build_floor_slabs`) and `walls_with_openings` (from `cut_openings`) are present in inventory. Reject if either is missing (as in FP05/R05/R15).

## Supported exceptions
- `calibrate_mosaic` is optional unless alignment issues arise (not required for deliverables in FP05/R06/R14).
- `door_positions` from starting_stock can bypass `resolve_door_positions` only if `cut_openings` is skipped (as in FP05/R20).

## Key observations
- FP05/R03/R07/R13: `floor_slabs` is mandatory; no tool generates it except `build_floor_slabs`.
- FP05/R08/R17: `walls_with_openings` requires `extrude_walls` and `cut_openings` (not bypassed by `door_positions`).
- FP05/R05/R15: `resolve_door_positions` is critical for openings; absent in rejected workflows.
- FP05/R10/R17: `trace_rooms` failure invalidates workflow unless `room_boundaries` is present.

confidence":0.95
