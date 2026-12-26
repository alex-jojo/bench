# Resolve Door Positions from Wall Network  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Resolve door positions in model coordinates when wall network and split axes are already available in starting_stock, minimizing processing calls.  

## Possible Strategies  
Leverage pre-existing `wall_network` and `split_axes` from starting_stock to directly resolve door positions via `resolve_door_positions`, avoiding redundant preprocessing.  

## Retrieved Lessons  
- **wall-network-and-door-position-preparation**: Confirms dependency between wall network preparation and door position resolution.  
- **dependency-fp10-r17**: Validates integration of wall openings with prepared network and door positions.  
- **dependency-fp10-r10**: Emphasizes coordinate-based door position requirements and sequence validation.  

## Execution Checklist  
1. **Confirm prerequisites**: Verify `wall_network` and `split_axes` are in starting_stock (already confirmed per initial observation).  
2. **Execute resolve_door_positions**: Use the `resolve_door_positions` tool to generate `door_positions` (requires no additional inputs beyond starting_stock).  
3. **Verify output**: Ensure `door_positions` is in confirmed inventory.  
4. **Publish**: Use the `publish` tool only when `door_positions` is confirmed.  

## Cautions  
- Ensure `wall_network` is fully validated before resolution (e.g., no missing endpoints or intersections).  
- Confirm `split_axes` alignment with `wall_network` to avoid misplacement of door positions.  
- Do not repeat `resolve_door_positions` (single-use operation).  

Current observations and environment feedback always override this skill.