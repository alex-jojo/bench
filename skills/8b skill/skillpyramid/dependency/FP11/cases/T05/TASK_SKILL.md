# Wall Openings Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Cut scheduled openings in walls using calibrated plan data and deliver the result.

## Possible Strategies
1. Ensure wall_solids exist by extruding wall footprints
2. Resolve door positions from scheduled openings
3. Cut openings in wall solids using resolved door positions
4. Publish the final deliverable when all artifacts are available

## Retrieved Lessons
- **dependency-fp11-r16**: Requires sequential extrusion (build_wall_footprints → extrude_walls) and cutting (resolve_door_positions → cut_openings)
- **dependency-fp11-r18**: Wall solids (wall_solids) are prerequisite for door positioning and opening cuts
- **dependency-fp11-r19**: Publication requires both floor slabs and walls_with_openings, but this task focuses only on the latter

## Execution Checklist
1. **Check Inventory**: Use `inspect` to confirm `wall_solids` exists
   - If missing: 
     - Call `build_wall_footprints` (produces wall_footprints)
     - Call `extrude_walls` (requires wall_footprints, produces wall_solids)
2. **Resolve Door Positions**: 
   - Call `resolve_door_positions` (requires wall_solids, produces door_positions)
3. **Cut Openings**: 
   - Call `cut_openings` (requires wall_solids and door_positions, produces walls_with_openings)
4. **Publish**: 
   - Call `publish` only when `walls_with_openings` is confirmed in inventory

## Cautions
- Ensure wall_solids exist before resolving door positions
- Verify door_positions align with wall_solids geometry
- Monitor work unit consumption (4 units for core steps)
- Do not repeat completed processing operations
- Confirm all required outputs are present before submission