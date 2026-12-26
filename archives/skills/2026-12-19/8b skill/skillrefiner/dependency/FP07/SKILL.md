---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- **build_floor_slabs** requires **room_boundaries** (from trace_rooms) and **wall_network** (from weld_endpoints) as prerequisites. Missing these causes publication rejection (FP07/R02, R08, R15, R19).
- **cut_openings** is mandatory for **walls_with_openings** (FP07/R04, R09, R17), requiring **door_positions** (from resolve_door_positions) and **wall_solids** (starting_stock) as inputs.
- **resolve_door_positions** depends on **wall_network** (from weld_endpoints) and **room_boundaries** (from trace_rooms) being available before execution (FP07/R07, R11, R20).
- **trace_rooms** is not required for **walls_with_openings** (FP07/R05), but **room_boundaries** is still needed for **build_floor_slabs**.
- **wall_network** must be established via **split_intersections** and **weld_endpoints** before **build_wall_footprints** (R01/R18) or **resolve_door_positions** (R07/R20).
- **assemble_plan** (via stitch_sheets) is optional for deliverables not requiring metric alignment (FP07/R13, R18).
- **publish** requires **floor_slabs** (from build_floor_slabs) and **walls_with_openings** (from cut_openings) to be in inventory; missing either causes rejection (FP07/R08, R15, R19).

## Acceptance requirements
- **complete_model** deliverable: **floor_slabs** (mandatory, no alternatives) and **walls_with_openings** (via cut_openings) must be present.
- **door_positions** deliverable: **resolve_door_positions** must execute after **wall_network** and **room_boundaries** are available.

## Starting stock
- Available before first action: wall_axes, split_axes, wall_network (from weld_endpoints), wall_solids, assembled_plan (if stitched), and east/west metrics (if calibrated).

## Terminal acceptance
- **publish** only allowed when **floor_slabs** and **walls_with_openings** are confirmed in inventory. No alternative derivation paths exist for these outputs.

## Conflicts
- **trace_rooms** is not required for **walls_with_openings** (FP07/R05) but remains necessary for **build_floor_slabs** (R01/R13/R16).
- **cut_openings** is mandatory for **walls_with_openings** (R04/R09/R17), overriding any potential alternative pathways.

