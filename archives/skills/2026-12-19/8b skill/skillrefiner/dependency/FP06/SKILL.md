---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- **build_floor_slabs** requires **room_boundaries** from **trace_rooms** (confirmed by FP06/R02, R12). Execute trace_rooms before build_floor_slabs.
- **extrude_walls** requires **wall_footprints** from **build_wall_footprints** (FP06/R05, R14). Execute build_wall_footprints before extrude_walls.
- **cut_openings** requires **door_positions** (from starting_stock or **resolve_door_positions**) and **wall_solids** from **extrude_walls** (FP06/R11, R16, R18). Execute resolve_door_positions before cut_openings.
- **resolve_door_positions** is mandatory for **publish** (FP06/R06, R13, R20). Missing door_positions causes publication failure.
- **walls_with_openings** (from cut_openings) and **floor_slabs** (from build_floor_slabs) are both required for **publish** (FP06/R04, R07, R15, R17, R19). Missing either causes rejection.
- **trace_rooms** is required for **build_floor_slabs** (FP06/R02, R12). Skipping violates completion criteria.
- **calibrate_mosaic** is optional unless fragments need alignment (FP06/R01). Avoid unless axis/intersection steps (extract_wall_axes, split_intersections, weld_endpoints) are incomplete.
- **publish** requires all outputs: **walls_with_openings**, **floor_slabs**, and **room_boundaries** (FP06/R10, R14, R20). Verify all are present before submitting.

## Prerequisites
- **trace_rooms** → **build_floor_slabs**
- **build_wall_footprints** → **extrude_walls** → **cut_openings**
- **resolve_door_positions** → **cut_openings** → **publish**
- **extract_wall_axes** → **split_intersections** → **weld_endpoints** (if wall_network is needed for footprints)

## Terminal acceptance
- **publish** is terminal. Requires: 
  - **walls_with_openings** (from cut_openings)
  - **floor_slabs** (from build_floor_slabs)
  - **room_boundaries** (from trace_rooms)
  - **door_positions** (from resolve_door_positions or starting_stock)

## Unresolved
- **calibrate_east_sheet**/**calibrate_west_sheet** are context-dependent. Required only if fragments need alignment beyond axis/intersection steps.

