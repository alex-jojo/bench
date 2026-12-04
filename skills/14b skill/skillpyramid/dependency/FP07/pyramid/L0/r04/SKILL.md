---
name: dependency-fp07-r04
description: |
  Provisional Skill: **Extrude Walls Before Cutting Openings**
---

### Provisional Skill: **Extrude Walls Before Cutting Openings**

**Observations:**  
- The trajectory failed to produce `walls_with_openings` because `cut_openings` was attempted without first generating `wall_solids` via `extrude_walls`.  
- `resolve_door_positions` produced `door_positions`, but this alone does not enable `cut_openings` without `wall_solids`.  
- The starting inventory included `wall_footprints`, which is a prerequisite for `extrude_walls`.  

**Supported Rules:**  
- To achieve `walls_with_openings`, **`extrude_walls` must precede `cut_openings`**. This sequence is necessary to generate the wall solids required for cutting openings.  
- `resolve_door_positions` is insufficient without `wall_solids` to define where openings are cut.  

**Untested Possibility:**  
- Whether `extrude_walls` could be skipped if `wall_solids` were already present in the starting inventory (not tested here).  

**Unresolved Cases:**  
- No evidence confirms whether `extrude_walls` is universally required across all instances (this example alone cannot establish an "always" rule).  
- Alternative paths (e.g., reusing existing `wall_solids` if present) remain unvalidated.  

**Cited Trajectory:**  
- **R04**: Failed publication due to missing `walls_with_openings`; `cut_openings` was not executed because `wall_solids` were never generated.
