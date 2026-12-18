---
name: dependency-fp06-r04
description: |
  Skill: **Provisional Rule for Walls with Openings**
---

### Skill: **Provisional Rule for Walls with Openings**
**Supported Rule:**  
To produce `walls_with_openings`, the sequence `extrude_walls` → `cut_openings` (using `door_positions`) is required. This is inferred from the failure of trajectory R04, where `walls_with_openings` was absent at submission, despite `door_positions` being available. The missing `wall_solids` (a prerequisite for `cut_openings`) suggests `extrude_walls` was unexecuted.  

**Applicability:**  
This rule applies when `wall_footprints` (from starting_stock) are available, as they are necessary for `extrude_walls`. The sequence ensures wall solids are generated before openings are cut.  

**Unresolved Cases:**  
- If `wall_solids` were already present in starting_stock, `extrude_walls` could be skipped. However, the trajectory’s starting_stock explicitly lists `wall_footprints`, not `wall_solids`, implying `extrude_walls` is mandatory here.  
- The absence of `walls_with_openings` in R04’s final inventory confirms that `cut_openings` was not executed, even though `door_positions` existed.  

**Evidence:**  
- Trajectory R04’s `available_outputs` after step 3 included `door_positions` but not `walls_with_openings` or `wall_solids`.  
- The failed publication in step 4 validates that `walls_with_openings` was missing.  

**Alternative Explanations:**  
- If `cut_openings` required additional inputs (e.g., `wall_network`), its absence might have been a secondary failure. However, `wall_network` was present in starting_stock, so this is less likely.  
- The order of `resolve_door_positions` before `extrude_walls` is not strictly enforced here, but the trajectory’s success depends on the missing steps.  

**Citation:**  
Trajectory R04 (FP06) demonstrates that omitting `extrude_walls` and `cut_openings` prevents achieving the target output.
