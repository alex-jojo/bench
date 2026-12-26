---
name: dependency-fp04-r13
description: |
  **Skill:**
---

**Skill:**  
The trajectory for work order `floor-plan-FP04-training-R13` failed to produce `door_positions`, the required output for submission. The steps included `weld_endpoints`, `build_wall_footprints`, `extrude_walls`, and `trace_rooms`, but **`resolve_door_positions`** was omitted. This step is necessary to locate scheduled openings in model coordinates, as no other tool produces `door_positions`.  

**Supported Rules:**  
- **Missing Step Rule:** The required output `door_positions` must be generated via `resolve_door_positions`, as no other tool in the provided list produces it.  
- **Publication Dependency:** Submission (via `publish`) is only allowed when all required artifacts (including `door_positions`) are in the confirmed inventory.  

**Unresolved Cases:**  
- **Alternative Explanation:** Could `door_positions` be derived from existing outputs like `wall_solids` or `room_boundaries` without explicit `resolve_door_positions`? The evidence does not confirm this, as the trajectory’s failure hinges on the absence of `door_positions`, which is explicitly required.  
- **Tool Reuse:** The tools `weld_endpoints` and `trace_rooms` may have preparatory roles, but they do not directly address door positioning.  

**Citations:**  
- Trajectory `R13` ended with `publication_rejected` due to missing `door_positions`.  
- `resolve_door_positions` is the sole tool producing `door_positions` (per the provided tools).  

**Next Action:**  
Include `resolve_door_positions` after wall and room preparation to ensure `door_positions` is generated before submission.
