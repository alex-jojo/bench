---
name: dependency-fp04-r05
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The sequence of `trace_rooms`, `resolve_door_positions`, and `cut_openings` is required to generate `walls_with_openings` when the target is to deliver walls with scheduled openings cut.  

**Observations Establish:**  
- `trace_rooms` produces `room_boundaries`, which is used to identify room boundaries.  
- `resolve_door_positions` locates openings in model coordinates, providing input for `cut_openings`.  
- `cut_openings` directly produces `walls_with_openings`, the required output, after resolving door positions.  
- The final `publish` action succeeds only when `walls_with_openings` is in the confirmed inventory.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could `walls_with_openings` be generated without `cut_openings` (e.g., via a different tool)?  
- **Ruled-Out:** No tool other than `cut_openings` produces `walls_with_openings` (as per the tools list).  

**Alternative Explanations:**  
- `walls_with_openings` might depend on `wall_solids` (from `extrude_walls`), but this is not explicitly confirmed in the trajectory.  
- The success of `publish` could theoretically depend on other outputs (e.g., `assembled_plan`), but the trajectory confirms `walls_with_openings` is the key artifact.  

**Applicability:**  
This skill applies to work orders requiring `walls_with_openings` as the deliverable, assuming `room_boundaries` and `door_positions` are already resolved.
