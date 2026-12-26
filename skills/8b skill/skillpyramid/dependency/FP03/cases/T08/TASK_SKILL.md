# Floor Slab Construction Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver floor slabs for every enclosed room by sequentially calibrating fragments, forming a wall network, tracing room boundaries, and constructing slabs.

## Possible Strategies
1. Calibrate east and west fragments to create an assembled plan
2. Extract wall axes and form a unified wall network
3. Trace enclosed rooms to define boundaries
4. Construct floor slabs based on room boundaries
5. Validate outputs before final publication

## Retrieved Lessons
- **dependency-fp03-r10**: `build_floor_slabs` must execute after wall network formation and before submission
- **complete-architectural-model-assembly**: Requires sequential integration of room tracing and slab building
- **dependency-fp03-r01**: Calibration of fragments and wall network construction are prerequisites for room tracing

## Execution Checklist
1. **Calibrate Fragments**  
   - Check for `source_sheets` in inventory  
   - Execute `calibrate_east_sheet` and `calibrate_west_sheet`  
   - Use `stitch_sheets` to create `assembled_plan`  

2. **Form Wall Network**  
   - Run `extract_wall_axes` to produce `wall_axes`  
   - Execute `split_intersections` for `split_axes`  
   - Use `weld_endpoints` to create `wall_network`  

3. **Trace Room Boundaries**  
   - Run `trace_rooms` to generate `room_boundaries`  
   - Verify `room_boundaries` is in available_outputs  

4. **Construct Floor Slabs**  
   - Execute `build_floor_slabs` using `room_boundaries`  
   - Confirm `floor_slabs` appears in available_outputs  

5. **Final Validation**  
   - Use `inspect` to verify all required outputs are present  
   - Execute `publish` only when `floor_slabs` is confirmed  

## Cautions
- Cannot omit calibration steps (east/west sheets) or wall network formation  
- Missing `room_boundaries` will invalidate the entire sequence  
- Repeating steps like `build_floor_slabs` after completion voids the candidate  
- Ensure all prior steps succeed before executing `publish`  

Current observations and environment feedback always override this skill.