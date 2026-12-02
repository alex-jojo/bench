

# Floor-Plan Model Construction Skill (FP09)  
**Application Procedure**:  
1. **Calibrate Fragments**:  
   - If `east_metric` is present but `west_metric` is missing, execute `calibrate_west_sheet` to produce `west_metric`.  
   - Use `stitch_sheets` to generate `assembled_plan` only after both `east_metric` and `west_metric` are available.  

2. **Wall Network Construction**:  
   - Execute `extract_wall_axes` → `split_intersections` → `weld_endpoints` to create `wall_network`.  
   - Ensure `wall_network` is present before resolving door positions (`resolve_door_positions`).  

3. **Room Boundaries and Floor Slabs**:  
   - Use `trace_rooms` to generate `room_boundaries`, which is a prerequisite for `build_floor_slabs`.  
   - Execute `build_floor_slabs` only after `room_boundaries` and `wall_network` are confirmed in the inventory.  

4. **Wall Openings Workflow**:  
   - If `walls_with_openings` is required:  
     - Build wall footprints (`build_wall_footprints`) → extrude walls (`extrude_walls`) to produce `wall_solids`.  
     - Resolve door positions (`resolve_door_positions`) using `wall_network` or `split_axes`.  
     - Cut openings (`cut_openings`) with `wall_solids` and `door_positions` as inputs.  

5. **Submission**:  
   - Use `publish` only when all deliverables (`floor_slabs`, `walls_with_openings`, etc.) are confirmed in the inventory.  

---

### **Conditional Rules**  
- **Calibration Dependency**:  
  - If `assembled_plan` is already present, skip `stitch_sheets` and `calibrate_east_sheet`/`calibrate_west_sheet` unless fragments are unaligned.  
  - If `east_metric` and `west_metric` are both present, skip calibration steps.  

- **Wall Openings Precedence**:  
  - `extrude_walls` must precede `cut_openings`. If `wall_solids` are missing, `build_wall_footprints` is required.  
  - `resolve_door_positions` requires `wall_network` or `split_axes` (not `assembled_plan` or `source_sheets`).  

- **Floor Slab Prerequisites**:  
  - `build_floor_slabs` depends on `room_boundaries` (from `trace_rooms`) and `wall_network` (from `weld_endpoints`).  
  - If `room_boundaries` are pre-existing, skip `trace_rooms`.  

- **Submission Validation**:  
  - `publish` fails if any deliverable (e.g., `floor_slabs`, `walls_with_openings`) is missing.  
  - Reuse pre-existing outputs like `split_axes`, `wall_axes`, or `door_positions` if available.  

---

### **Unresolved Cases**  
1. **Alternative Calibration Paths**:  
   - If `calibrate_mosaic` produces `metric_mosaic` instead of individual fragment calibrations, its role in wall alignment is untested.  

2. **Wall Openings Without Footprints**:  
   - Could `extrude_walls` bypass `build_wall_footprints` if wall solids are pre-generated? This is unconfirmed.  

3. **Door Position Redundancy**:  
   - If `door_positions` are pre-existing (e.g., from external data), `resolve_door_positions` may be skipped.  

4. **Room Boundaries Without Tracing**:  
   - Could `room_boundaries` be inferred from `wall_network` or `assembled_plan` without `trace_rooms`? This is untested.  

5. **Missing Intermediate Outputs**:  
   - If `wall_axes` or `split_axes` are absent, `resolve_door_positions` or `weld_endpoints` may fail, though this was not tested in FP09.  

---

### **Resolved Conflicts**  
- **Extrusion vs. Footprints**:  
  - `extrude_walls` is required for `walls_with_openings`, overriding the possibility of bypassing `build_wall_footprints`.  

- **Door Position Dependency**:  
  - `resolve_door_positions` must use `wall_network` or `split_axes`, not `assembled_plan` or `source_sheets`.  

- **Floor Slab Order**:  
  - `build_floor_slabs` must follow `trace_rooms` and `weld_endpoints` to ensure alignment with room boundaries and wall networks.  

---

### **Citations**  
- **R01, R02, R03, R04, R05, R09, R16**: Validate the sequence of calibrating fragments, building wall networks, tracing rooms, and constructing floor slabs.  
- **R05, R08, R14, R17, R18, R19**: Confirm that `extrude_walls` and `cut_openings` must precede `walls_with_openings`.  
- **R07, R12, R15**: Emphasize the necessity of `resolve_door_positions` and `wall_network` for door placement.  

**Note**: This skill is instance-specific to FP09. Alternative workflows may exist under different starting inventories or constraints.