# Resolve Door Positions for Model Coordinates  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Resolve door positions in model coordinates for a floor-plan deliverable, leveraging an assembled plan and calibrated metrics.  

## Possible Strategies  
1. Confirm `assembled_plan` and `metric_mosaic` are available in starting_stock.  
2. Generate a connected wall network via axis extraction, intersection splitting, and endpoint welding.  
3. Execute `resolve_door_positions` to produce `door_positions` using the finalized wall network.  
4. Verify `door_positions` is present in the confirmed inventory before submission.  

## Retrieved Lessons  
- **wall-network-and-door-position-preparation**: Wall network preparation is prerequisite for accurate door position resolution.  
- **dependency-fp10-r13**: Coordinate resolution requires calibrated metric outputs (`metric_mosaic`).  
- **dependency-fp10-r17**: Door positions depend on complete wall network topology (`wall_network`).  

## Execution Checklist  
1. **Inspect inventory** to confirm `assembled_plan` and `metric_mosaic` are available (from starting_stock).  
2. **Extract wall axes** (`extract_wall_axes`) from `assembled_plan` to define structural boundaries.  
3. **Split axes at intersections** (`split_intersections`) to refine geometry.  
4. **Weld endpoints into a wall network** (`weld_endpoints`) to form continuous walls.  
5. **Resolve door positions** (`resolve_door_positions`) using the finalized `wall_network`.  
6. **Verify** `door_positions` is in confirmed inventory.  
7. **Publish** only when `door_positions` is confirmed.  

## Cautions  
- Avoid recalibrating `metric_mosaic` unless coordinate discrepancies are detected.  
- Do not re-execute `resolve_door_positions` if `door_positions` already exists in inventory.  
- Ensure `wall_network` is fully prepared before resolving door positions.  
- Repeating prior steps (e.g., `extract_wall_axes`) voids the candidate.  

Current observations and environment feedback always override this skill.