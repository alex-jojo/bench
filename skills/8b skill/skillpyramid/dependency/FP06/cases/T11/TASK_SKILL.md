# Floor Slab Preparation for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for all enclosed rooms by first identifying room boundaries from the assembled plan and then constructing slabs using those boundaries.

## Possible Strategies
1. Reuse the wall-preparation-sequence to establish wall network and footprints.
2. Trace rooms to identify boundaries from the wall network.
3. Build floor slabs using the room boundaries as input.
4. Publish the final deliverable once floor slabs are confirmed.

## Retrieved Lessons
- **dependency-fp06-r10**: Reuse wall-preparation-sequence to obtain walls_with_openings and wall_network, which are prerequisites for room boundary tracing.
- **dependency-fp06-r19**: Ensure room boundaries exist before building floor slabs to meet publication requirements.
- **dependency-fp06-r03**: Execute build_floor_slabs after completing foundational wall preparation steps.

## Execution Checklist
1. **Check Inventory**: Confirm `assembled_plan` is available (starting_stock).  
2. **Reuse Wall Preparation**:  
   - Execute `wall-preparation-sequence` (via `extract_wall_axes`, `split_intersections`, `extrude_walls`, `cut_openings`).  
   - Verify outputs: `wall_network`, `wall_footprints`, `walls_with_openings`.  
3. **Trace Rooms**:  
   - Run `trace_rooms` to generate `room_boundaries` from wall footprints.  
4. **Build Floor Slabs**:  
   - Execute `build_floor_slabs` using `room_boundaries` as input.  
   - Confirm `floor_slabs` appears in `available_outputs`.  
5. **Publish**:  
   - Use `publish` to finalize deliverable only if `floor_slabs` is confirmed.  

## Cautions
- Requires `assembled_plan` and `metric_mosaic` (implied by starting_stock).  
- Cannot repeat wall preparation steps after completion.  
- Ensure `room_boundaries` are present before `build_floor_slabs`.  
- Work units must suffice for all steps (12 units available).  
- Submission via `publish` is final and irreversible.  

Current observations and environment feedback always override this skill.