# Door Position Resolution Dependency

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates by establishing the required architectural dependencies and processing sequence

## Possible Strategies
1. Assemble source sheets into a common coordinate system using stitching and calibration
2. Extract and resolve wall axes/network to establish spatial relationships
3. Generate wall solids with accurate geometry
4. Locate scheduled openings in model coordinates using wall network and room boundaries

## Retrieved Lessons
- **Wall Network Dependency**: `resolve_door_positions` requires a complete wall network (`wall_network`) produced by `split_intersections` and `weld_endpoints`
- **Geometry Foundation**: Wall solids (`wall_solids`) must be extruded from wall footprints before door positioning
- **Room Boundaries**: Room boundaries (`room_boundaries`) from `trace_rooms` provide spatial context for door placement
- **Coordinate Alignment**: Sheet calibration (`calibrate_east_sheet`, `calibrate_west_sheet`) ensures consistent metric systems

## Execution Checklist
1. Confirm `assembled_plan` exists (from `stitch_sheets`)  
2. Verify `wall_network` is available (from `split_intersections`/`weld_endpoints`)  
3. Ensure `wall_solids` are generated (from `extrude_walls`)  
4. Validate `room_boundaries` are defined (from `trace_rooms`)  
5. Execute `resolve_door_positions` when all prerequisites are met  
6. Publish `door_positions` only after successful resolution  

## Cautions
- Missing wall network voids door position resolution  
- Incomplete geometry (e.g., unextruded walls) creates invalid coordinates  
- Coordinate system mismatches between sheets cause positioning errors  
- Skipping calibration steps results in inconsistent metrics  
- Always inspect inventory before critical operations  

Current observations and environment feedback always override this skill.