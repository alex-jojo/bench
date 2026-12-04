---
name: dependency-fp08-r14
description: |
  Provisional Skill: `Resolve door positions before cutting openings`
---

### Provisional Skill: `Resolve door positions before cutting openings`

**Supported Rule:**  
To produce `walls_with_openings`, first execute `resolve_door_positions` to locate scheduled openings in model coordinates, then apply `cut_openings` on `wall_solids` (which must already exist in the inventory). This sequence is confirmed by trajectory **R14**, where `resolve_door_positions` (step 2) generated `door_positions`, enabling `cut_openings` (step 3) to successfully produce the target output.

**Applicability:**  
This rule applies when the required deliverable is `walls_with_openings` and `wall_solids` are already present (as in starting_stock). The `resolve_door_positions` step ensures the openings are correctly mapped before modifying the wall solids.

**Unresolved Cases:**  
- Whether `trace_rooms` (step 1 in R14) is strictly necessary or redundant when `wall_solids` and `wall_network` are already in inventory. The evidence does not rule out skipping this step, as the success of R14 may have relied on prior setup.  
- Alternative methods for obtaining `door_positions` (e.g., deriving from `wall_axes` or `split_axes`) are not tested here.  

**Observations from R14:**  
- `resolve_door_positions` and `cut_openings` were critical for achieving the target.  
- Reusing existing `wall_solids` (from starting_stock) avoided redundant processing.  
- `trace_rooms` was executed but its necessity for this specific deliverable remains unproven.
