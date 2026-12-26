---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- **Calibrate_mosaic** must precede **extract_wall_axes** to ensure metric alignment for axis extraction (FP04/R01).
- **extract_wall_axes** → **split_intersections** → **weld_endpoints** forms a required path to create **wall_network** (FP04/R03, FP04/R11).
- **trace_rooms** requires **wall_network** and produces **room_boundaries**, which is a direct input to **build_floor_slabs** (FP04/R03, FP04/R11).
- **extrude_walls** depends on **wall_network** (FP04/R10) and produces **wall_solids** required for **cut_openings**.
- **resolve_door_positions** must execute before **cut_openings** to provide **door_positions** (FP04/R14, FP04/R19).
- **cut_openings** requires both **wall_solids** and **door_positions** (FP04/R14, FP04/R19, FP04/R20).
- **build_floor_slabs** must execute before **publish** for the **complete_model** deliverable (FP04/R04, FP04/R07, FP04/R18).
- **publish** requires **floor_slabs**, **walls_with_openings**, and **assembled_plan** (FP04/R12, FP04/R16, FP04/R19).

## Prerequisites
- **walls_with_openings** depends on **wall_solids** (extrude_walls) and **door_positions** (resolve_door_positions).
- **floor_slabs** requires **room_boundaries** from **trace_rooms**.
- **wall_network** must be formed via **extract_wall_axes**, **split_intersections**, and **weld_endpoints**.

## Terminal Acceptance
- **publish** is only valid when **floor_slabs**, **walls_with_openings**, and **assembled_plan** are in inventory.
- **complete_model** deliverable is accepted only if all required outputs are present and no processing steps are missing.

## Conflicts
- **cut_openings** cannot execute without **resolve_door_positions** (FP04/R08, FP04/R17).
- **build_floor_slabs** is mandatory for **complete_model** (FP04/R04, FP04/R07, FP04/R18).

