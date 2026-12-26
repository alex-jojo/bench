---
name: dependency-fp01-r17
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Rule**: To produce `walls_with_openings`, the steps `extrude_walls` (to generate `wall_solids`) and `cut_openings` (to create openings) must be executed in sequence.  

**Applicability**: This rule applies when the target deliverable is `walls_with_openings`, and the inventory lacks this output. The trajectory demonstrates that omitting these steps leads to a failed publication.  

**Observations**:  
- The trajectory failed to produce `walls_with_openings` because the required steps (`extrude_walls` → `cut_openings`) were skipped.  
- The available outputs at publication included `split_axes`, `wall_axes`, and calibrated sheets, but not `wall_solids` or `walls_with_openings`.  
- The `cut_openings` tool requires `wall_solids` as input, which was never generated in this instance.  

**Untested Possibility**:  
- Could `walls_with_openings` be generated without `extrude_walls` (e.g., via an alternative tool not listed in the inventory)?  
- **Ruled Out**: The provided tools only include `extrude_walls` as the source for `wall_solids`, which is a prerequisite for `cut_openings`.  

**Alternative Explanations**:  
- The failure might stem from missing steps (e.g., `trace_rooms` or `build_wall_footprints`) that indirectly affect wall modeling, but the evidence does not confirm this.  
- The `stitch_sheets` and `split_intersections` steps, while necessary for plan alignment, do not contribute to the wall-opening process.  

**Note**: This single instance does not establish an "always" or "never" rule. Other trajectories might involve different dependencies or workflows.
