---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- **trace_rooms** must execute first to produce **room_boundaries**, required for **build_floor_slabs** (FP08/R02, FP08/R12, FP08/R13).
- **weld_endpoints** generates **wall_network**, prerequisite for **build_wall_footprints** and all wall operations (FP08/R02, FP08/R12, FP08/R13).
- **build_wall_footprints** requires **wall_network** from **weld_endpoints** (FP08/R05, FP08/R13).
- **extrude_walls** produces **wall_solids**, needed for **cut_openings** (FP08/R05, FP08/R13, FP08/R19).
- **resolve_door_positions** generates **door_positions**, required for **cut_openings** and publication (FP08/R04, FP08/R11, FP08/R10).
- **cut_openings** depends on **wall_solids** (from **extrude_walls**) and **door_positions** (from **resolve_door_positions**), producing **walls_with_openings** (FP08/R04, FP08/R17, FP08/R19).
- **build_floor_slabs** requires **room_boundaries** from **trace_rooms** and must execute before **publish** (FP08/R03, FP08/R08, FP08/R15).
- **publish** is only valid when **walls_with_openings** and **floor_slabs** are present (FP08/R04, FP08/R10, FP08/R13).

## Prerequisites
- **walls_with_openings** requires **extrude_walls** → **resolve_door_positions** → **cut_openings** (Cluster 0, FP08/R05, FP08/R19).
- **floor_slabs** requires **trace_rooms** → **build_floor_slabs** (Cluster 1, FP08/R02, FP08/R12).
- **wall_network** must precede **build_wall_footprints** and **extrude_walls** (Cluster 2, FP08/R05, FP08/R13).

## Terminal acceptance
- **publish** succeeds only when **walls_with_openings** and **floor_slabs** are in inventory (FP08/R10, FP08/R13, FP08/R20).
- **walls_with_openings** requires **cut_openings** to execute (Cluster 100, FP08/R04, FP08/R17).
- **floor_slabs** is mandatory; its absence causes publication failure (Cluster 102, FP08/R03, FP08/R15).

## Exceptions
- **Calibrate tools** (e.g., calibrate_east_sheet) are optional if their outputs are in starting_stock (Cluster 2, FP08/R13).
- **resolve_door_positions** is required for **door_positions**; no valid workflow bypasses it (Cluster 101, FP08/R07, FP08/R11).

