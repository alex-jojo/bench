---
name: dependency-fp07-r14
description: |
  Provisional Skill: **Resolve Door Positions Before Cutting Openings**
---

### Provisional Skill: **Resolve Door Positions Before Cutting Openings**

**Supported Rules:**  
- To produce `walls_with_openings`, the `cut_openings` tool must be executed **after** `resolve_door_positions` has generated `door_positions`. This sequence was confirmed in trajectory **R14**, where `resolve_door_positions` (step 2) preceded `cut_openings` (step 3), enabling the successful publication of the deliverable.  
- The `wall_solids` input for `cut_openings` was already present in the starting_stock, so no additional steps were required to generate it.  

**Applicability:**  
- This rule applies when `door_positions` are not pre-existing in the inventory and must be derived from the model. The `resolve_door_positions` step is necessary to locate openings in model coordinates before cutting.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `cut_openings` bypass `resolve_door_positions` if `door_positions` are precomputed or derived from another source (e.g., `wall_network` or `room_boundaries`)?  
- **Ruled Out:** The trajectory does not support skipping `resolve_door_positions`, as it was explicitly required to generate `door_positions` for `cut_openings`.  

**Alternative Explanations:**  
- The `trace_rooms` step (step 1) may have been executed to prepare room boundaries for door positioning, but its direct role in `cut_openings` is not confirmed. Other workflows might reorder or omit it.  

**Observations:**  
- Trajectory **R14** confirms the sequence: `resolve_door_positions` → `cut_openings` → `publish`.  
- No irreversibly failed steps were observed in this path.
