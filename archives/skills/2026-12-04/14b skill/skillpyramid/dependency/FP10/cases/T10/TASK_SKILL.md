# Door Position Modeling Skill  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Model-coordinate-extraction task to deliver `door_positions` from source_sheets by assembling, calibrating, and processing wall data.  

## Possible Strategies  
1. Assemble source_sheets into a unified plan using `stitch_sheets`.  
2. Calibrate east/west fragments for coordinate alignment with `calibrate_east_sheet` and `calibrate_west_sheet`.  
3. Extract and process wall axes (`extract_wall_axes`, `split_intersections`, `weld_endpoints`) to define room boundaries.  
4. Resolve door positions using `resolve_door_positions` after wall network completion.  

## Retrieved Lessons  
- **dependency-fp10-r17**: `cut_openings` is required for complete models, but this task focuses on `door_positions` output. Ensure `resolve_door_positions` is executed after wall geometry is finalized.  
- **wall-component-assembly-sequence**: Wall axes processing (`split_intersections`, `weld_endpoints`) must precede door positioning to ensure accurate model coordinates.  

## Execution Checklist  
1. **Assemble Plan**: Use `stitch_sheets` to combine source_sheets into `assembled_plan`.  
2. **Calibrate Fragments**: Execute `calibrate_east_sheet` and `calibrate_west_sheet` to produce `east_metric` and `west_metric`.  
3. **Extract Wall Axes**: Run `extract_wall_axes` on `assembled_plan` to generate `wall_axes`.  
4. **Process Axes**: Apply `split_intersections` to `wall_axes` for crossing/junction handling, producing `split_axes`.  
5. **Weld Endpoints**: Use `weld_endpoints` on `split_axes` to create `wall_network`.  
6. **Resolve Door Positions**: Call `resolve_door_positions` to generate `door_positions`.  
7. **Publish**: Confirm `door_positions` is in inventory, then use `publish` to submit.  

## Cautions  
- Avoid repeating operations like `stitch_sheets` or `calibrate_east_sheet` if already completed.  
- Inventory checks are critical: `resolve_door_positions` requires `wall_network` (from `weld_endpoints`).  
- Do not skip `split_intersections` or `weld_endpoints`—they are prerequisites for valid wall geometry.  

Current observations and environment feedback always override this skill.