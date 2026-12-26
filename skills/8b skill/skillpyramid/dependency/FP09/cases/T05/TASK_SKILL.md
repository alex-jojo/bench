# Wall Openings Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct walls with scheduled openings using calibrated plan fragments, wall network data, and door position resolution.

## Possible Strategies
1. Calibrate wall network using split axes and assembled plan
2. Build wall footprints and extrude walls to create solids
3. Resolve door positions relative to the wall network
4. Cut openings in wall solids using resolved door positions

## Retrieved Lessons
- **Wall Network Calibration**: Use split_axes and assembled_plan to create wall_network (from wall-network-calibration-and-construction)
- **Extrusion Dependency**: Must extrude walls (extrude_walls) before cutting openings (cut_openings) (from dependency-fp09-r04)
- **Door Positioning**: Requires wall_network as input for resolve_door_positions (from dependency-fp09-r01)
- **Prerequisite Order**: Build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings (from dependency-fp09-r04)

## Execution Checklist
1. **Confirm Wall Network**: 
   - Use `inspect` to verify `split_axes` and `assembled_plan` are available
   - Execute `weld_endpoints` if wall_network not present

2. **Build Wall Footprints**: 
   - Execute `build_wall_footprints` to generate `wall_footprints`
   - Verify output is in inventory

3. **Extrude Walls**: 
   - Run `extrude_walls` using `wall_footprints` to produce `wall_solids`
   - Confirm `wall_solids` appears in inventory

4. **Resolve Door Positions**: 
   - Use `resolve_door_positions` with `wall_network` to determine openings
   - Ensure `door_positions` is generated

5. **Cut Openings**: 
   - Apply `cut_openings` with `wall_solids` and `door_positions`
   - Verify `walls_with_openings` is produced

6. **Finalize**: 
   - Use `publish` when all required outputs are confirmed in inventory
   - Check remaining resources and calls before submission

## Cautions
- Do not skip wall_network calibration - it's critical for door positioning
- Ensure wall_footprints are created before extrusion
- Verify all prerequisites are met before executing cut_openings
- Monitor work units - extrusion and cutting are resource-intensive
- If any step fails, restart from the last confirmed inventory state