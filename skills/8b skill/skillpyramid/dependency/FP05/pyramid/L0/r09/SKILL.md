---
name: dependency-fp05-r09
description: |
  Provisional Skill: Sequential Processing for Complete Model Assembly
---

### Provisional Skill: Sequential Processing for Complete Model Assembly

**Supported Rules:**  
1. **Extrude Walls Before Cut Openings:**  
   - *Applicability:* `extrude_walls` must precede `cut_openings` to generate `wall_solids` (required input for `cut_openings`).  
   - *Evidence:* Trajectory R09 shows `extrude_walls` (Step 1) produces `wall_solids`, which is then used in `cut_openings` (Step 3).  
   - *Unresolved:* Could `cut_openings` be performed without `wall_solids` if door positions were pre-defined? Not tested here.  

2. **Resolve Door Positions Before Cut Openings:**  
   - *Applicability:* `resolve_door_positions` must precede `cut_openings` to determine opening locations.  
   - *Evidence:* Trajectory R09 uses `resolve_door_positions` (Step 2) to produce `door_positions`, which is a prerequisite for `cut_openings` (Step 3).  
   - *Unresolved:* Could `cut_openings` bypass `resolve_door_positions` if openings are pre-specified? Not tested here.  

3. **Trace Rooms After Wall Network Formation:**  
   - *Applicability:* `trace_rooms` requires `wall_network` (already in starting_stock) to identify room boundaries.  
   - *Evidence:* Trajectory R09 executes `trace_rooms` (Step 4) after `wall_network` is available.  
   - *Unresolved:* Could `trace_rooms` be done earlier if `wall_network` is pre-formed? Not tested here.  

4. **Build Floor Slabs Last:**  
   - *Applicability:* `build_floor_slabs` is final to ensure all structural elements (`walls_with_openings`, `room_boundaries`) are in place.  
   - *Evidence:* Trajectory R09 completes `build_floor_slabs` (Step 5) before `publish` (Step 6).  
   - *Unresolved:* Could floor slabs be built earlier without affecting the final model? Not tested here.  

**Untested Possibilities:**  
- Reordering `trace_rooms` relative to `extrude_walls` or `resolve_door_positions`.  
- Skipping `resolve_door_positions` if openings are implicitly defined.  

**Evidence Rules Out:**  
- Reusing completed processing (e.g., re-extruding walls).  
- Performing `cut_openings` without `door_positions` or `wall_solids`.  

**Alternative Explanations:**  
- Starting_stock’s `wall_network` might allow skipping `weld_endpoints` or `split_intersections`, but trajectory R09 does not test this.  
- `calibrate_mosaic` or `stitch_sheets` could be redundant if `assembled_plan` is already present, but the trajectory does not explore this.  

This skill applies to workflows requiring structured assembly of architectural models, but alternative sequences may exist under different constraints.
