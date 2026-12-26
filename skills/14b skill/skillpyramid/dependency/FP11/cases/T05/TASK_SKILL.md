# Wall Model with Openings Assembly  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Assemble a structural model of walls with all scheduled openings cut, based on a pre-assembled plan and calibrated fragments.  

## Possible Strategies  
1. **Wall Network Assembly**: Use plan axes and split axes to build a connected wall network (if not already present).  
2. **Wall Extrusion**: Generate full-height wall solids from footprints.  
3. **Opening Integration**: Resolve door positions and cut openings in the wall solids.  
4. **Final Publication**: Confirm deliverable completeness and submit via `publish`.  

## Retrieved Lessons  
- **floor-plan-model-assembly-workflow**: Confirms that `cut_openings` requires `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`).  
- **dependency-fp11-r16**: Demonstrates the sequence `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` as a valid path for `walls_with_openings`.  
- **dependency-fp11-r10**: Indicates that calibration and fragment stitching are already completed in starting_stock, so they are not required here.  

## Execution Checklist  
1. **Verify Wall Footprints**:  
   - If `wall_footprints` is missing, run `build_wall_footprints` to generate them.  
2. **Generate Wall Solids**:  
   - Run `extrude_walls` using `wall_footprints` to produce `wall_solids`.  
3. **Resolve Door Positions**:  
   - Run `resolve_door_positions` on `wall_solids` to obtain `door_positions`.  
4. **Cut Scheduled Openings**:  
   - Run `cut_openings` with `wall_solids` and `door_positions` to produce `walls_with_openings`.  
5. **Confirm Deliverable**:  
   - Use `inspect` to ensure `walls_with_openings` is in confirmed inventory.  
6. **Publish**:  
   - Run `publish` only when `walls_with_openings` is confirmed.  

## Cautions  
- **Avoid Repeating Operations**: `build_wall_footprints`, `extrude_walls`, and `cut_openings` are single-use and must not be repeated.  
- **Dependency Order**: `resolve_door_positions` must precede `cut_openings`; skipping it voids the candidate.  
- **Inventory Checks**: Publication fails if `walls_with_openings` is not confirmed in inventory.  

Current observations and environment feedback always override this skill.