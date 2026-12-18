---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Workflow rules
- **build_floor_slabs** requires **room_boundaries** (from trace_rooms) and must execute before publish.
- **trace_rooms** requires **wall_network** (from weld_endpoints or split_intersections + weld_endpoints) and produces room_boundaries.
- **cut_openings** requires **door_positions** (from resolve_door_positions or starting_stock) and produces walls_with_openings.
- **resolve_door_positions** is mandatory if door_positions are not in starting_stock.
- **extrude_walls** requires **wall_footprints** (from build_wall_footprints) and **wall_network**.
- **calibrate_mosaic** must precede **extract_wall_axes** for metric alignment.
- **stitch_sheets** is required to assemble fragmented plans before calibrating.
- **publish** requires **floor_slabs**, **walls_with_openings**, and **door_positions** in inventory.

## Success conditions
- All required outputs (floor_slabs, walls_with_openings, door_positions) must be present.
- **cut_openings** must execute to generate walls_with_openings.
- **build_floor_slabs** must execute to generate floor_slabs.
- **resolve_door_positions** must execute if door_positions are not in starting_stock.
- **calibrate_mosaic** must execute if fragmented plans (east/west sheets) are in starting_stock.

## Rejected operations
- Missing **cut_openings** leads to publication failure (FP10/R02, R09, R16, R17).
- Missing **floor_slabs** leads to publication failure (FP10/R06, R15).
- Missing **door_positions** leads to publication failure (FP10/R07, R13).
- Skipping **resolve_door_positions** when door_positions are not in starting_stock causes failure (FP10/R07).
- Skipping **calibrate_mosaic** when fragmented sheets are present causes axis extraction failures (FP10/R01).

## Terminal acceptance
- **publish** is called only when all required outputs (floor_slabs, walls_with_openings, door_positions) are confirmed in inventory.
- No irreversible processing steps are repeated.

