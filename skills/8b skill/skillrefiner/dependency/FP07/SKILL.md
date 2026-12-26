---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- **build_floor_slabs** requires **trace_rooms** to generate room_boundaries (FP07/R01, FP07/R10, FP07/R16, FP07/R18). Omitting trace_rooms invalidates floor slab construction.
- **extrude_walls** must precede **cut_openings** to produce wall_solids (FP07/R10, FP07/R16). Skipping extrude_walls blocks door opening creation.
- **resolve_door_positions** depends on **wall_network** (from weld_endpoints) and **room_boundaries** (from trace_rooms) as prerequisites (FP07/R03, FP07/R12, FP07/R20). These are mandatory for accurate door scheduling.
- **cut_openings** requires **door_positions** from resolve_door_positions (FP07/R10, FP07/R16). Skipping this step prevents walls_with_openings generation.
- **walls_with_openings** is a deliverable prerequisite for publication. Missing it or floor_slabs (from build_floor_slabs) causes rejection (FP07/R02, FP07/R08, FP07/R15).
- Calibration steps (**calibrate_east_sheet**, **calibrate_west_sheet**, **calibrate_mosaic**) are optional unless assembled_plan is absent from starting_stock (FP07/R01).
- **split_intersections → weld_endpoints → build_wall_footprints → trace_rooms → build_floor_slabs** is a valid path (FP07/R18), but **extrude_walls** must still be executed for wall_solids required by resolve_door_positions.
- **inspect** must confirm all required outputs (floor_slabs, wall_solids, walls_with_openings) before **publish** (FP07/R02, FP07/R17, FP07/R19).

## Acceptance Requirements
- **Publication** requires both **floor_slabs** (via build_floor_slabs) and **wall_solids** (via extrude_walls) in inventory. Missing either blocks deliverable acceptance (FP07/R02, FP07/R08, FP07/R15).
- **walls_with_openings** depends on **extrude_walls**, **resolve_door_positions**, and **cut_openings**. Omitting any step invalidates the deliverable (FP07/R05, FP07/R17, FP07/R19).

## Terminal Acceptance
- **publish** is terminal. It executes only when floor_slabs, wall_solids, and walls_with_openings are confirmed in inventory (FP07/R01, FP07/R14, FP07/R16).

## Exceptions
- **calibrate_mosaic** is optional if assembled_plan is in starting_stock (FP07/R01).
- **split_intersections** and **build_wall_footprints** are not strictly required for resolve_door_positions, but wall_network (from weld_endpoints) is mandatory (FP07/R03, FP07/R12).

