

# Floor-Plan Model Assembly Skill

**Application Procedure**  
1. **Calibrate and Assemble**:  
   - If `assembled_plan` is not in starting_stock:  
     - Calibrate both drawing fragments (`calibrate_west_sheet`, `calibrate_east_sheet`) to produce `west_metric` and `east_metric`.  
     - Stitch fragments using `stitch_sheets` to generate `assembled_plan`.  
   - If `assembled_plan` is already present, skip calibration steps.  

2. **Process Wall Geometry**:  
   - Extract wall axes (`extract_wall_axes`) to define structural lines.  
   - Split intersections (`split_intersections`) and weld endpoints (`weld_endpoints`) to form a `wall_network`.  

3. **Define Room Boundaries**:  
   - Use `trace_rooms` on `assembled_plan` and `wall_network` to generate `room_boundaries`.  

4. **Generate Floor Slabs**:  
   - Call `build_floor_slabs` using `room_boundaries` as input to produce `floor_slabs`.  

5. **Prepare Wall Openings**:  
   - Build wall footprints (`build_wall_footprints`) using `wall_network` to generate `wall_footprints`.  
   - Extrude walls (`extrude_walls`) to create `wall_solids`.  
   - Resolve door positions (`resolve_door_positions`) to locate openings in model coordinates, producing `door_positions`.  
   - Cut openings (`cut_openings`) using `wall_solids` and `door_positions` to generate `walls_with_openings`.  

6. **Finalize and Submit**:  
   - Use `inspect` to confirm all required outputs (`floor_slabs`, `walls_with_openings`) are in the inventory.  
   - Call `publish` only when both deliverables are confirmed.  

---

**Conditional Rules**  
- **Calibration Dependency**:  
  - If `assembled_plan` is missing from starting_stock, `calibrate_west_sheet` and `calibrate_east_sheet` **must** be executed before `stitch_sheets`.  
  - If `east_metric` or `west_metric` is already in starting_stock, skip corresponding calibration steps.  

- **Wall Network Prerequisites**:  
  - `weld_endpoints` requires `split_axes` (from `split_intersections`) as input.  
  - `trace_rooms` depends on both `assembled_plan` and `wall_network`.  

- **Door Position Dependency**:  
  - `resolve_door_positions` requires `wall_solids` (from `extrude_walls`) and `assembled_plan`.  
  - `cut_openings` must follow `resolve_door_positions` and depend on `wall_solids`.  

- **Submission Constraints**:  
  - `publish` is invalid unless both `floor_slabs` and `walls_with_openings` are confirmed.  
  - Repeating any processing step (e.g., re-running `extrude_walls`) voids the candidate.  

---

**Unresolved Cases**  
1. **Order Flexibility**:  
   - Is `split_intersections` strictly required, or can `weld_endpoints` process unsplit axes?  
   - Can `resolve_door_positions` precede `extrude_walls` if door positions are precomputed?  

2. **Alternative Paths**:  
   - Does `trace_rooms` require `split_intersections` and `weld_endpoints` (as in R20), or can it use `wall_axes` directly?  
   - Could `build_floor_slabs` bypass `room_boundaries` if `wall_footprints` or `wall_network` suffice?  

3. **Inventory Assumptions**:  
   - If `assembled_plan` is in starting_stock, is `stitch_sheets` still required?  
   - Can `extrude_walls` use `wall_network` directly, or is `build_wall_footprints` mandatory?  

4. **Resource Constraints**:  
   - If work units are zero, can `publish` be called without `floor_slabs` or `walls_with_openings`?  
   - Does `calibrate_mosaic` ever replace `stitch_sheets` for assembling plans?  

---

**Observations from Trajectories**  
- **Success Factors**:  
  - All successful deliveries (e.g., R10, R16) followed the sequence: calibration → wall processing → room boundaries → floor slabs → wall openings.  
  - `publish` failures (e.g., R02, R09) consistently stemmed from missing `floor_slabs` or `walls_with_openings`.  

- **Critical Failures**:  
  - Skipping `weld_endpoints` (R06) or `cut_openings` (R09) voided deliverables.  
  - Premature `resolve_door_positions` (R11) failed due to missing `wall_solids`.  

- **Inventory Edge Cases**:  
  - Starting_stock with `room_boundaries` and `wall_network` bypassed `trace_rooms` and `weld_endpoints` in R10.  
  - `assembled_plan` in starting_stock eliminated the need for `stitch_sheets` in R10.  

**Note**: This skill reflects the tested path in successful trajectories but preserves unresolved alternatives. Always verify inventory and dependencies before submission.