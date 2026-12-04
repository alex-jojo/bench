# Room Floor Slab Generation  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate floor slabs for enclosed rooms using preprocessed wall networks and plan data.  

## Possible Strategies  
1. Derive room boundaries from wall network data via `trace_rooms`.  
2. Use `build_floor_slabs` with `room_boundaries` and `wall_network` as prerequisites.  
3. Verify output completeness before submission.  

## Retrieved Lessons  
- **dependency-fp10-r03**: Workflow for room floor slabs requires `split_intersections` → `weld_endpoints` → `trace_rooms` to generate `room_boundaries` and `wall_network` as prerequisites for `build_floor_slabs`.  
- **dependency-fp10-r11**: Confirmed that `weld_endpoints` and `trace_rooms` are mandatory for structuring walls and rooms when `wall_network` is not pre-present.  
- **dependency-fp10-r10**: `trace_rooms` must precede floor slab construction to define room boundaries, which are required for `build_floor_slabs`.  

## Execution Checklist  
1. **Inspect** current inventory to confirm availability of `wall_network` and `split_axes` (from starting_stock).  
2. If `room_boundaries` is missing, execute `trace_rooms` to derive room enclosures.  
3. Execute `build_floor_slabs` using `room_boundaries` and `wall_network` as inputs.  
4. Confirm `floor_slabs` is in confirmed inventory.  
5. Use `publish` only when `floor_slabs` matches `required_output`.  

## Cautions  
- Do not repeat `split_intersections` or `weld_endpoints` if `wall_network` is already in starting_stock.  
- Verify sufficient `work_units` (12 available) before executing `build_floor_slabs` (costs 1 work unit).  
- Ensure `room_boundaries` is generated before `build_floor_slabs`—skipping this step voids the candidate.  
- Confirm `floor_slabs` is the sole required output; avoid unnecessary steps like `cut_openings` or `extrude_walls`.  

Current observations and environment feedback always override this skill.