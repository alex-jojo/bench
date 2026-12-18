---
name: dependency-fp01-r04
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Rule**: To deliver walls with scheduled openings, the workflow must include `cut_openings` after resolving door positions (`resolve_door_positions`) and extruding walls (`extrude_walls`).  
**Applicability**: This rule applies when the required output is `walls_with_openings` and the inventory includes `door_positions` and `wall_solids`.  
**Unresolved Cases**: The trajectory does not test whether `cut_openings` is strictly necessary (e.g., could openings be inferred via alternative tools like `split_intersections`?).  

### Observations:  
1. **Established**: The trajectory failed to produce `walls_with_openings`, which is the required deliverable. The `publish` step was rejected due to missing artifacts.  
2. **Ruled Out**: The absence of `cut_openings` in the workflow directly correlates with the failure to generate `walls_with_openings`. This instance demonstrates that omitting this step voids the candidate deliverable.  
3. **Untested Possibility**: Could `walls_with_openings` be achieved without `cut_openings` (e.g., via `split_intersections` or `resolve_door_positions` alone)? The evidence does not address this.  

### Alternative Explanations:  
- The workflow might require `extrude_walls` before `cut_openings` (not tested here).  
- Missing intermediate outputs (e.g., `wall_solids`) could also prevent success, but the trajectory’s starting stock includes `wall_solids`.  

This single example does not establish a universal rule but highlights the critical role of `cut_openings` in this context.
