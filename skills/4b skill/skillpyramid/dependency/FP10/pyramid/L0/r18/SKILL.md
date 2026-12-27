---
name: dependency-fp10-r18
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The sequence of operations `build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings` reliably produces `walls_with_openings` when executed in order, as confirmed by the successful publication (`task_success: true`) in trajectory `R18`.  

**Observed Rules:**  
1. **Dependency Chain:** `extrude_walls` (wall_solids) must precede `cut_openings` to generate `walls_with_openings`.  
2. **Required Output:** `resolve_door_positions` is necessary to locate openings for `cut_openings`.  
3. **Single-Use Processing:** Repeating steps (e.g., re-extruding walls) voids the candidate, as seen in the trajectory’s irreversible failure handling.  

**Tested vs. Untested:**  
- **Tested:** The observed steps directly satisfy the required output (`walls_with_openings`) via the validated sequence.  
- **Untested:** Alternative methods (e.g., skipping `resolve_door_positions` or reordering `split_intersections` before `extrude_walls`) could hypothetically achieve the same result, but no evidence confirms or rules them out.  

**Alternative Explanations:**  
- `cut_openings` might rely on `wall_network` (from `weld_endpoints`) for alignment, though this is not explicitly confirmed in the trajectory.  
- `stitch_sheets` or `calibrate_mosaic` could influence `walls_with_openings` indirectly, but their absence in the trajectory suggests they are not required for this specific case.  

**Trajectory ID:** `R18` | **Observation:** All steps completed without failure, leading to `publication_accepted`.
