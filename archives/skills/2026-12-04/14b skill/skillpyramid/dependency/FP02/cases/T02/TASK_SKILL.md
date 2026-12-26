# Resolve Door Positions Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Deliver `door_positions` for a floor plan by resolving scheduled openings in model coordinates using pre-assembled wall networks and split axes data.  

## Possible Strategies  
Leverage the `wall_network` and `split_axes` from starting_stock to execute `resolve_door_positions` directly, avoiding redundant wall fabrication steps. Prioritize calibration and axis processing completion before position resolution.  

## Retrieved Lessons  
- **dependency-fp02-r01**: Confirms `resolve_door_positions` must follow wall-network construction and precedes wall-opening fabrication.  
- **dependency-fp02-r07**: Validates that `door_positions` resolution requires `wall_network` availability and integrates with shared sequences.  
- **dependency-fp02-r17**: Emphasizes prerequisite checks for `assembled_plan` and `metric_mosaic` to ensure coordinate consistency.  

## Execution Checklist  
1. **Verify prerequisites**: Confirm `wall_network` and `split_axes` are in confirmed inventory (from starting_stock).  
2. **Execute door position resolution**: Use `resolve_door_positions` to generate `door_positions` in model coordinates.  
3. **Confirm output availability**: Ensure `door_positions` is present in inventory before submission.  
4. **Publish deliverable**: Use `publish` tool once `door_positions` is confirmed.  

## Cautions  
- Do not attempt `resolve_door_positions` if `wall_network` or `split_axes` are incomplete.  
- Avoid reusing prior `wall_solids` or `walls_with_openings` (single-use constraint).  
- Ensure `metric_mosaic` is validated to prevent coordinate misalignment.  

Current observations and environment feedback always override this skill.