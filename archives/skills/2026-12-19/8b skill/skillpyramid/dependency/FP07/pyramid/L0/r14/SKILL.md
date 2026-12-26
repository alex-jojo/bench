---
name: dependency-fp07-r14
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Rule:** To produce `walls_with_openings`, the steps `resolve_door_positions` and `cut_openings` must be executed in sequence, preceded by `trace_rooms` to establish room boundaries.  

**Applicability:**  
- **Confirmed by Trajectory R14 (FP07):**  
  - `trace_rooms` (step 1) generates `room_boundaries`, which indirectly informs door positioning.  
  - `resolve_door_positions` (step 2) produces `door_positions`, a prerequisite for `cut_openings` (step 3).  
  - `cut_openings` (step 3) successfully generates `walls_with_openings` using `door_positions` and existing `wall_solids` (from starting_stock).  
  - **Observation:** The sequence is valid here, but **no evidence rules out alternative paths** (e.g., bypassing `trace_rooms` if door positions are derived elsewhere).  

**Unresolved Cases:**  
- **Alternative Explanation:** If `wall_solids` were not in starting_stock, `cut_openings` might fail, but this instance assumes `wall_solids` is pre-existing.  
- **Generalization Caution:** This sequence works for FP07, but other instances may require additional steps (e.g., `extrude_walls` to create `wall_solids` from `wall_footprints`).  

**Caveat:** This rule is **instance-specific** and cannot establish a universal "always" or "never" pattern.
