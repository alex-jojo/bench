

# Floor-Plan Completion Skill  
**Application Procedure**:  
1. **Assemble Plan**: Use `stitch_sheets` to generate `assembled_plan`.  
2. **Extract Wall Axes**: Run `extract_wall_axes` to produce `wall_axes`.  
3. **Split Intersections**: Apply `split_intersections` to create `split_axes`.  
4. **Weld Endpoints**: Execute `weld_endpoints` to form `wall_network`.  
5. **Build Wall Footprints**: Use `build_wall_footprints` with `wall_network` to generate `wall_footprints`.  
6. **Extrude Walls**: Run `extrude_walls` to produce `wall_solids`.  
7. **Resolve Door Positions**: Call `resolve_door_positions` using `assembled_plan` and `wall_solids` to generate `door_positions`.  
8. **Cut Openings**: Apply `cut_openings` with `door_positions` and `wall_solids` to create `walls_with_openings`.  
9. **Trace Rooms**: Use `trace_rooms` with `wall_network` and `walls_with_openings` to derive `room_boundaries`.  
10. **Build Floor Slabs**: Execute `build_floor_slabs` using `room_boundaries` and `wall_solids` to generate `floor_slabs`.  
11. **Publish**: Submit the deliverable using `publish` only if all required outputs (`walls_with_openings`, `floor_slabs`, `room_boundaries`, etc.) are in the inventory.  

---

### **Conditional Rules**  
- **Assembled Plan Dependency**:  
  - `resolve_door_positions` requires `assembled_plan` (from `stitch_sheets`) and `wall_solids` (from `extrude_walls`).  
  - If `assembled_plan` is missing, skip `resolve_door_positions` (but this may invalidate deliverables).  

- **Wall Network Prerequisites**:  
  - `build_wall_footprints` depends on `wall_network` (from `weld_endpoints`).  
  - `trace_rooms` requires `wall_network` and `walls_with_openings`.  

- **Floor Slabs Final Step**:  
  - `build_floor_slabs` must precede `publish` and depends on `room_boundaries` (from `trace_rooms`) and `wall_solids`.  
  - If `floor_slabs` is missing, `publish` fails (confirmed in R03, R15, R17).  

- **Cutting Openings Order**:  
  - `cut_openings` requires `resolve_door_positions` (step 7) and `extrude_walls` (step 6).  
  - Skipping `extrude_walls` blocks `cut_openings` (R04, R09).  

- **Room Boundaries Dependency**:  
  - `trace_rooms` must follow `walls_with_openings` (from `cut_openings`) and `wall_network`.  

---

### **Unresolved Cases**  
1. **Alternative Sequencing**:  
   - Could `trace_rooms` precede `cut_openings`? Evidence does not confirm or deny this (R08, R10).  
   - Could `floor_slabs` be generated without `trace_rooms`? Trajectory R15 rules this out.  

2. **Tool Redundancy**:  
   - Is `split_intersections` or `calibrate_*` optional? Trajectories bypass these but do not validate their necessity (R02, R14).  

3. **Missing Inputs**:  
   - If `room_boundaries` is absent, `build_floor_slabs` fails. However, this is untested (R12).  

4. **Calibration Role**:  
   - Does `calibrate_mosaic` or `calibrate_east_sheet` affect outcomes? Trajectories skip these but do not confirm their impact (R02, R14).  

---

### **Conflict Resolution**  
- **Conflict**: `resolve_door_positions` vs. `cut_openings` order.  
  - **Resolution**: `resolve_door_positions` must precede `cut_openings` (R05, R11).  
- **Conflict**: `build_floor_slabs` vs. missing `room_boundaries`.  
  - **Resolution**: `build_floor_slabs` requires `room_boundaries`; omitting `trace_rooms` invalidates the step (R12, R15).  

---

### **Key Constraints**  
- **Single-Use Processing**: Repeating steps or using missing inputs voids the workflow.  
- **Inventory Validation**: Always check `available_outputs` before executing tools.  
- **Submission Condition**: `publish` is only valid if all deliverable outputs are present.  

This skill synthesizes dependencies from R01–R20, prioritizing validated sequences while noting unresolved ambiguities.