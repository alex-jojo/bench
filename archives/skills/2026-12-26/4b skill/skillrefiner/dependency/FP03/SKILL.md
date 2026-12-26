---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- **build_floor_slabs** requires **trace_rooms** to be present in available_outputs.
- **resolve_door_positions** must be called with **wall_solids** as input; **door_positions** is required for **cut_openings**.
- If **assembled_plan** is in starting_stock, **calibrate_mosaic** is not required for **complete_model**.
- **cut_openings** produces **walls_with_openings**, which is mandatory for **complete_model**.
- **trace_rooms** depends on **extrude_walls** and **wall_network**.
- **stitch_sheets** produces **assembled_plan**, which may bypass **calibrate_mosaic**.
- **wall_solids** is required for **resolve_door_positions** and **cut_openings**.

## Acceptance Requirements
- **complete_model** requires **walls_with_openings**, **door_positions**, and **floor_slabs** to be in available_outputs.
- **publish** is only allowed when all required artifacts (per target) are confirmed in inventory.

## Key Observations
- FP03/R09: Extrude_walls → trace_rooms → build_floor_slabs → resolve_door_positions → cut_openings is a validated path.
- FP03/R16: cut_openings is the sole producer of walls_with_openings; no alternative paths exist.
- FP03/R06: door_positions must be explicitly resolved via resolve_door_positions; no inference possible.
- FP03/R10: resolve_door_positions fails without wall_solids, confirming prerequisite dependency.

