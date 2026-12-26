# Resolve Door Positions for Model Coordinates  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Resolve door positions in model coordinates (`door_positions`) as a deliverable for floor-plan modeling tasks.  

## Possible Strategies  
1. **Assemble drawing fragments** using `stitch_sheets` to create an `assembled_plan`.  
2. **Extract wall axes** (`extract_wall_axes`) from the assembled plan.  
3. **Split intersections** (`split_intersections`) to resolve axis crossings.  
4. **Weld endpoints** (`weld_endpoints`) to form a continuous `wall_network`.  
5. **Resolve door positions** (`resolve_door_positions`) using the `wall_network` as input.  
6. **Publish** once `door_positions` is confirmed in the inventory.  

## Retrieved Lessons  
- **dependency-fp03-r15**: `resolve_door_positions` must be executed after generating a valid `wall_network` or `wall_footprints` to ensure `door_positions` is available for publication.  
- **dependency-fp03-r11**: `stitch_sheets` is required to assemble `assembled_plan` from `east_metric` and `west_metric` in starting_stock before extracting wall axes.  
- **dependency-fp03-r14**: `wall_network` must be confirmed via `weld_endpoints` before resolving door positions.  

## Execution Checklist  
1. **Stitch drawing fragments**: Use `stitch_sheets` to combine `east_metric` and `west_metric` into `assembled_plan` (if not already in starting_stock).  
2. **Extract wall axes**: Run `extract_wall_axes` on `assembled_plan` to generate `wall_axes`.  
3. **Split intersections**: Execute `split_intersections` to produce `split_axes`.  
4. **Weld endpoints**: Use `weld_endpoints` to create `wall_network` from `split_axes`.  
5. **Resolve door positions**: Call `resolve_door_positions` using `wall_network` to generate `door_positions`.  
6. **Publish**: Use `publish` only when `door_positions` is confirmed in `available_outputs`.  

## Cautions  
- **Avoid redundant calibration**: `east_metric` and `west_metric` are already in starting_stock; do not re-run `calibrate_east_sheet` or `calibrate_west_sheet`.  
- **Ensure wall_network completeness**: `resolve_door_positions` depends on a valid `wall_network`; incomplete geometry may produce invalid positions.  
- **Verify inventory**: Confirm `door_positions` is present before publication to avoid rejection.  

Current observations and environment feedback always override this skill.