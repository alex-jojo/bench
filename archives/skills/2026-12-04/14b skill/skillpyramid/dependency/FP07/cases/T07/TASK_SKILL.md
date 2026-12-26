# Wall Opening Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Model-assembly-delivery: Deliver walls_with_openings by executing required processing steps in dependency order.

## Possible Strategies
1. Verify starting_stock contains necessary components (source_sheets, west_metric)
2. Generate missing components through calibration and sheet stitching
3. Process wall axes and endpoints to form wall network
4. Build wall footprints and extrude walls
5. Resolve door positions and cut openings
6. Confirm deliverable in inventory before publication

## Retrieved Lessons
- From dependency-fp07-r04: Extrude walls before cutting openings (extrude_walls must precede cut_openings)
- From model-assembly-coordination: Verify inventory dependencies before processing (check available_outputs for required intermediates)
- From dependency-fp07-r17: Ensure metric calibration and sheet registration if required (stitch_sheets requires both east_metric and west_metric)

## Execution Checklist
1. [Check] Confirm starting_stock contains source_sheets and west_metric
2. [If missing] Calibrate east fragment using calibrate_east_sheet to produce east_metric
3. [If missing] Stitch sheets using stitch_sheets (requires both east_metric and west_metric) to produce assembled_plan
4. [If missing] Extract wall axes using extract_wall_axes
5. [If missing] Split intersections using split_intersections to produce split_axes
6. [If missing] Weld endpoints using weld_endpoints to produce wall_network
7. [If missing] Build wall footprints using build_wall_footprints
8. [If missing] Extrude walls using extrude_walls to produce wall_solids
9. [If missing] Resolve door positions using resolve_door_positions to produce door_positions
10. [Execute] Cut openings using cut_openings (requires wall_solids and door_positions)
11. [Verify] Confirm walls_with_openings is in available_outputs
12. [Finalize] Use publish tool only when walls_with_openings is confirmed

## Cautions
- Do not repeat completed operations (check episode_completed_operations)
- Ensure both east_metric and west_metric are present before stitching sheets
- Verify door_positions input exists before executing cut_openings
- Publication requires explicit verification of walls_with_openings in inventory
- Processing order must follow dependencies: calibration → sheet stitching → axes processing → wall network → wall generation → door positioning → opening cut

Current observations and environment feedback always override this skill.