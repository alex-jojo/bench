---
name: dependency-fp01-r17
description: |
  Skill: **Mandatory Preprocessing for Wall Openings**
---

### Skill: **Mandatory Preprocessing for Wall Openings**  
**Rule:** To generate `walls_with_openings`, the steps `extrude_walls` (to produce `wall_solids`) and `resolve_door_positions` (to produce `door_positions`) must precede `cut_openings`.  
**Applicability:** This rule applies when the target output is `walls_with_openings` and the required inputs (`wall_solids`, `door_positions`) are not yet available.  
**Observations from R17:**  
- The trajectory failed to produce `walls_with_openings` because `extrude_walls` and `resolve_door_positions` were omitted.  
- The final `publish` action was rejected due to missing `walls_with_openings`.  
**Untested Possibility:** Could `cut_openings` operate without explicit `door_positions`? The evidence here rules this out, as `door_positions` is a prerequisite.  
**Alternative Explanation:** If `wall_solids` were already available externally, `resolve_door_positions` might be skipped, but this is not confirmed by the trajectory.  
**Note:** This rule is derived from a single failed episode and does not establish a universal "always" rule.
