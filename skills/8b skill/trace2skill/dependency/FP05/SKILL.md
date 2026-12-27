---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Critical Workflow Steps
1. **Calibration First**: Calibrate both fragments (`calibrate_west_sheet` and `calibrate_east_sheet`) before stitching (`stitch_sheets`).
2. **Wall Network Sequence**: Execute `extract_wall_axes` → `split_intersections` → `weld_endpoints` to create `wall_network`.
3. **Door Position Resolution**: After wall network, run `resolve_door_positions` before `cut_openings`.
4. **Final Assembly**: Stitch sheets (`stitch_sheets`) before extracting wall axes.

### Validation Checkpoints
- **Dependency Order**: `wall_axes` → `split_axes` → `wall_network` → `resolve_door_positions`.
- **Submission Requirements**: Confirm `floor_slabs`, `walls_with_openings`, `room_boundaries`, and `door_positions` are present. Ensure `assembled_plan` and `east_metric`/`west_metric` are in inventory.
- **No Repeats**: Avoid reusing completed tools (e.g., `calibrate_west_sheet` after `stitch_sheets`).
- **Inventory Check**: Always inspect available_outputs before processing to verify required inputs.

### Pre-Submission Verification
Before using `publish`, inspect inventory to confirm all required artifacts (floor_slabs, wall_solids, door_positions) are present. Always complete: `calibrate_west_sheet` → `calibrate_east_sheet` → `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `resolve_door_positions` → `cut_openings` → `trace_rooms` → `build_floor_slabs`.


## Learning objective

## Critical Processing Sequence
1. `calibrate_west_sheet` → `calibrate_east_sheet` → `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `resolve_door_positions` → `cut_openings` → `trace_rooms` → `build_floor_slabs`.
2. Ensure `east_metric` and `source_sheets` are in starting inventory.
3. Final step: Use `publish` only when `floor_slabs`, `walls_with_openings`, and `room_boundaries` are confirmed.