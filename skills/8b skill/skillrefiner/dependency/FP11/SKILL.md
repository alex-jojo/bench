---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- **floor_slabs** requires **trace_rooms** (FP11/R01, FP11/R20) as prerequisite; build_floor_slabs must execute before publish
- **walls_with_openings** requires **cut_openings** (FP11/R05, FP11/R10, FP11/R16) which depends on **resolve_door_positions** (FP11/R06, FP11/R15, FP11/R17)
- **resolve_door_positions** requires **extract_wall_axes**, **split_intersections**, **weld_endpoints**, and **trace_rooms** (FP11/R03, FP11/R12, FP11/R15)
- **assembled_plan** requires **calibrate_east_sheet** and **calibrate_west_sheet** (FP11/R01, FP11/R02)
- **wall_network** depends on **split_axes** and **weld_endpoints** (FP11/R01, FP11/R20)
- **cut_openings** requires **wall_solids** (FP11/R04, FP11/R09)
- **wall_solids** requires **extrude_walls** (FP11/R04, FP11/R10) which depends on **build_wall_footprints** (FP11/R10, FP11/R16)
- **publish** requires **floor_slabs** and **walls_with_openings** (FP11/R02, FP11/R04, FP11/R06, FP11/R07, FP11/R08, FP11/R09, FP11/R11, FP11/R15, FP11/R17, FP11/R19)

## Acceptance requirements
- **floor_slabs**: trace_rooms must complete before build_floor_slabs (FP11/R01, FP11/R20)
- **walls_with_openings**: cut_openings must complete after resolve_door_positions (FP11/R05, FP11/R10, FP11/R16)
- **assembled_plan**: both calibrate_east_sheet and calibrate_west_sheet must complete before stitch_sheets (FP11/R01, FP11/R02)
- **wall_network**: split_intersections and weld_endpoints must complete (FP11/R01, FP11/R20)

## Starting stock
- Available outputs before first action: none (all processing operations must be explicitly called)

## Terminal acceptance
- **publish** only allowed when floor_slabs and walls_with_openings are confirmed in inventory

## Conflicts resolved
- **resolve_door_positions** is mandatory for cut_openings (FP11/R06, FP11/R15, FP11/R17) despite FP11/R05's exception
- **build_floor_slabs** is mandatory for publication (FP11/R02, FP11/R07, FP11/R09, FP11/R19) despite FP11/R01's lack of wall_solids

