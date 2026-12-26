---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- **build_floor_slabs** requires **room_boundaries** from **trace_rooms**, which depends on **wall_network** from **weld_endpoints** (FP01/R02, FP01/R20)
- **resolve_door_positions** must follow **split_intersections** and precede **cut_openings** (FP01/R07, FP01/R18)
- **cut_openings** requires **wall_solids** (from **extrude_walls**) and **door_positions** (from **resolve_door_positions**) (FP01/R11, FP01/R17)
- **walls_with_openings** is mandatory for **publish** (FP01/R08, FP01/R19)
- **calibrate_east_sheet** is optional if **west_metric** exists in starting_stock (FP01/R02)
- **stitch_sheets** produces **assembled_plan** required for wall processing (FP01/R02)
- **inspect** must confirm all required outputs (floor_slabs, walls_with_openings, room_boundaries) before **publish** (FP01/R03, FP01/R15)

## Prerequisites
- **wall_network** requires **extract_wall_axes → split_intersections → weld_endpoints** (FP01/R01, FP01/R16)
- **room_boundaries** requires **trace_rooms** after **wall_network** (FP01/R12, FP01/R20)
- **wall_solids** requires **build_wall_footprints → extrude_walls** (FP01/R05, FP01/R10)
- **door_positions** requires **resolve_door_positions** after **split_intersections** (FP01/R07, FP01/R18)

## Terminal Acceptance
- **publish** succeeds only when **floor_slabs**, **walls_with_openings**, and **room_boundaries** are in inventory (FP01/R09, FP01/R10)
- **floor_slabs** is mandatory for complete_model deliverable (FP01/R03, FP01/R15)
- **walls_with_openings** is mandatory for complete_model deliverable (FP01/R08, FP01/R19)

## Unresolved
- **calibrate_mosaic** applicability remains untested (FP01/R20)
- **door_positions** alternative generation methods are untested (FP01/R07, FP01/R13)

