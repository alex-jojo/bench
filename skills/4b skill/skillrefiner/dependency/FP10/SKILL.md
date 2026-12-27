---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- **trace_rooms** must be executed first to generate **room_boundaries** (required for **build_floor_slabs**).
- **build_floor_slabs** requires **room_boundaries** and produces **floor_slabs** (deliverable for some cases).
- **extrude_walls** must be called after **trace_rooms** to generate **wall_solids**.
- **resolve_door_positions** is mandatory to produce **door_positions**, which is required for **cut_openings**.
- **cut_openings** must follow **extrude_walls** and **build_wall_footprints** (though **build_wall_footprints** is not required for deliverable in some cases, it is included in validated paths).
- **calibrate_east_sheet** and **calibrate_west_sheet** are required to generate **east_metric** and **west_metric** (needed for **complete_model** acceptance).
- **stitch_sheets** must be called to produce **assembled_plan**, which is part of **complete_model**.
- **publish** is only allowed when all required outputs (e.g., **walls_with_openings**, **east_metric**, **west_metric**, **assembled_plan**) are confirmed in available_outputs.

## Prerequisites
- **trace_rooms** must be called before **build_floor_slabs**.
- **resolve_door_positions** must be called before **cut_openings**.
- **calibrate_east_sheet** and **calibrate_west_sheet** must be called before **publish** for **complete_model**.
- **stitch_sheets** must be called before **publish** if **assembled_plan** is not in starting_stock.

## Acceptance Requirements
- For **floor_slabs**: **build_floor_slabs** must be confirmed in available_outputs.
- For **complete_model**: **assembled_plan**, **east_metric**, **west_metric**, and **walls_with_openings** must be confirmed in available_outputs.

## Key Observations
- FP10/R01: **resolve_door_positions** is critical for **door_positions** (required for **cut_openings**).
- FP10/R05: **cut_openings** must follow **extrude_walls** and **build_wall_footprints**.
- FP10/R04: **calibrate_east_sheet** and **calibrate_west_sheet** are required for **complete_model**.
- FP10/R14: **assembled_plan** is in starting_stock, so **stitch_sheets** may be skipped if not needed.

