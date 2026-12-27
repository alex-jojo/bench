# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To generate and confirm the "door_positions" output by sequentially processing calibrated drawing fragments, wall axes, and room boundaries.

## Possible Strategies
1. Calibrate east and west fragments to establish a common coordinate system.
2. Stitch calibrated fragments into an assembled plan.
3. Extract wall axes and split intersections to define wall networks.
4. Trace room boundaries and resolve door openings in model coordinates.
5. Publish the final output once all prerequisites are met.

## Retrieved Lessons
- **dependency-fp11-r12**: Door positions are derived from a chain of calibration, axis processing, and opening resolution steps. `resolve_door_positions` must follow `trace_rooms`, `split_intersections`, and `weld_endpoints`.
- **dependency-fp11-r03**: The workflow requires `extract_wall_axes`, `split_intersections`, and `trace_rooms` to compute door positions in model coordinates.
- **dependency-fp11-r02**: Floor slabs and walls are foundational for model completeness, but this task focuses on door positions, which depend on wall networks and room boundaries.

## Execution Checklist
1. **Calibrate East and West Sheets**  
   - Use `calibrate_east_sheet` to produce `east_metric`.  
   - Use `calibrate_west_sheet` to produce `west_metric`.  

2. **Stitch Fragments into Assembled Plan**  
   - Use `stitch_sheets` to combine `east_metric` and `west_metric` into `assembled_plan`.  

3. **Extract Wall Axes and Split Intersections**  
   - Use `extract_wall_axes` to produce `wall_axes`.  
   - Use `split_intersections` to produce `split_axes`.  

4. **Weld Endpoints and Trace Rooms**  
   - Use `weld_endpoints` to produce `wall_network`.  
   - Use `trace_rooms` to produce `room_boundaries`.  

5. **Resolve Door Positions**  
   - Use `resolve_door_positions` to produce `door_positions`.  

6. **Publish Final Output**  
   - Use `publish` to confirm `door_positions` is in the inventory.  

## Cautions
- Ensure all calibration steps (`calibrate_east_sheet`, `calibrate_west_sheet`) are completed before stitching.  
- Avoid repeating already executed processing steps (e.g., `weld_endpoints` or `split_intersections`).  
- Verify that `wall_network` and `room_boundaries` are available before resolving door positions.  
- Use `publish` only when `door_positions` is confirmed in the inventory.  

Current observations and environment feedback always override this skill.