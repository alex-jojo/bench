# Complete Floor and Wall Model with Door Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model of rooms with floors, walls, and all scheduled door openings using available drawing fragments and calibration tools.

## Possible Strategies
1. Calibrate east and west fragments to create a unified coordinate system
2. Assemble plan fragments using stitching
3. Extract and process wall data for accurate modeling
4. Resolve door positions and create openings in walls
5. Finalize model components with floor and wall constructions

## Retrieved Lessons
- **build-floor-slabs-sequence**: Provides workflow for sequential processing of floor slabs through coordinated drawing steps
- **calibrate_mosaic**: Used to create a unified coordinate system for the assembled plan
- **resolve_door_positions**: Essential for locating door openings in model coordinates

## Execution Checklist
1. **Calibrate west fragment** (calibrate_west_sheet) to create west_metric
2. **Stitch sheets** (stitch_sheets) to create assembled_plan
3. **Extract wall axes** (extract_wall_axes) from assembled_plan
4. **Split intersections** (split_intersections) to refine wall axes
5. **Weld endpoints** (weld_endpoints) to create continuous wall network
6. **Resolve door positions** (resolve_door_positions) to get door_positions
7. **Extrude walls** (extrude_walls) to create wall_solids
8. **Cut openings** (cut_openings) to create walls_with_openings
9. **Build wall footprints** (build_wall_footprints) from wall_network and axes
10. **Trace rooms** (trace_rooms) to define room boundaries
11. **Build floor slabs** (build_floor_slabs) using room_boundaries and wall_footprints
12. **Verify all required outputs** (floor_slabs, wall_solids, door_positions) are confirmed
13. **Publish** (publish) the complete_model when all artifacts are confirmed

## Cautions
- Avoid repeating completed operations (e.g., don't re-run calibrate_west_sheet if west_metric is already confirmed)
- Track work units carefully (total 12 available)
- Verify all required outputs before publishing
- Ensure spatial consistency between all processing steps
- If any required output is missing, re-order operations to complete missing components
- Do not attempt to skip steps that are critical for door opening placement