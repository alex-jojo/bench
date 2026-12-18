# Complete Floor-Wall Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with room floors, walls, and scheduled door openings by executing prerequisite steps in a defined order.

## Possible Strategies
1. Calibrate both drawing fragments (east/west) and assemble the plan
2. Extract and process wall structures to create full-height solids
3. Resolve door positions using wall networks and room boundaries
4. Cut openings in wall solids based on resolved door positions
5. Construct floor slabs aligned with room boundaries
6. Validate all components before final publication

## Retrieved Lessons
- **Sequential Processing**: Must execute steps in strict order (calibrate → assemble → extrude → trace → build → resolve → cut)
- **Floor Slab Dependency**: `build_floor_slabs` requires `room_boundaries` from `trace_rooms`
- **Door Positioning**: `resolve_door_positions` depends on both `wall_network` and `room_boundaries`
- **Calibration Requirements**: `stitch_sheets` requires calibrated fragments (`east_metric`, `west_metric`)

## Execution Checklist
1. **Calibrate Fragments**  
   - Check if `west_metric` is available (starting stock only has `east_metric`)  
   - If missing: `calibrate_west_sheet` → produces `west_metric`  
   - `stitch_sheets` → produces `assembled_plan`  

2. **Process Wall Structures**  
   - `extract_wall_axes` → produces `wall_axes`  
   - `split_intersections` → produces `split_axes`  
   - `weld_endpoints` → produces `wall_network`  
   - `extrude_walls` → produces `wall_solids`  

3. **Define Room Boundaries**  
   - `trace_rooms` → produces `room_boundaries`  
   - `build_floor_slabs` → produces `floor_slabs`  

4. **Resolve Door Openings**  
   - `resolve_door_positions` → produces `door_positions`  
   - `cut_openings` → produces `walls_with_openings`  

5. **Final Validation**  
   - Confirm `floor_slabs`, `walls_with_openings`, and `assembled_plan` are in inventory  
   - Use `inspect` to verify all required outputs are present  
   - `publish` → exports `complete_model`  

## Cautions
- Starting stock lacks `west_metric`; calibration is required before assembly  
- Limited work units (12) and calls (14) demand optimized sequencing  
- Must avoid repeating completed operations (e.g., recalibrating already processed fragments)  
- `resolve_door_positions` requires both `wall_network` and `room_boundaries`  
- Floor slabs must be built before publication per trajectory R02 failure analysis