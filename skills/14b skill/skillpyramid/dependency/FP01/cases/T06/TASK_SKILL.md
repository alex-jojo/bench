# Door Position Resolution Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate door positions in model coordinates (`door_positions`) by assembling drawing fragments and resolving positions based on structured plan data.  

## Possible Strategies  
1. Stitch source sheets into a unified plan to establish spatial context.  
2. Process wall axes and form a connected wall network for accurate door positioning.  
3. Resolve door positions using the structured plan data.  
4. Submit via `publish` only when `door_positions` is confirmed in inventory.  

## Retrieved Lessons  
- **dependency-fp01-r16**: Resolving door positions requires a complete plan foundation (`assembled_plan`, `split_axes`, `wall_network`).  
- **dependency-fp01-r13**: Wall network formation via plan preparation is critical for coordinate resolution.  
- **dependency-fp01-r08**: Calibrated fragments (`east_metric`, `west_metric`) are prerequisites for plan assembly.  

## Execution Checklist  
1. **Stitch source sheets**: Use `stitch_sheets` to combine `source_sheets` into `assembled_plan`.  
2. **Extract wall axes**: Run `extract_wall_axes` to produce `wall_axes`.  
3. **Split axes**: Apply `split_intersections` to generate `split_axes`.  
4. **Form wall network**: Execute `weld_endpoints` to create `wall_network`.  
5. **Resolve door positions**: Use `resolve_door_positions` (requires `wall_network` and `assembled_plan`) to produce `door_positions`.  
6. **Verify inventory**: Confirm `door_positions` is in `available_outputs`.  
7. **Publish deliverable**: Use `publish` only when `door_positions` is confirmed.  

## Cautions  
- Avoid redundant calibration steps since `east_metric` and `west_metric` are already in starting_stock.  
- Ensure `stitch_sheets` completes successfully before proceeding; failure here voids the workflow.  
- `resolve_door_positions` depends on `wall_network` and `assembled_plan`; skip unnecessary steps like `trace_rooms` if not required.  
- If `door_positions` is missing after `resolve_door_positions`, inspect `wall_network` integrity.  

Current observations and environment feedback always override this skill.