

# Floor-Plan Completion Skill (FP12)  
**Application Procedure**:  
1. **Assemble Plan**: Use `stitch_sheets` to create `assembled_plan` from starting stock.  
2. **Calibrate Mosaic**: Apply `calibrate_mosaic` to produce `metric_mosaic` (required for spatial alignment).  
3. **Extract Wall Axes**: Use `extract_wall_axes` to generate `wall_axes` (precedes wall network creation).  
4. **Split Intersections**: Apply `split_intersections` to produce `split_axes` (required for welding).  
5. **Weld Endpoints**: Use `weld_endpoints` to create `wall_network` (critical for room tracing).  
6. **Trace Rooms**: Execute `trace_rooms` to generate `room_boundaries` (prerequisite for floor slabs).  
7. **Build Floor Slabs**: Use `build_floor_slabs` to produce `floor_slabs` (requires `room_boundaries`).  
8. **Build Wall Footprints**: Apply `build_wall_footprints` to generate `wall_footprints` (required for extrusion).  
9. **Extrude Walls**: Use `extrude_walls` to create `wall_solids` (foundation for openings).  
10. **Resolve Door Positions**: Apply `resolve_door_positions` to produce `door_positions` (required for openings).  
11. **Cut Openings**: Execute `cut_openings` to generate `walls_with_openings` (requires `wall_solids` and `door_positions`).  
12. **Publish**: Use `publish` only when all deliverables (`floor_slabs`, `walls_with_openings`, `metric_mosaic`, `assembled_plan`) are confirmed in inventory.  

---

### **Conditional Rules**  
- **Rule 1**: `trace_rooms` must precede `build_floor_slabs` (validated in R03, R08, R15).  
- **Rule 2**: `extrude_walls` must precede `cut_openings` (validated in R05, R09, R19).  
- **Rule 3**: `resolve_door_positions` must precede `cut_openings` (validated in R02, R05, R18).  
- **Rule 4**: `build_floor_slabs` must precede `publish` (validated in R04, R16).  
- **Rule 5**: `cut_openings` requires both `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`).  
- **Rule 6**: `publish` is only valid if `floor_slabs`, `walls_with_openings`, `metric_mosaic`, and `assembled_plan` are present.  

---

### **Preserved Alternatives**  
- **Alternative 1**: If `room_boundaries` are already present (e.g., from external data), skip `trace_rooms` (untested but possible).  
- **Alternative 2**: If `wall_solids` are pre-existing, skip `extrude_walls` (untested but possible).  
- **Alternative 3**: If `door_positions` are already available, skip `resolve_door_positions` (untested but possible).  

---

### **Unresolved Cases**  
- **Case 1**: Could `walls_with_openings` be generated without `resolve_door_positions` (e.g., via direct geometric rules)? **Evidence rules this out** in R02, R05, R18.  
- **Case 2**: Is `metric_mosaic` strictly required for `publish`? **Unresolved**—R17 shows publication failure despite `metric_mosaic` being in starting stock.  
- **Case 3**: Can `build_wall_footprints` be skipped if `wall_network` is present? **Unresolved**—R06 shows `build_wall_footprints` invalidates the candidate, but R13 validates its use.  
- **Case 4**: Does `split_axes` (from starting stock) impact the workflow? **Unresolved**—R10 shows it is unused in the final deliverable.  

---

### **Conflicts & Uncertainties**  
- **Conflict**: `split_intersections` vs. `stitch_sheets`—both are in starting stock but not used in R10. **Uncertain** which is required.  
- **Conflict**: `build_wall_footprints` vs. `extrude_walls`—R06 invalidates `build_wall_footprints`, but R13 validates its use. **Depends on context**.  
- **Conflict**: `trace_rooms` vs. `room_boundaries`—R03 validates `trace_rooms` as required, but R15 suggests `room_boundaries` might be sufficient. **Uncertain**.  

---

### **Final Notes**  
- **Critical Dependencies**: `metric_mosaic`, `assembled_plan`, `wall_network`, `room_boundaries`, and `floor_slabs` are foundational.  
- **Failure Implications**: Missing any of these (e.g., `floor_slabs` in R04) directly causes publication rejection.  
- **Tool Specificity**: No alternative tools (e.g., `calibrate_east_sheet`) are valid for `walls_with_openings`.  

**Citations**: Trajectories R02–R20 validate these rules, with unresolved cases highlighted as exceptions.