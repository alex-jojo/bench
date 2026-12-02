

### Reusable Skill for FP02 Instance

**Rule: Required Deliverable Dependency Chain**  
To succeed, **always generate all artifacts explicitly required by the deliverable** before publishing. The required outputs depend on the work order target:  

1. **Door Positions (`door_positions`)**  
   - Required: `resolve_door_positions`  
   - Prerequisites:  
     - `split_intersections` → `weld_endpoints` → `wall_network`  
     - `calibrate_mosaic` (if `assembled_plan` needs calibration)  
   - **Example**: R01 (success) used `calibrate_mosaic`, `split_intersections`, `weld_endpoints`, then `resolve_door_positions`.  
   - **Failure Case**: R07 (failed) skipped `resolve_door_positions` and published prematurely.  

2. **Room Floors (`floor_slabs`)**  
   - Required: `build_floor_slabs`  
   - Prerequisites:  
     - `trace_rooms` → `room_boundaries`  
     - `weld_endpoints` → `wall_network`  
   - **Example**: R05 (success) used `weld_endpoints`, `trace_rooms`, then `build_floor_slabs`.  
   - **Failure Case**: R03 (failed) published without `room_boundaries` or `floor_slabs`.  

3. **Walls with Openings (`walls_with_openings`)**  
   - Required: `cut_openings`  
   - Prerequisites:  
     - `build_wall_footprints` → `extrude_walls` → `wall_solids`  
     - `resolve_door_positions` → `door_positions`  
   - **Example**: R06 (success) used `build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, then `cut_openings`.  
   - **Failure Case**: R02 (failed) published without `walls_with_openings`.  

4. **Complete Model (`complete_model`)**  
   - Required: `floor_slabs` **and** `walls_with_openings`  
   - Prerequisites:  
     - All steps for `floor_slabs` and `walls_with_openings`  
   - **Example**: R09 (success) completed both `floor_slabs` and `walls_with_openings` before publishing.  
   - **Failure Case**: R08 (failed) published without `floor_slabs`.  

---

**Unresolved Alternatives**:  
- If `assembled_plan` requires calibration (`metric_mosaic`), prioritize `calibrate_mosaic` early (R01 vs. R10).  
- `split_intersections` and `weld_endpoints` are often prerequisites but may be skipped if `wall_network` is already in starting_stock (e.g., R17).  

**Counterexample Check**:  
- R19 failed because it published without `floor_slabs` (required for `complete_model`).  
- R12 succeeded by completing both `floor_slabs` and `walls_with_openings` explicitly.  

**Action Plan**:  
1. Parse the target deliverable.  
2. Validate starting_stock for required prerequisites.  
3. Execute missing steps in dependency order (e.g., `split_intersections` → `weld_endpoints` → `trace_rooms`/`build_wall_footprints`).  
4. Only publish when all required outputs (e.g., `door_positions`, `floor_slabs`, `walls_with_openings`) are confirmed in available_outputs.  

**Key Constraint**:  
- **Never publish without verifying the deliverable’s required output is explicitly in available_outputs** (e.g., R02, R03, R07, R08, R19 failed due to missing final artifacts).