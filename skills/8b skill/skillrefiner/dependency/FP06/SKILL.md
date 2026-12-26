---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Rules
- **Mandatory prerequisite**: `build_floor_slabs` must be executed before `publish` (FP06/R02/R12/R14/R16/R19/R20). If `assembled_plan` or `metric_mosaic` are missing from starting_stock, execute `calibrate_east_sheet`, `calibrate_west_sheet`, and `stitch_sheets` before `build_floor_slabs`.
- **Sequential dependency**: `resolve_door_positions` must precede `cut_openings` (FP06/R10/R14/R16). `cut_openings` must precede `trace_rooms` (FP06/R10/R14). `trace_rooms` must precede `build_floor_slabs` (FP06/R10/R14/R16/R19/R20).
- **Structural dependency**: `walls_with_openings` requires `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`). `resolve_door_positions` requires `assembled_plan` and `metric_mosaic` (FP06/R06/R13/R17/R19/R20).
- **Network dependency**: `wall_network` (from `weld_endpoints`) is required for `build_wall_footprints` (FP06/R11/R14). `wall_network` depends on `split_intersections` (FP06/R03/R11/R14/R17).
- **Publication requirement**: `publish` succeeds only if `floor_slabs`, `walls_with_openings`, `room_boundaries`, `wall_network`, and `wall_solids` are present (FP06/R02/R10/R11/R12/R14/R16/R18/R20).

## Acceptance conditions
- **Terminal acceptance**: `publish` is executed only when all deliverables (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `wall_network`, `wall_solids`) are confirmed in `available_outputs`.
- **Rejected operations**: Any missing prerequisite (e.g., `floor_slabs` absent for `publish`) or invalid sequence (e.g., `cut_openings` before `resolve_door_positions`) results in publication failure (FP06/R04/R06/R07/R13/R15/R17/R19/R20).

## Supported exceptions
- If `assembled_plan` and `metric_mosaic` are present in starting_stock, skip calibration tools.
- If `wall_network` is generated via `split_intersections`/`weld_endpoints`, bypass `build_wall_footprints` (FP06/R18).

## Key observations
- `build_floor_slabs` is mandatory for all successful publications (FP06/R02/R12/R14/R16/R19/R20).
- `walls_with_openings` requires `cut_openings` and `resolve_door_positions` (FP06/R04/R06/R13/R17/R19/R20).
- `trace_rooms` must precede `build_floor_slabs` in all valid workflows (FP06/R10/R14/R16/R19/R20).
- Calibration tools are optional if `assembled_plan` and `metric_mosaic` are in starting_stock (FP06/R02/R12/R14/R16/R18/R20).

confidence":0.95
