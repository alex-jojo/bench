# Complete Floor and Wall Model with Door Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model of rooms with floors, walls, and scheduled door openings using available drawing fragments and calibration tools.

## Possible Strategies
1. Calibrate east and west fragments to establish a common coordinate system
2. Stitch fragments to create a unified plan view
3. Extract and refine wall axes through intersection splitting
4. Extrude walls to create full-height solids
5. Resolve door positions in model coordinates
6. Build floor slabs and wall footprints
7. Trace room boundaries and finalize the model

## Retrieved Lessons
- Use stitch_sheets first to register fragments in a common frame
- Extract wall axes from the assembled plan
- Split intersections to refine axis connections
- Weld endpoints to create continuous wall networks
- Build wall footprints from the wall network
- Trace rooms to define boundaries
- Resolve door positions before finalizing slabs
- Calibrate the assembled plan for final output

## Execution Checklist
1. Calibrate east_sheet and west_sheet to create east_metric and west_metric
2. Stitch sheets using stitch_sheets to produce assembled_plan
3. Extract wall_axes from assembled_plan
4. Split intersections using split_intersections to create split_axes
5. Weld endpoints with weld_endpoints to form wall_network
6. Build wall_footprints from wall_network and wall_axes
7. Trace rooms to produce room_boundaries
8. Resolve door_positions in model coordinates
9. Build floor_slabs using room_boundaries and wall_footprints
10. Calibrate the assembled plan with calibrate_mosaic to produce metric_mosaic
11. Verify all required outputs (floor_slabs, wall_solids, door_positions, assembled_plan) are confirmed
12. Publish the complete_model using publish

## Cautions
- Avoid repeating completed operations (single-use processing)
- Check work_units and remaining_calls before each action
- Ensure spatial consistency between all steps
- Verify all prerequisite outputs are present before proceeding
- Do not attempt to re-run completed tools
- Use calibrate_mosaic only after all fragments are stitched
- Confirm door_positions are correctly aligned with wall_solids
- Publish only when all artifacts are in confirmed inventory