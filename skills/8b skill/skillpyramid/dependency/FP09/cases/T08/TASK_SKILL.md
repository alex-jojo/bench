# Deliver Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `floor_slabs` for all enclosed rooms by sequentially constructing a wall network, resolving door positions, tracing room boundaries, and fabricating slabs using calibrated data.

## Possible Strategies
1. Assemble source sheets into a cohesive plan using `stitch_sheets`.
2. Calibrate fragmented drawings with `calibrate_east_sheet`, `calibrate_west_sheet`, and `calibrate_mosaic`.
3. Extract and split wall axes for network construction: `extract_wall_axes` → `split_intersections` → `weld_endpoints`.
4. Resolve door positions in model coordinates with `resolve_door_positions`.
5. Trace enclosed room boundaries using `trace_rooms`.
6. Fabricate floor slabs with `build_floor_slabs` using validated wall network and room boundaries.

## Retrieved Lessons
- **Wall Network Prerequisites**: `wall_network` requires `split_axes` (from `split_intersections`) and `weld_endpoints` (from `weld_endpoints`).
- **Door Positioning**: `resolve_door_positions` must occur before `cut_openings` (indirectly validated via workflow dependencies).
- **Room Boundaries**: `trace_rooms` depends on a fully formed `wall_network` (confirmed by multiple retrieved skills).
- **Floor Slab Construction**: `build_floor_slabs` requires both `wall_network` and `room_boundaries` (explicitly stated in `dependency-fp09-r20`).

## Execution Checklist
1. **Assemble Plan**:  
   - Check for `source_sheets` in starting_stock.  
   - Execute `stitch_sheets` to produce `assembled_plan`.  

2. **Calibrate Fragments**:  
   - Validate `east_metric` and `west_metric` via `calibrate_east_sheet` and `calibrate_west_sheet`.  
   - Use `calibrate_mosaic` to align the `assembled_plan` into `metric_mosaic`.  

3. **Extract Wall Axes**:  
   - Run `extract_wall_axes` on `metric_mosaic` to generate `wall_axes`.  

4. **Split Intersections**:  
   - Apply `split_intersections` to `wall_axes` for `split_axes`.  

5. **Weld Endpoints**:  
   - Execute `weld_endpoints` on `split_axes` to form `wall_network`.  

6. **Resolve Door Positions**:  
   - Use `resolve_door_positions` with `wall_network` to produce `door_positions`.  

7. **Trace Rooms**:  
   - Run `trace_rooms` on `wall_network` to generate `room_boundaries`.  

8. **Build Floor Slabs**:  
   - Confirm `wall_network` and `room_boundaries` are available.  
   - Execute `build_floor_slabs` to create `floor_slabs`.  

9. **Publish**:  
   - Verify `floor_slabs` is in inventory.  
   - Use `publish` to finalize the deliverable.  

## Cautions
- **Sequential Dependencies**: Missing any intermediate output (e.g., `wall_network`) will void the workflow.  
- **Resource Limits**: Ensure sufficient work units (12 available) for critical steps like `build_floor_slabs`.  
- **No Repeats**: Avoid reusing completed operations (e.g., `stitch_sheets` cannot be rerun).  
- **Calibration First**: All fragment calibration steps (`calibrate_east_sheet`, `calibrate_west_sheet`, `calibrate_mosaic`) must precede wall network construction.  

Current observations and environment feedback always override this skill.