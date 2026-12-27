---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- **build_floor_slabs** requires **trace_rooms** and **weld_endpoints** (weld_endpoints → trace_rooms → build_floor_slabs)
- **resolve_door_positions** requires **wall_axes** and **split_axes** (split_intersections → weld_endpoints → trace_rooms → resolve_door_positions)
- **cut_openings** requires **extrude_walls** and **resolve_door_positions** (extrude_walls → resolve_door_positions → cut_openings)
- **publish** requires **floor_slabs**, **walls_with_openings**, and **door_positions** (build_floor_slabs → cut_openings → resolve_door_positions → publish)
- If **assembled_plan** is in starting_stock, **stitch_sheets** is not required
- If **east_metric** and **west_metric** are in starting_stock, **calibrate_east_sheet** and **calibrate_west_sheet** are not needed
- **split_intersections** is optional but used in some valid sequences (e.g., FP03/R01)

## Acceptance Requirements
- **floor_slabs** must be produced by **build_floor_slabs**
- **walls_with_openings** must be produced by **cut_openings**
- **door_positions** must be produced by **resolve_door_positions**
- **assembled_plan** is a starting_stock artifact and bypasses **stitch_sheets**

## Key Observations
- FP03/R02: Missing **build_floor_slabs** led to rejection of **complete_model**
- FP03/R04: Missing **cut_openings** resulted in no **walls_with_openings**
- FP03/R06: Missing **resolve_door_positions** caused rejection of **door_positions**
- FP03/R07: Missing **build_floor_slabs** invalidated **complete_model**
- FP03/R13: Missing **cut_openings** left **walls_with_openings** unproduced
- FP03/R15: Missing **resolve_door_positions** caused **door_positions** absence
- FP03/R17: No **cut_openings** action left **walls_with_openings** ungenerated
- FP03/R19: Missing **build_floor_slabs**, **cut_openings**, or **resolve_door_positions** caused publication failure

## Conflicts Resolved
- FP03/R01 confirms **weld_endpoints → trace_rooms → build_floor_slabs** sequence is valid
- FP03/R05 validates **extrude_walls → resolve_door_positions → cut_openings** for **walls_with_openings**
- FP03/R09 shows **assembled_plan** in starting_stock bypasses **stitch_sheets**
- FP03/R18 confirms **east_metric** and **west_metric** in starting_stock make **calibrate_east_sheet** and **calibrate_west_sheet** optional

confidence:0.95