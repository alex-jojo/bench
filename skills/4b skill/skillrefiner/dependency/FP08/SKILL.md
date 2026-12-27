---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- If assembled_plan and metric_mosaic are in starting_stock, skip calibrate_east_sheet and calibrate_west_sheet.
- trace_rooms must precede resolve_door_positions, which requires split_intersections and weld_endpoints.
- extrude_walls must precede cut_openings, which requires wall_solids.
- cut_openings is mandatory to produce walls_with_openings.
- build_floor_slabs is required to generate floor_slabs.
- resolve_door_positions is mandatory to produce door_positions.
- publish only when all required outputs (floor_slabs, door_positions, walls_with_openings) are confirmed in available_outputs.

## Prerequisites
- split_intersections and weld_endpoints are required for resolve_door_positions.
- extrude_walls is required for cut_openings.
- trace_rooms is required for resolve_door_positions.
- build_floor_slabs is required for floor_slabs.

## Acceptance Requirements
- All required outputs (floor_slabs, door_positions, walls_with_openings) must be present in confirmed inventory.
- No irreversible failures in processing steps.

## Key Observations
- FP08/R02, R16, R13: Assembled_plan and metric_mosaic in starting_stock allow skipping calibrate_east_sheet and calibrate_west_sheet.
- FP08/R04, R06, R17: Missing cut_openings leads to rejection of walls_with_openings.
- FP08/R07, R11: Missing resolve_door_positions results in missing door_positions.
- FP08/R08, R15: Missing build_floor_slabs leads to rejection of floor_slabs.
- FP08/R03, R09: Missing calibration steps (e.g., stitch_sheets) may require additional processing.

## Terminal Acceptance
- Publish only when all artifacts (floor_slabs, door_positions, walls_with_openings) are confirmed in available_outputs.