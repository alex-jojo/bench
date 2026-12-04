# Room Floor Slab Generation  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate floor slabs (`floor_slabs`) for enclosed rooms from fragmented source sheets by tracing room boundaries and reusing structural base preparation workflows.  

## Possible Strategies  
1. **Structural Base Preparation**: Use `stitch_sheets` to assemble the plan from source sheets, then extract and process wall axes.  
2. **Room Boundary Detection**: Use `trace_rooms` on the processed wall network to identify enclosed rooms.  
3. **Floor Slab Construction**: Execute `build_floor_slabs` using validated room boundaries.  
4. **Final Submission**: Confirm `floor_slabs` in inventory before using `publish` to complete the work order.  

## Retrieved Lessons  
- **dependency-fp09-r06**: Room boundaries (`room_boundaries`) are required before `build_floor_slabs`.  
- **dependency-fp09-r20**: Workflow sequence: `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs`.  
- **dependency-fp09-r03**: `publish` must occur only after `floor_slabs` is confirmed in inventory.  

## Execution Checklist  
1. **Assemble Plan**: Use `stitch_sheets` to combine source sheets into `assembled_plan` (if not already in starting_stock).  
2. **Extract Wall Axes**: Run `extract_wall_axes` on `assembled_plan` to produce `wall_axes`.  
3. **Process Axes**: Use `split_intersections` to refine `wall_axes` into `split_axes`.  
4. **Build Wall Network**: Execute `weld_endpoints` to join wall segments into `wall_network`.  
5. **Trace Rooms**: Run `trace_rooms` on `wall_network` to generate `room_boundaries`.  
6. **Construct Floor Slabs**: Use `build_floor_slabs` with `room_boundaries` to produce `floor_slabs`.  
7. **Verify Inventory**: Confirm `floor_slabs` is present in `available_outputs`.  
8. **Submit Deliverable**: Use `publish` to export the result and end the work order.  

## Cautions  
- Repeating operations like `stitch_sheets` or `extract_wall_axes` will void the candidate.  
- Ensure `room_boundaries` are validated before invoking `build_floor_slabs`.  
- `publish` is invalid without confirmed `floor_slabs` in inventory.  
- Work unit constraints may limit complex operations; prioritize efficient sequencing.  

Current observations and environment feedback always override this skill.