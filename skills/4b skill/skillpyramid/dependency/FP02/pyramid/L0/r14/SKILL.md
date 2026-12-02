---
name: dependency-fp02-r14
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The sequence of actions `build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, and `cut_openings` reliably produces `walls_with_openings` when applied in order, given the starting stock includes `wall_axes`, `split_axes`, and `wall_network`.  

**Observed Conditions:**  
- The trajectory successfully generates `walls_with_openings` via `cut_openings` after resolving door positions and extruding walls.  
- Starting stock includes `wall_axes` and `split_axes`, which are prerequisites for `extrude_walls` and `resolve_door_positions`.  
- The final `publish` action confirms `walls_with_openings` meets the deliverable requirement.  

**Tested vs. Untested:**  
- **Ruled out:** Skipping `resolve_door_positions` before `cut_openings` would fail, as the trajectory’s success depends on aligning openings with model coordinates.  
- **Untested:** Alternative sequences (e.g., `split_intersections` before `extrude_walls`) could also generate `walls_with_openings`, but this path is not validated by the evidence.  

**Alternative Explanations:**  
- `cut_openings` might rely on `wall_solids` (produced by `extrude_walls`) and `door_positions` (from `resolve_door_positions`), but other inputs (e.g., `wall_network`) could theoretically suffice.  
- The success of `publish` hinges on `walls_with_openings` being in the inventory, but the trajectory’s steps are the only confirmed path to this output.
