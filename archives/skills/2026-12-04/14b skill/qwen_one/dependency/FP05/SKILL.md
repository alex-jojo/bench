

### Reusable Skill: Floor-Plan Workflow Execution

**Rules and Applicability**  
This skill identifies the required processing steps to generate specific deliverables in a floor-plan modeling task. The key rules are derived from successful trajectories (R01, R02, R06, R12, R14, R16, R18, R20) and validated against failures (e.g., R03, R04, R07, R09).  

1. **Door Position Table (`door_positions`)**  
   - **Required Steps**:  
     - `stitch_sheets` (if not in starting_stock)  
     - `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `resolve_door_positions`  
   - **Prerequisites**:  
     - `assembled_plan` (via `stitch_sheets`)  
     - `wall_network` (via `weld_endpoints`)  
   - **Counterexample**:  
     - R05 failed because `weld_endpoints` was skipped before `resolve_door_positions`.  
     - R11 succeeded by completing all prerequisites.  

2. **Room Floor Slabs (`floor_slabs`)**  
   - **Required Steps**:  
     - `stitch_sheets` (if not in starting_stock) → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `trace_rooms` → `build_floor_slabs`  
   - **Prerequisites**:  
     - `wall_footprints` (via `build_wall_footprints`)  
     - `room_boundaries` (via `trace_rooms`)  
   - **Counterexample**:  
     - R07 failed by skipping `build_wall_footprints` and `trace_rooms`.  
     - R12 succeeded by completing all steps.  

3. **Walls with Openings (`walls_with_openings`)**  
   - **Required Steps**:  
     - `stitch_sheets` (if not in starting_stock) → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`  
   - **Prerequisites**:  
     - `wall_solids` (via `extrude_walls`)  
     - `door_positions` (via `resolve_door_positions`)  
   - **Counterexample**:  
     - R03 failed by skipping `extrude_walls` and `cut_openings`.  
     - R06 succeeded by completing all steps.  

4. **Complete Model (`complete_model`)**  
   - **Required Steps**:  
     - Combine rules for `floor_slabs` and `walls_with_openings` (both must be present in `available_outputs`).  
   - **Counterexample**:  
     - R08 failed by skipping `build_floor_slabs` after `walls_with_openings` was generated.  

**Unresolved Alternatives**  
- Some steps (e.g., `calibrate_east_sheet`, `calibrate_west_sheet`) are optional if `assembled_plan` is already in `starting_stock`.  
- Reordering steps like `trace_rooms` before `build_floor_slabs` may be valid but not tested in the data.  

**Action Plan**  
For any task, first determine the target deliverable (`door_positions`, `floor_slabs`, `walls_with_openings`, or `complete_model`). Execute the required steps in order, ensuring all prerequisites are met. Use `inspect` to confirm inventory before `publish`. Avoid repeating steps already in `starting_stock`.  

**Example**:  
If `assembled_plan` is in `starting_stock` for `door_positions`, skip `stitch_sheets` and proceed to `extract_wall_axes`. If `wall_network` is missing, execute `split_intersections` and `weld_endpoints` before `resolve_door_positions`.