---
name: dependency-fp11-r08
description: |
  Skill: Wall Openings Workflow
---

### Skill: Wall Openings Workflow  
**Supported Rule**: To produce `walls_with_openings`, the sequence `extrude_walls` → `cut_openings` is required.  
**Applicability**: This rule applies when the target deliverable is `walls_with_openings` and the inventory lacks `walls_with_openings` but contains `wall_solids` (via `extrude_walls`) or `wall_network` (via `weld_endpoints`).  
**Unresolved Case**: The trajectory failed at `build_wall_footprints`, suggesting that this tool is either unnecessary or incompatible with the workflow. The evidence rules out using `build_wall_footprints` as a prerequisite for `walls_with_openings`, but alternative paths (e.g., using `wall_network` directly) remain untested.  
**Observations**:  
- Trajectory R08 failed at `build_wall_footprints` (step 7), indicating that this tool cannot be used to generate `walls_with_openings` under the recorded conditions.  
- Prior steps (e.g., `stitch_sheets`, `split_intersections`, `weld_endpoints`) produced `wall_network`, which may not suffice for extruding walls.  
- The absence of `extrude_walls` in the trajectory implies that the correct path requires this step to generate `wall_solids` before `cut_openings`.  
**Alternative Explanation**: If `wall_network` could directly inform `cut_openings`, the workflow might bypass `extrude_walls`, but this remains unverified.
