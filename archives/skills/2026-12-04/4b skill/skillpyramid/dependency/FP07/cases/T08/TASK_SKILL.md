# Sequential Assembly of Floor Slabs via Integrated Drawing Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room through coordinated drawing processing steps, leveraging spatial relationships and calibrated fragments.

## Possible Strategies
1. Align fragments using stitch_sheets to create a unified plan
2. Extract and refine wall axes through intersection splitting
3. Build wall networks and trace room boundaries
4. Use room definitions to create floor slabs

## Retrieved Lessons
- Stitch fragments first to create assembled_plan
- Extract wall axes before splitting intersections
- Weld endpoints to create continuous wall networks
- Trace rooms to define boundaries for slab generation
- Use calibrated metrics from east/west sheets

## Execution Checklist
1. Stitch the two drawing fragments using stitch_sheets
2. Extract wall axes from the assembled plan using extract_wall_axes
3. Split intersections to refine the axes using split_intersections
4. Weld endpoints to create a continuous wall network using weld_endpoints
5. Build wall footprints from the wall network and axes using build_wall_footprints
6. Trace rooms to define boundaries using trace_rooms
7. Build floor slabs using the room boundaries and wall footprints
8. Confirm floor_slabs is in confirmed inventory
9. Publish the final deliverable using publish

## Cautions
- Each processing tool may only be executed once
- Prerequisite operations (e.g., sheet calibration, axis extraction) must complete before initiating floor slab generation
- Maintain spatial consistency across all steps
- Do not repeat completed processing operations
- Verify all prerequisite outputs (assembled_plan, wall_network, room_boundaries, wall_footprints) are present before building floor slabs
- Use publish only when every artifact required for acceptance is confirmed