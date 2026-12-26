---
name: dependency-fp04-r05
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory establishes that resolving door positions (via `resolve_door_positions`) and cutting openings (via `cut_openings`) is the necessary sequence to produce `walls_with_openings` when `wall_solids` and `door_positions` are available.  

**Observations:**  
- `trace_rooms` (step 1) generates `room_boundaries`, which is used implicitly in `resolve_door_positions` (step 2) to locate openings.  
- `resolve_door_positions` (step 2) produces `door_positions`, which is then input to `cut_openings` (step 3) to generate `walls_with_openings`.  
- The final `publish` (step 4) confirms `walls_with_openings` is in the inventory, satisfying the work order’s target.  

**Untested Possibility vs. Ruled-Out Explanation:**  
- **Untested:** Could `walls_with_openings` be generated without `resolve_door_positions` (e.g., via direct manipulation of `wall_solids`)? The evidence does not address this, as the trajectory only includes the documented steps.  
- **Ruled-Out:** `cut_openings` cannot produce `walls_with_openings` without prior `door_positions`, as the tool’s description explicitly requires scheduled openings (implied by `resolve_door_positions`).  

**Alternative Explanations:**  
- `split_axes` or `stitch_sheets` are unused but could theoretically contribute to wall definitions, though they are not part of the successful path.  
- `weld_endpoints` is in the starting stock but not applied, leaving open the possibility of alternative wall-network configurations.  

**Applicability:**  
This skill applies to work orders requiring cutting scheduled openings in walls, given `wall_solids` and `door_positions` as inputs.
