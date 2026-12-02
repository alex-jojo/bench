

### Reusable Skill for Floor-Plan Work Orders

**Rule:**  
To deliver a requested output, perform the minimal sequence of dependent processing steps in the correct order, ensuring all prerequisites are completed before publication. Key dependencies and required steps are:

1. **Door Positions (`door_positions`)**  
   - Required steps:  
     - `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `resolve_door_positions`  
   - **Prerequisite:** `wall_network` and `room_boundaries` must be available before calling `resolve_door_positions`.  
   - **Counterexample:** R07 failed because `resolve_door_positions` was skipped, leaving `door_positions` incomplete.

2. **Walls with Openings (`walls_with_openings`)**  
   - Required steps:  
     - `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`  
   - **Prerequisite:** `wall_solids` (from `extrude_walls`) and `door_positions` must be available before `cut_openings`.  
   - **Counterexample:** R02 failed by omitting `cut_openings`, leaving `walls_with_openings` unproduced.

3. **Floor Slabs (`floor_slabs`)**  
   - Required steps:  
     - `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs`  
   - **Prerequisite:** `room_boundaries` (from `trace_rooms`) is required for `build_floor_slabs`.  
   - **Counterexample:** R08 failed because `build_floor_slabs` was called before `trace_rooms` completed.

4. **Complete Model (`complete_model`)**  
   - Required steps:  
     - Combine steps for `floor_slabs` and `walls_with_openings` (see above).  
   - **Prerequisite:** Both `floor_slabs` and `walls_with_openings` must be confirmed in `available_outputs` before `publish`.  
   - **Counterexample:** R09 failed because `cut_openings` was skipped, leaving `walls_with_openings` incomplete.

**Unresolved Alternatives:**  
- Some trajectories (e.g., R06) failed due to invalid tool inputs (e.g., `build_wall_footprints` called without `wall_network`). Ensure `wall_network` is produced via `weld_endpoints` before `build_wall_footprints`.  
- `calibrate_mosaic` and `stitch_sheets` are only needed if `assembled_plan` is not in starting_stock (e.g., R06).  

**Action Plan:**  
Always check `available_outputs` after each step to confirm prerequisites. Use `inspect` if dependencies are unclear. Prioritize steps that generate required artifacts for the target output, avoiding redundant operations.