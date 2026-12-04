# Model Assembly Coordination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Coordinate model construction for room floors and walls with scheduled door openings using calibrated fragments and assembled plans

## Possible Strategies
1. Assemble drawing fragments using stitch_sheets
2. Calibrate east/west metrics for alignment
3. Process wall axes through extraction, splitting, and welding
4. Construct wall network and floor slabs
5. Resolve door positions before cutting openings
6. Finalize with publish when all requirements are met

## Retrieved Lessons
- From model-assembly-coordination: Always verify inventory state before proceeding with interdependent operations
- From dependency-fp07-r16: Floor slabs and opening cuts should be final steps after all structural elements are complete
- From dependency-fp07-r14: Door position resolution must precede opening cuts to ensure accurate placement

## Execution Checklist
1. [Stitch sheets] Use stitch_sheets to combine source_sheets into assembled_plan
2. [Calibrate fragments] Run calibrate_east_sheet and calibrate_west_sheet to produce east_metric/west_metric
3. [Process walls] Execute extract_wall_axes → split_intersections → weld_endpoints to create wall_network
4. [Build structure] Use extrude_walls (requires wall_network) to generate wall_solids, then build_floor_slabs
5. [Position doors] Run resolve_door_positions to determine door_positions
6. [Cut openings] Apply cut_openings to wall_solids (requires door_positions) to produce walls_with_openings
7. [Finalize] When floor_slabs and walls_with_openings are present, use publish to complete work order

## Cautions
- Never repeat operations listed in episode_completed_operations
- Verify all inputs are available before executing processing steps
- With only 12 work units, avoid redundant inspections
- Door position resolution must happen before cut_openings
- Final publish requires both floor_slabs and walls_with_openings in inventory

Current observations and environment feedback always override this skill.