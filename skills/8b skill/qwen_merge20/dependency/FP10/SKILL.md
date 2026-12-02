

# Floor-Plan Completion Skill: Complete Model Assembly

## Application Procedure
1. **Initialize Inventory**: Confirm starting_stock includes `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, `wall_axes`, and `wall_network`.  
2. **Build Wall Footprints**: Execute `build_wall_footprints` **after** `weld_endpoints` (from `split_intersections` and `weld_endpoints`) to generate `wall_footprints`.  
3. **Extrude Walls**: Use `extrude_walls` on `wall_footprints` to produce `wall_solids`.  
4. **Resolve Door Positions**: If `door_positions` are absent, execute `resolve_door_positions` **after** `split_intersections` and `weld_endpoints` to generate them.  
5. **Cut Openings**: Apply `cut_openings` using `wall_solids` and `door_positions` (from starting stock or resolved) to create `walls_with_openings`.  
6. **Build Floor Slabs**: Execute `build_floor_slabs` **after** `trace_rooms` (to identify `room_boundaries`), `split_intersections`, and `weld_endpoints`.  
7. **Publish**: Use `publish` only when `floor_slabs`, `walls_with_openings`, `room_boundaries`, and `assembled_plan` are confirmed in inventory.  

---

## Conditional Rules
### **Required Dependencies**
- **`build_wall_footprints`**: Requires `wall_network` (from `split_intersections` and `weld_endpoints`).  
- **`extrude_walls`**: Depends on `wall_footprints` (from `build_wall_footprints`).  
- **`cut_openings`**: Needs `wall_solids` (from `extrude_walls`) and `door_positions` (from starting stock or resolved via `resolve_door_positions`).  
- **`build_floor_slabs`**: Requires `room_boundaries` (from `trace_rooms`) and `wall_network`.  
- **`publish`**: Mandatory only if `floor_slabs`, `walls_with_openings`, `room_boundaries`, and `assembled_plan` are all present.  

### **Precedence and Exceptions**
- **Calibration**: If `assembled_plan` and `metric_mosaic` are present, skip `calibrate_east_sheet`/`calibrate_west_sheet`.  
- **Door Position Resolution**: If `door_positions` are in starting stock, skip `resolve_door_positions`.  
- **Wall Network**: `weld_endpoints` must precede `build_wall_footprints` and `trace_rooms`.  
- **Floor Slabs**: `build_floor_slabs` must occur **after** `trace_rooms` and **before** `publish`.  

### **Failure Scenarios**
- **Missing Prerequisites**: Omitting `cut_openings` or `build_floor_slabs` voids the candidate (e.g., R02, R04, R06).  
- **Invalid Order**: Reversing `extrude_walls` and `cut_openings` (R16) or skipping `trace_rooms` (R13) leads to rejection.  

---

## Unresolved Cases
1. **Alternative Paths**:  
   - Could `build_floor_slabs` be executed before `build_wall_footprints`? Evidence does not confirm this.  
   - Is `calibrate_mosaic` required if `assembled_plan` is present? Uncertain (R01 vs. R04).  
2. **Tool Redundancy**:  
   - Are `split_intersections` and `weld_endpoints` necessary for `build_wall_footprints`? Trajectory R08’s failure suggests they are critical.  
   - Can `walls_with_openings` be generated without `cut_openings`? No (R05, R17).  
3. **Edge Cases**:  
   - If `floor_slabs` are pre-existing, does `build_floor_slabs` become redundant? Untested.  
   - Could `metric_mosaic` or `assembled_plan` implicitly encode floor/wall geometry? R04 and R06 suggest no.  

---

## Supported Cases
- **Valid for**: Work orders requiring `complete_model` with `floor_slabs`, `walls_with_openings`, and `room_boundaries`.  
- **Confirmed by**: Trajectories R02 (R05), R04 (R06), R09 (R10), R12 (R14), and R20.  
- **Excluded**: Cases where `assembled_plan` is absent or deliverables exclude floor/wall components (e.g., `walls_with_openings` only).  

--- 

## Notes
- **Single-Use Tools**: `cut_openings`, `build_floor_slabs`, and `publish` are single-use. Repeating them voids the candidate.  
- **Inventory Management**: Always verify `available_outputs` before executing tools.  
- **Submission**: `publish` is the final action and must wait for all required outputs to be confirmed.  

This skill synthesizes dependencies and precedence from all sources, ensuring alignment with observed success and failure patterns in the instance.