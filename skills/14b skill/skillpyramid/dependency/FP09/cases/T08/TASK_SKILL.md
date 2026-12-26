# Room Floor Slab Delivery Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Construction-delivery task to generate `floor_slabs` for enclosed rooms from fragmented source sheets.  

## Possible Strategies  
1. Stitch fragmented source sheets into a unified plan.  
2. Extract and process wall axes to form a connected wall network.  
3. Identify room boundaries using the wall network.  
4. Generate floor slabs based on room boundaries.  
5. Confirm all required artifacts are present before final submission.  

## Retrieved Lessons  
- **Room boundary dependency**: `build_floor_slabs` requires `room_boundaries` as input (proven by trajectory R13 failure when this step was skipped).  
- **Assembled plan first**: Use `stitch_sheets` to unify fragmented source sheets into `assembled_plan` (dependency-fp09-r11).  
- **Wall network sequence**: `extract_wall_axes` → `split_intersections` → `weld_endpoints` ensures structural geometry is properly processed (dependency-fp09-r20).  

## Execution Checklist  
1. **Stitch source sheets**: Use `stitch_sheets` to create `assembled_plan` if not already in starting_stock.  
2. **Extract wall axes**: Run `extract_wall_axes` to generate `wall_axes`.  
3. **Split intersections**: Execute `split_intersections` to produce `split_axes`.  
4. **Form wall network**: Apply `weld_endpoints` to create `wall_network`.  
5. **Trace room boundaries**: Use `trace_rooms` to generate `room_boundaries`.  
6. **Build floor slabs**: Invoke `build_floor_slabs` using `room_boundaries` as input.  
7. **Verify inventory**: Ensure `floor_slabs` is present in confirmed inventory.  
8. **Publish deliverable**: Use `publish` only when all required outputs are confirmed.  

## Cautions  
- Repeating completed operations (e.g., `stitch_sheets` if `assembled_plan` already exists) voids the work order.  
- `build_floor_slabs` must be explicitly called; it does not auto-generate from `room_boundaries` (trajectory R13 failure).  
- Confirm `assembled_plan` and `room_boundaries` are fully resolved before slab construction.  
- If `starting_stock` includes pre-calibrated `assembled_plan`, skip `stitch_sheets` and `calibrate_*` steps.  

Current observations and environment feedback always override this skill.