---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- **build_floor_slabs** must be called to produce **floor_slabs** (required for complete_model). This is mandatory as no other tool generates floor_slabs (confirmed in FP06/R03, R07, R15, R19).
- **weld_endpoints** must be executed before **extrude_walls** and **resolve_door_positions** to generate **wall_network** (confirmed in FP06/R14).
- **cut_openings** must be called after **extrude_walls** and **build_wall_footprints** to produce **walls_with_openings** (confirmed in FP06/R05, R11, R18).
- **resolve_door_positions** must be preceded by **wall_solids** (from **extrude_walls** or starting_stock) to generate **door_positions** (confirmed in FP06/R10, R16, R13).
- **stitch_sheets** is not required if **assembled_plan** is in starting_stock (confirmed in FP06/R11).
- **calibrate_east_sheet**, **calibrate_west_sheet**, and **calibrate_mosaic** are not required if their outputs are not needed for the deliverable (confirmed in FP06/R11).

## Acceptance Requirements
- **publish** can only be called when **floor_slabs**, **walls_with_openings**, **door_positions**, and **assembled_plan** are confirmed in available_outputs (confirmed in FP06/R03, R04, R06, R13, R15, R19).

## Terminal Acceptance
- The deliverable **complete_model** is accepted only when all required outputs are present in the confirmed inventory (confirmed in FP06/R10, R11, R16, R20).

## Key Observations
- FP06/R03: Missing **floor_slabs** caused publish failure.
- FP06/R04: Missing **walls_with_openings** caused publish failure.
- FP06/R06: Missing **door_positions** caused publish failure.
- FP06/R07: Missing **floor_slabs** caused publish failure.
- FP06/R08: Missing **walls_with_openings** caused publish failure.
- FP06/R13: Missing **door_positions** caused publish failure.
- FP06/R15: Missing **floor_slabs** caused publish failure.
- FP06/R19: Missing **floor_slabs** caused publish failure.

## Conflicts Resolved
- No conflicting traces found; all rules are supported by positive/negative traces (FP06/R01, R05, R10, R11, R16, R18, R20 confirm valid paths).