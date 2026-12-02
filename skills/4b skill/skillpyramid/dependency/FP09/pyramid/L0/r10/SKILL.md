---
name: dependency-fp09-r10
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The failure to produce `walls_with_openings` in trajectory `R10` indicates that the step `build_wall_footprints` is not a valid intermediate action for the target deliverable. The required output `walls_with_openings` depends on `cut_openings`, which requires `wall_solids` (from `extrude_walls`), not `wall_footprints`.  

**Observed Rules:**  
1. **`build_wall_footprints` is invalid for this task**: The step failed with a `candidate_void`, ruling out its use in this context.  
2. **`cut_openings` requires `wall_solids`**: The trajectory omitted `extrude_walls` (which generates `wall_solids`), a prerequisite for `cut_openings`.  

**Untested Possibility:**  
Using `extrude_walls` instead of `build_wall_footprints` could resolve the failure, as `wall_solids` would enable `cut_openings` to produce `walls_with_openings`.  

**Alternative Explanation:**  
The failure may stem from a missing step (`extrude_walls`) rather than `build_wall_footprints` itself. The trajectory’s reliance on `wall_footprints` (instead of `wall_solids`) invalidates the path to the required output.  

**Applicability:**  
This skill applies to work orders where `walls_with_openings` is required, and `extrude_walls` is not explicitly used. The rule against `build_wall_footprints` here is specific to this instance’s context.
