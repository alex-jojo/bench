# Wall Model with Openings Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct a wall model with all scheduled openings cut, using calibrated geometry and sequential processing.

## Possible Strategies
1. Construct wall network from axes and junctions
2. Build wall footprints from network
3. Extrude walls to full height
4. Resolve door positions
5. Cut openings in wall solids
6. Export final model

## Retrieved Lessons
- **floor-plan-model-assembly-composition**: Sequential execution of wall network creation, extrusion, and door positioning is critical for model integrity
- **dependency-fp06-r14**: Wall network construction from axes must precede footprint operations
- **wall-axis-network-construction**: Connected wall topology requires axis extraction, intersection splitting, and endpoint welding

## Execution Checklist
1. Confirm `wall_network` is present:
   - If missing, execute `weld_endpoints` (requires `split_axes` and `wall_axes`)
2. Construct wall footprints using `build_wall_footprints`
3. Generate full-height walls with `extrude_walls`
4. Locate door positions using `resolve_door_positions`
5. Cut openings in wall solids with `cut_openings`
6. Verify `walls_with_openings` is in inventory
7. Execute `publish` when all required artifacts are confirmed

## Cautions
- Single-use processing: No step may be repeated once completed
- Wall network must be constructed before footprint operations
- Door positioning must precede opening cuts
- `publish` is blocked until `walls_with_openings` is confirmed
- Ensure `metric_mosaic` is available for axis calibration
- Avoid reprocessing completed steps

Current observations and environment feedback always override this skill.