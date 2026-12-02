

### Reusable Skill for Floor-Plan Work Orders

#### **Supported Rules**
1. **Deliverable-Specific Prerequisites**  
   - **Door positions (`door_positions`)**: Requires `room_boundaries` (from `trace_rooms`) and `wall_network` (from `weld_endpoints`).  
     *Steps*: Process wall axes → split intersections → weld endpoints → trace rooms → resolve door positions.  
     *Example*: Trajectory R01, R12, R13.  

   - **Floor slabs (`floor_slabs`)**: Requires `room_boundaries` (from `trace_rooms`).  
     *Steps*: Process wall axes → split intersections → weld endpoints → trace rooms → build floor slabs.  
     *Example*: Trajectory R02, R12, R16.  

   - **Walls with openings (`walls_with_openings`)**: Requires `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`).  
     *Steps*: Process wall axes → split intersections → weld endpoints → build wall footprints → extrude walls → trace rooms → resolve door positions → cut openings.  
     *Example*: Trajectory R05, R10, R14, R19.  

2. **Submission Timing**  
   - Submit only when all required outputs for the deliverable are confirmed in `available_outputs`.  
   - *Failure Case*: Trajectory R03 (published without `walls_with_openings`) and R04 (published without `walls_with_openings`).  

3. **Order Independence**  
   - Steps like `calibrate_mosaic` or `stitch_sheets` (for assembling plans) are optional if `assembled_plan` is already in `starting_stock`.  
   - *Example*: Trajectory R02 skipped `calibrate_mosaic` as `assembled_plan` was preloaded.  

4. **Dependency Resolution**  
   - Always complete `weld_endpoints` and `trace_rooms` before generating room-specific outputs (e.g., `floor_slabs`, `door_positions`).  
   - *Failure Case*: Trajectory R07 (published without `room_boundaries`).  

---

#### **Unresolved Alternatives**  
- **`extrude_walls` vs. `build_wall_footprints`**:  
  - Some trajectories (e.g., R05) use `build_wall_footprints` → `extrude_walls`, while others (e.g., R17) skip `build_wall_footprints` if `wall_solids` is already present.  
  - *Rule*: Use `build_wall_footprints` only if `wall_solids` is not in `starting_stock`.  

- **`split_intersections` vs. `extract_wall_axes`**:  
  - Trajectory R06 failed at `trace_rooms` due to missing `wall_network`, but `split_intersections` was executed.  
  - *Rule*: Ensure `split_intersections` and `weld_endpoints` are completed before `trace_rooms`.  

---

#### **Summary**  
For any work order, identify the deliverable’s required outputs, execute prerequisite steps in the order:  
`extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → task-specific steps (e.g., `build_floor_slabs`, `resolve_door_positions`, `cut_openings`). Submit only when all required artifacts are confirmed.