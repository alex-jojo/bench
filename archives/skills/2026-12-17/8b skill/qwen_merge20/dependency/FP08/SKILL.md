

# **Complete Model Assembly Skill**  
**Application Procedure**  
1. **Construct Wall Network**:  
   - Execute `split_intersections` → `weld_endpoints` to form `wall_network`.  
   - Ensure `split_axes` and `wall_axes` are available from starting_stock.  

2. **Extrude Walls**:  
   - Run `build_wall_footprints` → `extrude_walls` to generate `wall_solids`.  
   - Required if `wall_solids` is not in starting_stock.  

3. **Trace Rooms**:  
   - Use `trace_rooms` to produce `room_boundaries`.  
   - Mandatory if `room_boundaries` are not pre-defined in starting_stock (e.g., `assembled_plan`).  

4. **Resolve Door Positions**:  
   - Apply `resolve_door_positions` after `wall_network` and `room_boundaries` are available.  
   - Output `door_positions` is required for `cut_openings`.  

5. **Cut Openings**:  
   - Execute `cut_openings` using `wall_solids` and `door_positions` to produce `walls_with_openings`.  
   - Required if door openings are part of the deliverable.  

6. **Build Floor Slabs**:  
   - Run `build_floor_slabs` after `room_boundaries` and `wall_solids` are confirmed.  
   - Mandatory for deliverables requiring "room floors" (e.g., `complete_model`).  

7. **Publish**:  
   - Use `publish` only if all outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `assembled_plan`, `metric_mosaic`) are present.  

---

### **Conditional Rules**  
- **Wall Network Dependency**:  
  - `weld_endpoints` must precede `build_wall_footprints` and `trace_rooms`.  
  - If `split_axes` is missing, skip `split_intersections` (but this invalidates `wall_network`).  

- **Extrusion Requirement**:  
  - `extrude_walls` is mandatory if `wall_solids` is not in starting_stock.  
  - If `wall_solids` exists, skip `extrude_walls` (as in R10).  

- **Door Positioning**:  
  - `resolve_door_positions` requires `wall_network` and `room_boundaries`.  
  - If `walls_with_openings` is pre-defined, skip `resolve_door_positions` (but this is untested).  

- **Floor Slab Construction**:  
  - `build_floor_slabs` must follow `trace_rooms` (to use `room_boundaries`) and `extrude_walls` (to align with `wall_solids`).  
  - If `room_boundaries` are derived from `assembled_plan`, skip `trace_rooms` (but this is untested).  

- **Publication Validation**:  
  - `publish` is invalid if any of `floor_slabs`, `walls_with_openings`, or `room_boundaries` are missing.  

---

### **Unresolved Cases**  
1. **Alternative Path for Openings**:  
   - If `walls_with_openings` is in starting_stock, can `resolve_door_positions` and `cut_openings` be skipped?  
   - **Uncertain**: Trajectory R04 and R17 confirm `cut_openings` is required for deliverables, but starting_stock exceptions may vary.  

2. **Room Boundaries Source**:  
   - Can `room_boundaries` be inferred from `metric_mosaic` or `assembled_plan` instead of `trace_rooms`?  
   - **Uncertain**: R12 and R10 suggest `trace_rooms` is required unless external data is provided.  

3. **Tool Redundancy**:  
   - Are `split_intersections` or `extract_wall_axes` always necessary for `wall_network`?  
   - **Uncertain**: R10 bypasses these steps if `wall_network` is already present.  

4. **Calibration Dependency**:  
   - Is `calibrate_east_sheet`/`calibrate_west_sheet` required if `assembled_plan` and `metric_mosaic` are in starting_stock?  
   - **Uncertain**: R10 and R13 confirm these tools are optional in this context.  

---

### **Evidence-Ruled Out**  
- **Extrusion for Openings**: `extrude_walls` is required for `cut_openings` (R09, R17).  
- **Floor Slabs as Prerequisite**: `build_floor_slabs` is mandatory for `complete_model` (R03, R15).  
- **Door Positions Dependency**: `resolve_door_positions` requires `walls_with_openings` (R11) or `wall_solids` (R07).  

---

### **Key Exceptions**  
- **Pre-Defined Outputs**: If `walls_with_openings` or `floor_slabs` are in starting_stock, skip their respective steps.  
- **Fragmented Plans**: If `assembled_plan` and `metric_mosaic` are present, bypass `stitch_sheets`/`calibrate_*` tools.  
- **Non-Residential Models**: If door openings are not required, omit `resolve_door_positions` and `cut_openings`.  

---  
**Note**: This skill is validated for FP08’s observed conditions. Variations in starting_stock or deliverable requirements may necessitate adjustments.