---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- If 'assembled_plan' is in starting_stock, skip 'stitch_sheets'.
- If 'metric_mosaic' and 'assembled_plan' are in starting_stock, skip 'calibrate_east_sheet' and 'calibrate_west_sheet'.
- If 'split_axes' is in starting_stock, skip 'extract_wall_axes' and 'split_intersections'.
- 'build_floor_slabs' is required to produce 'floor_slabs'; skip if present in starting_stock.
- 'cut_openings' must follow 'extrude_walls' to generate 'walls_with_openings'.
- 'resolve_door_positions' is required for publication and depends on 'split_intersections' and 'weld_endpoints' unless 'split_axes' is present.
- 'trace_rooms' is required unless 'room_boundaries' are in starting_stock.
- 'complete_model' requires 'assembled_plan', 'walls_with_openings', and 'floor_slabs' to be present.

## Acceptance Requirements
- 'floor_slabs' must be produced via 'build_floor_slabs' if not in starting_stock.
- 'walls_with_openings' requires 'extrude_walls' → 'cut_openings' sequence.
- 'complete_model' is accepted only when 'assembled_plan', 'walls_with_openings', and 'floor_slabs' are confirmed in available_outputs.

## Terminal Acceptance
Use 'publish' only when all required outputs (floor_slabs, walls_with_openings, complete_model) are in confirmed inventory.

## Key Observations
- FP06/R07: 'floor_slabs' missing due to skipped 'build_floor_slabs' (required).
- FP06/R03: 'complete_model' failed without 'walls_with_openings' (required).
- FP06/R18: 'calibrate_mosaic' redundant when 'cut_openings' directly produces 'walls_with_openings'.
- FP06/R12: 'split_axes' in starting_stock allows skipping 'extract_wall_axes' and 'split_intersections'.
- FP06/R14: 'assembled_plan' in starting_stock skips 'stitch_sheets' and 'calibrate_mosaic'.

## Conflicts Resolved
- 'split_intersections' is optional if 'split_axes' is present (FP06/R18 vs FP06/R01).
- 'build_floor_slabs' is mandatory for 'floor_slabs' (FP06/R19 vs FP06/R12).
- 'resolve_door_positions' depends on 'split_intersections' unless 'split_axes' is available (FP06/R01 vs FP06/R18).