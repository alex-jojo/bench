

# Skill: FP12 Complete Model Assembly Workflow  
**Application Procedure**:  
1. **Initialize Inventory**: Confirm starting_stock includes `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, and `wall_axes`.  
2. **Construct Wall Footprints**: Execute `build_wall_footprints` to generate `wall_footprints` (required for `extrude_walls`).  
3. **Extrude Walls**: Use `extrude_walls` to produce `wall_solids` (structural walls).  
4. **Resolve Door Positions**: Call `resolve_door_positions` after `wall_solids` and `split_intersections` (from step 2) to determine `door_positions`.  
5. **Cut Openings**: Apply `cut_openings` using `wall_solids` (from step 3) and `door_positions` (from step 4) to create `walls_with_openings`.  
6. **Trace Rooms**: Run `trace_rooms` to identify `room_boundaries` (required for `build_floor_slabs`).  
7. **Build Floor Slabs**: Execute `build_floor_slabs` using `room_boundaries` (from step 6) to produce `floor_slabs`.  
8. **Publish**: Submit the final deliverable using `publish` only if all outputs (`assembled_plan`, `floor_slabs`, `walls_with_openings`, `room_boundaries`, `metric_mosaic`) are present.  

---

### **Conditional Rules**  
- **Wall Preparation**:  
  - `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` is mandatory for `walls_with_openings`.  
  - `split_intersections` (from step 2) ensures wall axes are split, enabling accurate door positioning.  
- **Floor Slab Dependency**:  
  - `trace_rooms` must precede `build_floor_slabs` to define room boundaries.  
  - `floor_slabs` is a prerequisite for `publish` (confirmed by R04 and R16).  
- **Door Positioning**:  
  - `resolve_door_positions` requires `wall_solids` (from `extrude_walls`) and `split_axes` (from starting_stock).  
  - `cut_openings` depends on both `wall_solids` and `door_positions` (R02, R05, R17).  
- **Publication**:  
  - `publish` succeeds only if `walls_with_openings`, `floor_slabs`, and `assembled_plan` are present (R04, R20).  

---

### **Unresolved Cases**  
1. **Alternative Wall Footprint Sources**:  
   - If `wall_network` (from starting_stock) replaces `build_wall_footprints`, `extrude_walls` might still be required. However, R06 rules out redundant calls to `build_wall_footprints` if `wall_network` exists.  
2. **Door Positioning Alternatives**:  
   - Could `resolve_door_positions` be bypassed if door placements are pre-defined? R11 and R14 confirm this step is required for `door_positions` in this instance.  
3. **Metric Calibration Necessity**:  
   - `calibrate_east_sheet`, `calibrate_west_sheet`, or `calibrate_mosaic` are not explicitly required for success in R03 and R15, but their absence does not invalidate the workflow.  

---

### **Evidence-Ruled Out**  
- **Missing Steps**:  
  - Omitting `cut_openings` (R02, R17) or `build_floor_slabs` (R08, R16) directly causes publication failure.  
  - Skipping `split_intersections` or `weld_endpoints` invalidates door positioning (R01, R07).  
- **Redundant Operations**:  
  - Repeating `trace_rooms` or `build_wall_footprints` voids the candidate (R06).  
  - Using `wall_network` directly for `extrude_walls` fails due to input mismatches (R06).  

---

### **Final Notes**  
This skill is instance-specific to FP12. Generalizations to other workflows (e.g., omitting `split_intersections` or using pre-existing `floor_slabs`) are not validated. Always verify inventory availability before executing each step.