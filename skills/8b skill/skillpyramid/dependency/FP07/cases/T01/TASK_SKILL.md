# Complete Room Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct a complete architectural model with room floors and walls, including all scheduled door openings, by sequentially processing drawing fragments and ensuring all required outputs are available.

## Possible Strategies
1. **Sequential Processing**: Follow the validated sequence of operations to ensure dependencies are met:
   - Trace rooms to establish boundaries
   - Build floor slabs using room boundaries
   - Extrude walls to create full-height solids
   - Resolve door positions using wall network and axes
   - Cut openings in wall solids
   - Verify all required outputs before publication

2. **Dependency Management**: Ensure each step's output is available before proceeding to the next. Critical dependencies include:
   - `room_boundaries` for floor slab construction
   - `wall_solids` for opening cuts
   - `door_positions` for accurate openings

## Retrieved Lessons
- **Wall Extrusion and Openings (dependency-fp07-r09)**: `extrude_walls` must precede `cut_openings` to ensure wall solids exist before openings are cut.
- **Sequential Processing (dependency-fp07-r10)**: Trace rooms first to define boundaries, then build floor slabs. Resolve door positions before cutting openings.
- **Floor Slabs as Precondition (dependency-fp07-r02)**: `build_floor_slabs` is required before publication; missing floor slabs will invalidate the complete model.
- **Door Position Resolution (dependency-fp07-r03)**: Resolve door positions using wall network and axes, which requires splitting intersections and welding endpoints.

## Execution Checklist
1. **Trace Rooms**: Use `trace_rooms` to produce `room_boundaries` (required for floor slab construction).  
   - Input: `source_sheets` (from starting_stock)  
   - Output: `room_boundaries`  

2. **Build Floor Slabs**: Execute `build_floor_slabs` using `room_boundaries` from previous step.  
   - Input: `room_boundaries`  
   - Output: `floor_slabs`  

3. **Extrude Walls**: Run `extrude_walls` to generate `wall_solids` (required for openings).  
   - Input: `wall_footprints` (from starting_stock)  
   - Output: `wall_solids`  

4. **Resolve Door Positions**: Use `resolve_door_positions` with `wall_network` (requires `split_intersections` and `weld_endpoints`).  
   - Input: `split_axes` (from `split_intersections`) and `wall_network` (from `weld_endpoints`)  
   - Output: `door_positions`  

5. **Cut Openings**: Apply `cut_openings` to `wall_solids` using `door_positions`.  
   - Input: `wall_solids` and `door_positions`  
   - Output: `walls_with_openings`  

6. **Verify Inventory**: Use `inspect` to confirm `floor_slabs`, `walls_with_openings`, and `assembled_plan` (from starting_stock) are available.  

7. **Publish**: Execute `publish` only when all required outputs are confirmed in inventory.  

## Cautions
- **Order Sensitivity**: Repeating steps or processing with missing inputs (e.g., `wall_solids` before `extrude_walls`) will void the workflow.  
- **Resource Limits**: 12 work units are available; prioritize critical steps (`extrude_walls`, `cut_openings`) to avoid exceeding limits.  
- **Precondition Dependency**: Missing `floor_slabs` will prevent publication, so ensure `build_floor_slabs` is executed before finalizing.  
- **Calibration Note**: `calibrate_mosaic` and `stitch_sheets` are not required as `assembled_plan` is already in starting_stock.  

Current observations and environment feedback always override this skill.