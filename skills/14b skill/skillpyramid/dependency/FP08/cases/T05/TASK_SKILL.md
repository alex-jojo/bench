# Wall Model with Openings Assembly  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate a wall model with all scheduled openings cut (`walls_with_openings`) using pre-assembled plan data and metric calibration.  

## Possible Strategies  
1. Reuse wall network and room boundary generation to establish structural foundations.  
2. Extrude walls to full height if `wall_solids` is not in starting_stock.  
3. Resolve door positions in model coordinates before cutting openings.  
4. Cut openings in wall solids using calibrated metrics.  
5. Submit only when `walls_with_openings` is confirmed in inventory.  

## Retrieved Lessons  
- **dependency-fp08-r05**: Confirms `resolve_door_positions` must precede `cut_openings` to align openings with model coordinates.  
- **dependency-fp08-r14**: Emphasizes wall network generation as a prerequisite for door positioning and opening operations.  
- **dependency-fp08-r03**: Highlights `extrude_walls` as required to generate `wall_solids` before cutting openings.  

## Execution Checklist  
1. **Reuse wall network generation**: Execute [reuse skill: wall-network-and-room-boundary-generation] to ensure `wall_network` and `room_boundaries` are available.  
2. **Confirm wall_solids**:  
   - If `wall_solids` is not in inventory, run `extrude_walls` (requires `wall_footprints` or `wall_network`).  
   - If `wall_footprints` is missing, consider `build_wall_footprints` as an alternative input.  
3. **Resolve door positions**: Execute `resolve_door_positions` to generate `door_positions` (required for `cut_openings`).  
4. **Cut wall openings**: Execute `cut_openings` on `wall_solids` with `door_positions` to produce `walls_with_openings`.  
5. **Verify inventory**: Ensure `walls_with_openings` is in confirmed inventory before using `publish`.  

## Cautions  
- **Wall solids dependency**: `cut_openings` requires `wall_solids` (generated via `extrude_walls` or starting_stock). Skip `extrude_walls` only if `wall_solids` is already confirmed.  
- **Ordering constraints**: `resolve_door_positions` must precede `cut_openings`; violating this voids the candidate.  
- **Work unit limits**: Monitor remaining work units (12 allocated) to avoid exhausting resources during extrusion or cutting.  
- **Inventory checks**: Use `inspect` to verify intermediate outputs (e.g., `wall_network`, `door_positions`) before proceeding.  

Current observations and environment feedback always override this skill.