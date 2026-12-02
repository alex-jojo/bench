

### Reusable Skill for Floor-Plan Work Orders

#### **Rules for Deliverables**
1. **Floor Slabs (`floor_slabs`)**  
   - **Required Steps**:  
     - Ensure `assembled_plan` exists (via `stitch_sheets` if needed).  
     - Process `extract_wall_axes`, `split_intersections`, `weld_endpoints`, and `trace_rooms` to define room boundaries.  
     - Execute `build_floor_slabs` to generate floor slabs.  
     - **Publish only when `floor_slabs` is confirmed in inventory**.  
   - **Counterexample**: R07 failed by skipping `trace_rooms` and `build_floor_slabs`, attempting to publish prematurely.  

2. **Door Positions (`door_positions`)**  
   - **Required Steps**:  
     - Ensure `assembled_plan` exists.  
     - Process `extract_wall_axes`, `split_intersections`, `weld_endpoints`, and `trace_rooms` to identify room boundaries.  
     - Execute `resolve_door_positions` to locate openings.  
     - **Publish only when `door_positions` is confirmed**.  
   - **Counterexample**: R06 failed by skipping `trace_rooms` and `resolve_door_positions`, leading to incomplete output.  

3. **Walls with Openings (`walls_with_openings`)**  
   - **Required Steps**:  
     - Ensure `wall_solids` exists (via `extrude_walls` after `build_wall_footprints` if not in starting stock).  
     - Process `trace_rooms` and `resolve_door_positions` to identify openings.  
     - Execute `cut_openings` to finalize wall geometry.  
     - **Publish only when `walls_with_openings` is confirmed**.  
   - **Counterexample**: R02 failed by omitting `cut_openings` (though steps were incomplete, the rejection likely stemmed from missing `floor_slabs` for `complete_model`).  

4. **Complete Model (`complete_model`)**  
   - **Required Steps**:  
     - Combine rules for `floor_slabs` and `walls_with_openings`.  
     - Ensure both outputs are confirmed before publishing.  
   - **Counterexample**: R02 failed due to missing `floor_slabs` (no `build_floor_slabs` step) and incomplete wall processing.  

#### **Unresolved Cases**  
- **Order of `extrude_walls` vs. `trace_rooms`**:  
  - Trajectory R05 succeeded by executing `extrude_walls` before `trace_rooms`, while R02 (failed) did the same. However, R02’s failure might have been due to missing `floor_slabs` rather than wall processing. Further analysis is needed to confirm if `trace_rooms` depends on `extrude_walls`.  

- **Reusability of `wall_footprints`**:  
  - If `wall_footprints` is already in the starting stock (as in R05), `build_wall_footprints` is unnecessary. This depends on the initial inventory.  

#### **Key Principle**  
Always verify the **required output’s dependencies** (e.g., `floor_slabs` requires `room_boundaries`, `walls_with_openings` requires `wall_solids`) and ensure all intermediate steps are executed in the correct order. Use `inspect` to confirm inventory before publishing.