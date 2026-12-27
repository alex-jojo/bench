# Deliver Room Floor Slabs

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using the assembled plan and required processing steps.

## Possible Strategies
1. **Assemble the Plan**: Use the existing `assembled_plan` from starting stock.  
2. **Extract Wall Axes**: Extract wall axes across the plan (`extract_wall_axes`).  
3. **Split Intersections**: Process axes at crossings to refine wall geometry (`split_intersections`).  
4. **Weld Endpoints**: Join coincident endpoints into a coherent wall network (`weld_endpoints`).  
5. **Trace Rooms**: Identify enclosed rooms and their boundaries (`trace_rooms`).  
6. **Build Floor Slabs**: Generate floor slabs based on room boundaries (`build_floor_slabs`).  
7. **Publish**: Confirm `floor_slabs` is in the inventory before final submission.  

## Retrieved Lessons
- **trace_rooms**: Critical for defining room boundaries required for floor slabs.  
- **build_floor_slabs**: Sole tool producing `floor_slabs`; depends on `wall_network` and `room_boundaries`.  
- **split_intersections** and **weld_endpoints**: Ensure wall geometry is refined before tracing rooms.  
- **assembled_plan**: Already available in starting stock, eliminating the need for reassembly.  

## Execution Checklist
1. **Confirm Assembled Plan**: Verify `assembled_plan` is in the inventory (starting stock).  
2. **Extract Wall Axes**: Run `extract_wall_axes` to generate `wall_axes`.  
3. **Split Intersections**: Execute `split_intersections` to produce `split_axes`.  
4. **Weld Endpoints**: Use `weld_endpoints` to create `wall_network`.  
5. **Trace Rooms**: Run `trace_rooms` to generate `room_boundaries`.  
6. **Build Floor Slabs**: Execute `build_floor_slabs` using `room_boundaries`.  
7. **Publish**: Use `publish` only when `floor_slabs` is confirmed in the inventory.  

## Cautions
- **Missing Dependencies**: If `wall_network` or `room_boundaries` are missing, `build_floor_slabs` cannot proceed.  
- **Resource Constraints**: Each step consumes 1 work unit; ensure sufficient units (12 available).  
- **Single-Use Rules**: Repeating completed steps voids the candidate.  
- **Order Sensitivity**: Steps must follow `extract_wall_axes → split_intersections → weld_endpoints → trace_rooms` to ensure geometric accuracy.  

Current observations and environment feedback always override this skill.