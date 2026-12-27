---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Rules
- **floor_slabs**: Requires `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs`. If `split_axes` are in starting_stock, `split_intersections` is optional.
- **walls_with_openings**: Requires `extrude_walls` → `resolve_door_positions` → `cut_openings`. If `wall_solids` or `door_positions` are in starting_stock, these steps may be skipped.
- **door_positions**: Mandatory via `resolve_door_positions` (no alternative tools produce this output).
- **metric_mosaic**: Required if `metric_mosaic` is not in starting_stock; produced by `calibrate_mosaic`.
- **assembled_plan**: If present in starting_stock, `stitch_sheets` is optional.
- **split_axes**: If present in starting_stock, `split_intersections` is optional.

## Acceptance Requirements
- **complete_model**: Must include `floor_slabs` and `metric_mosaic` in confirmed inventory.
- **walls_with_openings**: Must include `walls_with_openings` in confirmed inventory.
- **door_positions**: Must include `door_positions` in confirmed inventory.

## Key Observations
- FP11/R01: `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs` is a required sequence.
- FP11/R03: `resolve_door_positions` is mandatory for `door_positions` (no alternative tools).
- FP11/R04: `cut_openings` is required for `walls_with_openings` (no alternative tools).
- FP11/R10: `stitch_sheets` is optional if `assembled_plan` is in starting_stock.
- FP11/R14: `split_intersections` is optional if `split_axes` are in starting_stock.

## Conflicts Resolved
- FP11/R20: `split_intersections` is optional if `split_axes` are in starting_stock.
- FP11/R02: `build_floor_slabs` and `calibrate_mosaic` are required for `complete_model`.

