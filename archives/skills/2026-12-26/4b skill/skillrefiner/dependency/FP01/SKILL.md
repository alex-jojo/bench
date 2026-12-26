---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- **build_floor_slabs** must be executed before **publish**, with **floor_slabs** present in available_outputs. Prerequisite steps (calibrate_mosaic, stitch_sheets, trace_rooms) must complete before this tool is used.
- **resolve_door_positions** requires **wall_network** (from weld_endpoints) as a prerequisite; **split_axes** is optional and not strictly required for **door_positions** generation (evidence from FP01/R01).
- **cut_openings** must be called after **extrude_walls** and **resolve_door_positions** to produce **walls_with_openings**; starting_stock items like wall_network and split_axes are not required for this output.
- If **assembled_plan** is present in starting_stock, **calibrate_east_sheet** and **calibrate_west_sheet** are not required for **complete_model** delivery (evidence: FP01/R09).
- **complete_model** requires **door_positions** (from resolve_door_positions) and **floor_slabs** (from build_floor_slabs) for acceptance.
- **stitch_sheets** is not required when **assembled_plan** is pre-existing.

## Terminal Acceptance
- **publish** is only allowed when all artifacts (floor_slabs, walls_with_openings, door_positions, assembled_plan) are confirmed in available_outputs.
- **complete_model** is accepted only when **floor_slabs**, **walls_with_openings**, and **door_positions** are present in available_outputs.

## Key Observations
- FP01/R03: Missing **stitch_sheets** or calibration tools despite **assembled_plan** in starting_stock.
- FP01/R07: **resolve_door_positions** not executed, leading to missing **door_positions**.
- FP01/R13: **resolve_door_positions** not used, causing **door_positions** absence.
- FP01/R19: Missing **floor_slabs** and **door_positions** despite **assembled_plan**.

