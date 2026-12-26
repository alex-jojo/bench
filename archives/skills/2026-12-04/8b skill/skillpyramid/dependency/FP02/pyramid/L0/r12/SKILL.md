---
name: dependency-fp02-r12
description: |
  Provisional Skill: **Sequential Processing for Complete Model Assembly**
---

### Provisional Skill: **Sequential Processing for Complete Model Assembly**

**Supported Rules:**  
1. **Wall Foundation First:** `build_wall_footprints` must precede `extrude_walls` to generate `wall_solids`, as evidenced by the trajectory (Step 1 → Step 2).  
2. **Door Integration:** `resolve_door_positions` and `cut_openings` require `wall_solids` (Step 3 → Step 4), ensuring openings are applied to fully formed walls.  
3. **Room Boundaries:** `trace_rooms` depends on `walls_with_openings` (Step 4 → Step 5), confirming openings must be cut before room boundaries are identified.  
4. **Floor Slabs Final Step:** `build_floor_slabs` is executed after all structural elements (`walls_with_openings`, `room_boundaries`) are in place (Step 6), aligning with the trajectory’s order.  
5. **Submission Dependency:** `publish` requires all outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`) to be present in the inventory (Step 7).  

**Applicability:**  
This sequence is valid for instances where the starting stock includes `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, `wall_axes`, and `wall_network`. It assumes no alternative workflows (e.g., tracing rooms before cutting openings) are viable without additional evidence.  

**Unresolved Cases:**  
- **Alternative Order:** Could `trace_rooms` precede `cut_openings`? The trajectory does not test this, so it remains unverified.  
- **Tool Redundancy:** The role of `wall_network` and `split_axes` in wall integration is inferred but not explicitly validated against other trajectories.  

**Citation:**  
Trajectory `R12` (FP02) demonstrates successful completion via this sequence, establishing it as a provisional rule.
