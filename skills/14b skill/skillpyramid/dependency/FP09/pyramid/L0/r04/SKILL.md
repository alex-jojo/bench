---
name: dependency-fp09-r04
description: |
  Provisional Skill: Wall Opening Preparation Workflow
---

### Provisional Skill: Wall Opening Preparation Workflow

**Established Rules:**
- To achieve `walls_with_openings`, the sequence `extrude_walls → cut_openings` is required. This is inferred from the failed publication attempt in trajectory **R04**, where `walls_with_openings` was missing despite completing `build_wall_footprints` (which produces `wall_footprints`, not `wall_solids`).  
- `build_wall_footprints` alone is insufficient for the target output. The inventory after Step 3 included `wall_footprints` but not `wall_solids`, which are prerequisites for `cut_openings`.

**Untested Possibility:**  
Whether `resolve_door_positions` is redundant when `door_positions` is already in `starting_stock` (as in R04). The trajectory does not confirm if this step is optional or required when positions are pre-provided.

**Evidence-Ruled-Out Cases:**  
- Reusing `wall_footprints` (from `build_wall_footprints`) as a substitute for `wall_solids` in `cut_openings` is invalid. The failed publication in R04 confirms this dependency.  
- Publishing before completing `cut_openings` is invalid, as demonstrated by the rejected submission in Step 4.

**Alternative Explanations Preserved:**  
- The necessity of `extrude_walls` could be bypassed if `wall_solids` were already in `starting_stock`, but this is untested in the provided trajectory.  
- The role of `split_axes` or `weld_endpoints` in enabling `cut_openings` remains unverified.  

**Trajectory Reference:**  
- R04: Failed publication due to missing `walls_with_openings` after incomplete processing of wall solids.
