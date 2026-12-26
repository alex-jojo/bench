# Door Position Modeling Strategy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate model coordinates for scheduled door openings from source drawing fragments with minimal processing calls.

## Possible Strategies
1. Calibrate and stitch source drawing fragments
2. Extract and process wall axes
3. Construct wall network
4. Resolve door positions in model coordinates

## Retrieved Lessons
- From *floor-plan-model-assembly-workflow*: The sequence of calibration, stitching, axis extraction, and wall network construction is critical for accurate door position resolution.
- From *dependency-fp11-r17*: Door position resolution depends on wall solids generated through extrusion and requires sequential processing.
- From *dependency-fp11-r05*: Wall footprint construction and extrusion are prerequisites for resolving door positions in model coordinates.

## Execution Checklist
1. **Calibration & Stitching**  
   - If `east_metric` or `west_metric` not in inventory, run `calibrate_east_sheet` and `calibrate_west_sheet`  
   - Run `stitch_sheets` to create `assembled_plan`  
   - Run `calibrate_mosaic` to produce `metric_mosaic`  

2. **Wall Axis Processing**  
   - Run `extract_wall_axes` to produce `wall_axes`  
   - Run `split_intersections` to create `split_axes`  
   - Run `weld_endpoints` to form `wall_network`  

3. **Wall Network Construction**  
   - Run `trace_rooms` to identify `room_boundaries`  
   - Run `build_wall_footprints` to generate `wall_footprints`  
   - Run `extrude_walls` to produce `wall_solids`  

4. **Door Position Resolution**  
   - Run `resolve_door_positions` to generate `door_positions`  
   - Confirm `door_positions` is in inventory  
   - Run `publish` to complete the work order  

## Cautions
- Avoid repeating operations already in starting_stock (e.g., pre-assembled plans or calibrated fragments)  
- Ensure `wall_solids` is confirmed before calling `resolve_door_positions`  
- Publication fails if `door_positions` is not in inventory  
- Environment feedback may reveal redundant steps (e.g., pre-existing `wall_network`)  

Current observations and environment feedback always override this skill.