# Resolve Door Positions from Source Sheets  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Resolve door positions in model coordinates for floor-plan tasks requiring wall network preparation as a prerequisite.  

## Possible Strategies  
1. Stitch source sheets into an assembled plan.  
2. Calibrate the assembled plan for metric alignment.  
3. Extract and process wall axes into a connected wall network.  
4. Resolve door positions using the finalized wall network.  

## Retrieved Lessons  
- **wall-network-and-door-position-preparation**: Wall network preparation (via `extract_wall_axes`, `split_intersections`, `weld_endpoints`) is mandatory before resolving door positions.  
- **dependency-fp10-r13**: Direct resolution of `door_positions` requires completion of the wall network workflow.  
- **dependency-fp10-r17**: Door positions must be resolved after wall network preparation and before wall-opening operations.  

## Execution Checklist  
1. **Stitch source sheets**: Use `stitch_sheets` to create `assembled_plan` from `source_sheets` in starting_stock.  
2. **Calibrate assembled plan**: Use `calibrate_mosaic` to ensure metric alignment of `assembled_plan`.  
3. **Extract wall axes**: Use `extract_wall_axes` to generate `wall_axes`.  
4. **Split intersections**: Use `split_intersections` to refine `wall_axes` into `split_axes`.  
5. **Weld endpoints**: Use `weld_endpoints` to form `wall_network` from `split_axes`.  
6. **Resolve door positions**: Use `resolve_door_positions` to generate `door_positions` based on `wall_network`.  
7. **Verify inventory**: Confirm `door_positions` is present in confirmed inventory before submission.  

## Cautions  
- Ensure `assembled_plan` and `wall_axes` exist in starting_stock or are generated first.  
- Repeating steps like `stitch_sheets` or `calibrate_mosaic` voids the candidate.  
- Work units and remaining calls must be sufficient for all steps (max 12 work units, 14 calls).  
- If `assembled_plan` is already calibrated, skip `calibrate_mosaic` to conserve resources.  

Current observations and environment feedback always override this skill.