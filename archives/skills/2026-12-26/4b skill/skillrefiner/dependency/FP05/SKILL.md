---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- **build_floor_slabs** requires **room_boundaries** and **wall_network**; **calibrate_east_sheet** and **calibrate_west_sheet** are not mandatory if **east_metric** and **west_metric** are in starting_stock.
- **cut_openings** requires **build_wall_footprints** and **extrude_walls**; **resolve_door_positions** is optional but may be needed in some paths.
- **resolve_door_positions** requires **wall_axes** and **split_axes**; **wall_network** is not a mandatory prerequisite.
- **build_wall_footprints** must precede **extrude_walls** in some paths.
- **publish** is valid only when **floor_slabs**, **walls_with_openings**, and **door_positions** are confirmed in available_outputs.
- **split_intersections** and **extract_wall_axes** produce **split_axes** and **wall_axes** in starting_stock, allowing alternative paths.

## Accepted Targets
- **complete_model**: Requires **floor_slabs** (from **build_floor_slabs**) and **wall_solids** (from **extrude_walls**).
- **assembled_plan**: Valid if **stitch_sheets** is used without **calibrate_mosaic**.

## Rejected Operations
- **build_floor_slabs** cannot be skipped if **floor_slabs** are required for **complete_model**.
- **cut_openings** must follow **extrude_walls** and **weld_endpoints** to produce **walls_with_openings**.

## Key Observations
- FP05/R02: Valid path: stitch_sheets → extract_wall_axes → split_intersections → weld_endpoints → build_wall_footprints → trace_rooms → build_floor_slabs.
- FP05/R06: Valid path: extract_wall_axes → split_intersections → weld_endpoints → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings.
- FP05/R09: Valid path: extrude_walls → resolve_door_positions → cut_openings → trace_rooms → build_floor_slabs.
- FP05/R18: Valid path: weld_endpoints → build_wall_footprints → trace_rooms → build_floor_slabs.

## Unresolved Branches
- **calibrate_mosaic** may be optional if **assembled_plan** is sufficient for **complete_model**.
- **resolve_door_positions** may be skipped if **door_positions** are inferred from **wall_axes** and **split_axes**.
