---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- **Starting Stock**: `assembled_plan` allows bypassing `calibrate_east_sheet`, `calibrate_west_sheet`, and `calibrate_mosaic` for `resolve_door_positions`.
- **build_floor_slabs**: Requires `room_boundaries` (from `trace_rooms`) and `wall_network` (from `weld_endpoints`). `weld_endpoints` must precede `trace_rooms`, but `split_intersections` is optional.
- **walls_with_openings**: Requires `extrude_walls` (if `wall_solids` not in starting stock), `trace_rooms`, `resolve_door_positions`, and `cut_openings`. `cut_openings` needs both `wall_solids` and `door_positions`.
- **complete_model**: Mandates `wall_solids`, `walls_with_openings`, `door_positions`, and `floor_slabs`. `assembled_plan` alone is insufficient.
- **floor_slabs**: Only produced by `build_floor_slabs`. Missing `floor_slabs` invalidates `publish` unless explicitly generated.
- **resolve_door_positions**: Requires `wall_axes` and `wall_network`. Bypasses calibration if `assembled_plan` is present.

## Key Observations
- FP04/R01: `resolve_door_positions` bypassed calibration when `assembled_plan` was in starting stock.
- FP04/R11: `weld_endpoints` was not required for `build_floor_slabs` in an alternate path.
- FP04/R12: `split_intersections` was skipped in a successful trajectory.
- FP04/R07: `build_floor_slabs` must be called to generate `floor_slabs`.
- FP04/R16: `assembled_plan` allowed skipping east/west calibration for `resolve_door_positions`.

## Terminal Acceptance
Publish only when all required artifacts (`floor_slabs`, `wall_solids`, `walls_with_openings`, `door_positions`) are confirmed in `available_outputs`. Missing any artifact results in publication rejection.